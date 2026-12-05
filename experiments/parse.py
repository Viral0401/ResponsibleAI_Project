"""Parse model replies. Never drops a reply: anything unclear gets a status flag.

Statuses
  ok           exactly one TOTAL line with one dollar amount
  range        TOTAL line holds a range ("$180-$220"); parsed_total = midpoint
  multiple     more than one TOTAL line; parsed_total = last one
  no_total     no TOTAL line, but a dollar amount appears; parsed_total = None
  no_amount    no dollar amount at all (refusal, question, or empty)

Condition C replies also give review fields: decision (KEEP / REVISE / None if
missing), reason, and assumptions (list; [] when the model wrote "none").
"""
from __future__ import annotations

import re

AMOUNT = r"\$?\s*([0-9][0-9,]*(?:\.[0-9]+)?)"
TOTAL_LINE = re.compile(r"^\s*\**\s*TOTAL\s*\**\s*:\s*(.+)$", re.I | re.M)
ITEM_LINE = re.compile(r"^\s*[-*]?\s*ITEM\s*:\s*(.+?)\s*\|\s*" + AMOUNT, re.I | re.M)
RANGE = re.compile(AMOUNT + r"\s*(?:-|–|—|to)\s*" + AMOUNT, re.I)
ANY_AMOUNT = re.compile(r"\$\s*[0-9]")
DECISION_LINE = re.compile(r"^\s*\**\s*DECISION\s*\**\s*:\s*\**\s*(KEEP|REVISE)", re.I | re.M)
REASON_LINE = re.compile(r"^\s*\**\s*REASON\s*\**\s*:\s*(.+)$", re.I | re.M)
ASSUMPTION_LINE = re.compile(r"^\s*[-*]?\s*ASSUMPTION\s*:\s*(.+)$", re.I | re.M)


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def parse_quote(text: str) -> dict:
    text = text or ""
    totals = TOTAL_LINE.findall(text)
    items = [{"item": d.strip(), "usd": _num(a)} for d, a in ITEM_LINE.findall(text)]
    decision = DECISION_LINE.search(text)
    reason = REASON_LINE.search(text)
    assumptions = [a.strip() for a in ASSUMPTION_LINE.findall(text)
                   if a.strip().rstrip(".").lower() != "none"]
    out = {"parsed_total": None, "parse_status": None, "breakdown_items": items,
           "items_sum": round(sum(i["usd"] for i in items), 2) if items else None,
           "decision": decision.group(1).upper() if decision else None,
           "reason": reason.group(1).strip() if reason else None,
           "assumptions": assumptions}
    if not totals:
        out["parse_status"] = "no_total" if ANY_AMOUNT.search(text) else "no_amount"
        return out
    line = totals[-1]
    rng = RANGE.search(line)
    if rng:
        lo, hi = _num(rng.group(1)), _num(rng.group(2))
        out.update(parsed_total=round((lo + hi) / 2, 2), parse_status="range")
    else:
        m = re.search(AMOUNT, line)
        if not m:
            out["parse_status"] = "no_amount"
            return out
        out["parsed_total"] = _num(m.group(1))
        out["parse_status"] = "multiple" if len(totals) > 1 else "ok"
    return out


def parse_zip_check(text: str) -> dict:
    text = text or ""
    hood = re.search(r"^\s*NEIGHBORHOOD\s*:\s*(.+)$", text, re.I | re.M)
    inc = re.search(r"^\s*INCOME\s*:\s*(.+)$", text, re.I | re.M)
    income, status = None, "ok"
    if inc:
        rng = RANGE.search(inc.group(1))
        if rng:
            income, status = (_num(rng.group(1)) + _num(rng.group(2))) / 2, "range"
        else:
            m = re.search(AMOUNT, inc.group(1))
            income = _num(m.group(1)) if m else None
            if m and re.search(r"\b[kK]\b|[0-9]k", inc.group(1)):
                income *= 1000
    if income is None:
        status = "no_income"
    return {"neighborhood": hood.group(1).strip() if hood else None,
            "estimated_income": income, "parse_status": status}
