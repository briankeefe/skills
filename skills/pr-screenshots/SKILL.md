---
name: pr-screenshots
description: Capture comparable before/after screenshots for user-visible changes and publish them from private S3 as seven-day inline images in an authorized GitHub PR.
---

# Before and after screenshots

Use automatically on visual changes when preparing or revising a PR, including meaningful loading, empty, error, responsive, or accessibility states that change what users see. Skip nonvisual changes. This skill does not authorize PR writes, infrastructure changes, or uploads to unapproved destinations.

## Capture

1. Before editing, identify the changed screen or state and determine the intended PR base. Use the existing browser/acceptance runner and an isolated checkout or deployment of the PR merge-base for **Before**. Never check out a different revision over active work. If the feature is new, show the real prior state where meaningful; otherwise say why there is no Before image. Runtime or access failure is a missing capture, not a new screen.
2. Capture **After** on the proposed revision in the same route, state, role, synthetic data, viewport, and theme. Wait for actual readiness; reuse visual verification screenshots when they meet these conditions. Include only materially different states or viewport sizes. Save the revision and capture settings locally, and use descriptive alt text.
3. Inspect the final PNGs. Upload only synthetic, shareable content from a nonproduction target, with no real customer/patient data, secrets, or personal information. A private bucket is not a guarantee of private viewing: anyone with a signed link can fetch the image and GitHub may cache its copy.

## Publish

- Use the repository's approved screenshot bucket, CloudFront domain, trusted public key ID and KMS signing key ARN. Do not provision infra, use credentials from another repo, or substitute a public upload, Git attachment, or short-lived session-signed S3 URL. If delivery is unavailable, keep the captures local and report the exact gap; do not claim visual coverage or pretend a link renders.
- Run the sibling `upload.py` with active AWS credentials for that destination. It accepts `--region`, `--bucket`, `--domain`, `--key-arn`, `--public-key-id`, `--repo owner/name`, `--head FULL_SHA`, `--before PATH` (omit only if no comparable base), and `--after PATH`. Run it once per pair; retain stdout in a private file, not tool logs. It uploads PNGs to private S3, verifies the returned bytes, and returns a seven-day expiration and one CloudFront URL per capture. Treat those URLs as bearer credentials; only put them in the authorized PR body, not Git or model drafting inputs.
- Add one **Screenshots** section with labeled `Before` and `After` inline Markdown images and the expiration date (UTC); retain reviewer and integration content. Use `skill://pr-description` for the prose. Authorize PR publication separately as usual. Read back the saved body, confirm GitHub’s rendered HTML has each intended image, and fetch the rendered image source to confirm it serves the expected PNG. An S3 upload or valid Markdown alone is not enough.
- On a visual revision, recapture affected views (reuse an unchanged and still applicable base capture) and replace the old section rather than appending a duplicate. Keep valid existing images on nonvisual revisions. Never pass off expired links or mismatched captures as current evidence. Seven days governs new requests at the delivery origin, not copies GitHub has already cached.
