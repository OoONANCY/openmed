"""Check benchmark fixture rows for mistakes without revealing their text."""

from __future__ import annotations


def check_fixture_rows(rows):
    """Return one finding for each problem in the raw fixture rows."""
    findings = []
    seen_ids = set()

    for row_number, row in enumerate(rows, start=1):
        fixture_id = row.get("id") or row.get("fixture_id")

        # Check 1: is the text missing?
        text = row.get("text")
        if not isinstance(text, str):
            findings.append(
                {
                    "row": row_number,
                    "fixture_id": fixture_id,
                    "span_index": None,
                    "code": "text_missing",
                }
            )

        # Check 2: have we seen this id before?
        if fixture_id in seen_ids:
            findings.append(
                {
                    "row": row_number,
                    "fixture_id": fixture_id,
                    "span_index": None,
                    "code": "duplicate_id",
                }
            )
        seen_ids.add(fixture_id)

    return findings
