"""Run with python3 tests/budget.py; keeps execute's instructions from growing back."""
from pathlib import Path

execute = Path(__file__).resolve().parents[1] / "skills/execute"
TICKET_RUN = ["SKILL.md", "reference/ticket.md", "reference/planning.md", "reference/sanity-check.md",
              "reference/review-loop.md", "reference/code-quality.md"]
words = {name: len((execute / name).read_text().split()) for name in TICKET_RUN}
total = sum(words.values())
# A new rule replaces or shrinks an old one; raise a budget only with the owner's approval.
assert words["SKILL.md"] <= 1500, f"SKILL.md is {words['SKILL.md']} words, budget 1500"
assert total <= 7500, f"a ticket run loads {total} words, budget 7500"
print(f"PASS: SKILL.md {words['SKILL.md']}/1500 words, ticket run {total}/7500")
