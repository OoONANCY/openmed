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

        if not isinstance(text, str):
            continue  # no text, so there is nothing to compare spans with

        spans = row.get("gold_spans") or row.get("entities") or []
        for span_index, span in enumerate(spans):
            start = span["start"]
            end = span["end"]

            # Check 3: is the span empty or backwards?
            if end <= start:
                findings.append(
                    {
                        "row": row_number,
                        "fixture_id": fixture_id,
                        "span_index": span_index,
                        "code": "span_empty_or_inverted",
                    }
                )

            # Check 4: does the span go outside the text?
            if start < 0 or end > len(text):
                findings.append(
                    {
                        "row": row_number,
                        "fixture_id": fixture_id,
                        "span_index": span_index,
                        "code": "span_out_of_bounds",
                    }
                )

    return findings
