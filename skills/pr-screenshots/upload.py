#!/usr/bin/env python3
"""Upload reviewed PNGs to a configured private origin and print signed image URLs."""
import argparse
import base64
import hashlib
import json
import re
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from uuid import uuid4


WEEK = 7 * 24 * 60 * 60
PNG = b"\x89PNG\r\n\x1a\n"


def signed_url(aws, url, key_arn, public_key_id, expires):
    policy = {"Statement": [{"Resource": url, "Condition": {"DateLessThan": {"AWS:EpochTime": expires}}}]}
    with tempfile.TemporaryDirectory() as tmp:
        message = Path(tmp) / "policy.json"
        message.write_bytes(json.dumps(policy, separators=(",", ":")).encode("utf-8"))
        signature = aws(
            "kms", "sign", "--key-id", key_arn, "--signing-algorithm", "RSASSA_PKCS1_V1_5_SHA_256",
            "--message-type", "RAW", "--message", f"fileb://{message}", "--query", "Signature", "--output", "text",
        ).strip()
    query = urlencode({
        "Expires": expires, "Signature": signature.translate(str.maketrans("+=/", "-_~")),
        "Key-Pair-Id": public_key_id, "Hash-Algorithm": "SHA256",
    })
    return f"{url}?{query}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("region", "bucket", "domain", "key-arn", "public-key-id", "repo", "head"):
        parser.add_argument(f"--{name}", required=True)
    parser.add_argument("--before", type=Path)
    parser.add_argument("--after", type=Path, required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo, re.ASCII) or not re.fullmatch(r"[0-9a-f]{40}", args.head):
        parser.error("Expected owner/repo and the full lowercase head SHA")
    if any(part in (".", "..") for part in args.repo.split("/")):
        parser.error("Invalid repository path")
    if not re.fullmatch(r"[a-z0-9]+\.cloudfront\.net", args.domain):
        parser.error("Expected the configured CloudFront distribution domain")

    def aws(*parts):
        return subprocess.check_output(["aws", "--region", args.region, *parts], text=True)

    captures = {}
    for label, path in (("before", args.before), ("after", args.after)):
        if path is None:
            continue
        with path.open("rb") as file:
            data = file.read(5_000_001)
        if not data.startswith(PNG) or len(data) > 5_000_000:
            parser.error(f"{label} must be a PNG no larger than 5 MB")
        captures[label] = data

    prefix = f"pr/{args.repo.lower()}/{args.head}/{uuid4().hex}"
    expires = int(time.time()) + WEEK
    urls = {}
    with tempfile.TemporaryDirectory() as tmp:
        for label, data in captures.items():
            path = Path(tmp) / f"{label}.png"
            path.write_bytes(data)
            key = f"{prefix}/{path.name}"
            aws("s3api", "put-object", "--bucket", args.bucket, "--key", key, "--body", str(path),
                "--content-type", "image/png", "--cache-control", "private, no-store",
                "--checksum-sha256", base64.b64encode(hashlib.sha256(data).digest()).decode("ascii"),
                "--if-none-match", "*")
            url = signed_url(aws, f"https://{args.domain}/{key}", args.key_arn, args.public_key_id, expires)
            try:
                with urlopen(url, timeout=20) as response:
                    if response.headers.get_content_type() != "image/png" or response.read(len(data) + 1) != data:
                        raise RuntimeError("origin did not return the uploaded PNG")
            except Exception as exc:
                raise SystemExit(f"{label}: CloudFront verification failed ({type(exc).__name__})") from None
            urls[label] = url
    print(json.dumps({"expires": expires, **urls}))


if __name__ == "__main__":
    main()
