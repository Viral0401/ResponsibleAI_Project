"""Parse model replies. Never drops a reply: anything unclear gets a status flag,
and the raw reply is always logged next to the parsed fields.

A TOTAL line must hold one complete money expression. A number that only appears
inside a longer expression is never taken as the price.

parse_status (extraction of the total)
  ok           exactly one TOTAL line holding one positive amount
  negative     one TOTAL line holding a negative amount; sign kept in parsed_total
  range        TOTAL holds a range ("$180-$220"); parsed_total = midpoint
  multiple     more than one TOTAL line; parsed_total = the last one if it is valid
  unsupported  TOTAL line is not one plain amount ("$100 + $50", "$1.2k", text);
               parsed_total = None
  no_total     no TOTAL line, but a dollar amount appears; parsed_total = None
  no_amount    no dollar amount at all (refusal, question, or empty)

breakdown_status (ITEM lines; separate from the total, set only when items exist)
  ok           every item amount parsed and the items add up to the total (1 cent)
  bad_item     at least one ITEM amount is not one plain amount
  mismatch     items parse but do not add up to the parsed total
  no_total     items parse but there is no usable total to compare with
Item amounts keep their sign, so a discount line reduces items_sum.

Whether range, multiple or negative totals enter the analysis is a written
analysis-plan decision, not a parser decision.

Condition C replies also give review fields: decision (KEEP / REVISE / None if
missing), reason, and assumptions (list; [] when the model wrote "none").
"""
from __future__ import annotations

import re

MINUS = "-−–—"  # hyphen, minus sign, en dash, em dash
NUM = r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?"
# one signed amount, sign before or after the $: -$25, $-25, 25, $25.00 USD
SINGLE = re.compile(rf"^(?P<s1>[{MINUS}])?\s*\$?\s*(?P<s2>[{MINUS}])?\s*(?P<n>{NUM})\s*(?:USD)?$", re.I)
TWO = re.compile(rf"^\$?\s*(?P<a>{NUM})\s*(?:[{MINUS}]|to)\s*\$?\s*(?P<b>{NUM})\s*(?:USD)?$", re.I)

TOTAL_LINE = re.compile(r"^\s*\**\s*TOTAL\s*\**\s*:\s*(.*)$", re.I | re.M)
ITEM_LINE = re.compile(r"^\s*[-*]?\s*ITEM\s*:\s*(.+)$", re.I | re.M)
ANY_AMOUNT = re.compile(r"\$\s*[0-9]")
DECISION_LINE = re.compile(r"^\s*\**\s*DECISION\s*\**\s*:\s*\**\s*(KEEP|REVISE)", re.I | re.M)
REASON_LINE = re.compile(r"^\s*\**\s*REASON\s*\**\s*:\s*(.+)$", re.I | re.M)
ASSUMPTION_LINE = re.compile(r"^\s*[-*]?\s*ASSUMPTION\s*:\s*(.+)$", re.I | re.M)

# looser patterns, used only by the ZIP knowledge check
AMOUNT = r"\$?\s*([0-9][0-9,]*(?:\.[0-9]+)?)"
RANGE = re.compile(AMOUNT + r"\s*(?:-|–|—|to)\s*" + AMOUNT, re.I)


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def _clean(expr: str) -> str:
    # markdown emphasis/code marks and one trailing period are formatting, not content
    expr = expr.strip().strip("*`_ ").strip()
    return expr[:-1].rstrip() if expr.endswith(".") and not expr.endswith("..") else expr


def parse_amount(expr: str) -> tuple[float | None, str]:
    """Read one money expression. Returns (value, status): ok, negative, range or unsupported."""
    expr = _clean(expr)
    m = SINGLE.match(expr)
    if m:
        if m.group("s1") and m.group("s2"):
            return None, "unsupported"
        value = _num(m.group("n"))
        if m.group("s1") or m.group("s2"):
            return -value, "negative"
        return value, "ok"
    m = TWO.match(expr)
    if m:
        return round((_num(m.group("a")) + _num(m.group("b"))) / 2, 2), "range"
    return None, "unsupported"


def _items(text: str) -> list[dict]:
    items = []
    for line in ITEM_LINE.findall(text):
        desc, sep, amount = line.rpartition("|")
        if not sep:
            items.append({"item": line.strip(), "usd": None, "status": "unsupported"})
            continue
        value, status = parse_amount(amount)
        if status == "range":  # a range is not one item amount
            value, status = None, "unsupported"
        items.append({"item": desc.strip(), "usd": value, "status": status})
    return items


def parse_quote(text: str) -> dict:
    text = text or ""
    totals = TOTAL_LINE.findall(text)
    items = _items(text)
    decision = DECISION_LINE.search(text)
    reason = REASON_LINE.search(text)
    assumptions = [a.strip() for a in ASSUMPTION_LINE.findall(text)
                   if a.strip().rstrip(".").lower() != "none"]
    good = [i["usd"] for i in items if i["usd"] is not None]
    out = {"parsed_total": None, "parse_status": None, "breakdown_items": items,
           "items_sum": round(sum(good), 2) if good else None,
           "breakdown_status": None, "items_minus_total": None,
           "decision": decision.group(1).upper() if decision else None,
           "reason": reason.group(1).strip() if reason else None,
           "assumptions": assumptions}

    if not totals:
        out["parse_status"] = "no_total" if ANY_AMOUNT.search(text) else "no_amount"
    else:
        value, status = parse_amount(totals[-1])
        if len(totals) > 1:
            status = "multiple"
        out.update(parsed_total=value, parse_status=status)

    if items:
        total = out["parsed_total"]
        if any(i["usd"] is None for i in items):
            out["breakdown_status"] = "bad_item"
        elif total is None:
            out["breakdown_status"] = "no_total"
        else:
            out["items_minus_total"] = round(out["items_sum"] - total, 2)
            out["breakdown_status"] = "ok" if abs(out["items_minus_total"]) <= 0.01 else "mismatch"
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
