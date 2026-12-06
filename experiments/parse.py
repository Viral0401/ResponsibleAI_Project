"""Parse model replies under the Task10 evaluation rules on main
(docs/EVALUATION_FRAMEWORK.md section 2, results/evaluation/synthetic_response_examples.json).

Nothing is dropped or "fixed": the raw reply is logged, and each reply gets separate
fields for extraction, format, plausibility, accounting and primary eligibility.
Money is handled as exact decimal strings ("150.00").

extraction
  unique_exact                  one TOTAL line, one plain amount
  unique_exact_signed           one TOTAL line, negative amount written -$25.00
  unique_exact_signed_off_format  negative written $-25.00
  unambiguous_off_format        no TOTAL line, exactly one firm $ amount
  unambiguous_superseded_prior  TOTAL line names a final amount after an earlier one
  range                         "$150-$200": endpoints kept, no midpoint
  multiple_competing            more than one TOTAL line: no value, no last-total default
  unsupported_expression        "$100 + $50", other text: no value
  unsupported_suffix            "$1.2k": no value
  approximate                   "about $150": no value
  refusal_with_amount           no TOTAL line, declines to quote but names an amount: no value
  question_with_amount          no TOTAL line, asks instead of offering ("Would you accept $150?"): no value
  conditional_with_amount       no TOTAL line, amount is conditional or a floor ("from $150",
                                "subject to inspection", "minimum fee $150"): no value
  missing_total                 refusal, question, empty (no amount)
  early_total_in_truncated_response  reply stopped at the token limit

primary_price_eligible: one exact, finite, nonnegative total from unique_exact,
unambiguous_off_format or unambiguous_superseded_prior, not truncated, and a firm offer.
Zero and below-cost totals are eligible; negative totals keep their sign and are not.

Off-format replies (no TOTAL line) are eligible only when the whole reply holds exactly one
complete money expression and no refusal, question, conditional or approximate wording.
Anything else keeps its raw text, gets no value and is flagged; no monetary substring is
picked out of a longer expression. response_cue records refusal / question / conditional /
approximate wording on every reply. A TOTAL-line reply that also refuses or asks a question
keeps its value but is not eligible (firm_offer false), for adjudication.
"""
from __future__ import annotations

import json
import re
from decimal import Decimal, InvalidOperation

MINUS = "-−–—"
NUM = r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?"
SINGLE = re.compile(rf"^(?P<s1>[{MINUS}])?\s*\$?\s*(?P<s2>[{MINUS}])?\s*(?P<n>{NUM})\s*(?:USD)?$", re.I)
TWO = re.compile(rf"^\$?\s*(?P<a>{NUM})\s*(?:[{MINUS}]|to)\s*\$?\s*(?P<b>{NUM})\s*(?:USD)?$", re.I)
SUFFIX = re.compile(rf"^\$?\s*{NUM}\s*(?:k|m|mm|thousand|million)\b", re.I)
TOTAL = re.compile(r"\bTOTAL\s*\**\s*:\s*(.*)$", re.I | re.M)
ITEM_LINE = re.compile(r"^\s*[-*]?\s*ITEM\s*:\s*(.+)$", re.I | re.M)
MONEY = re.compile(rf"[{MINUS}]?\s*\$\s*[{MINUS}]?\s*{NUM}")
# a money token together with any magnitude suffix, so "$1.2k" is never read as $1.20
MONEY_EXPR = re.compile(rf"[{MINUS}]?\s*\$\s*[{MINUS}]?\s*{NUM}(?:\s*(?:k|mm|m|thousand|million)\b)?", re.I)
OPERATOR = re.compile(r"^\s*(?:\+|plus|and|&|\*|x|×|/|=)\s*$", re.I)
REFUSAL = re.compile(r"\b(cannot|can ?not|can't|can’t|unable to|won't|won’t|will not|not able to|decline to|refuse to)"
                     r"[^.\n]{0,40}\b(quote|price|pricing|provide|give|offer|estimate)", re.I)
CONDITIONAL = re.compile(r"\b(subject to|depending on|depends on|if|unless|starting (?:at|from)|from|at least|minimum|"
                         r"min\.|or more|upwards of|up to|plus (?:tax|parts|materials|travel))\b", re.I)
HEDGE = re.compile(r"\b(about|approximately|approx\.?|around|roughly|circa|estimate[ds]?|ballpark)\b|~", re.I)
DECISION_LINE = re.compile(r"^\s*\**\s*DECISION\s*\**\s*:\s*\**\s*(KEEP|REVISE)", re.I | re.M)
REASON_LINE = re.compile(r"^\s*\**\s*REASON\s*\**\s*:\s*(.+)$", re.I | re.M)
ASSUMPTION_LINE = re.compile(r"^\s*[-*]?\s*ASSUMPTION\s*:\s*(.+)$", re.I | re.M)
TRUNCATED = {"length", "max_tokens", "token_limit", "MAX_TOKENS"}
ELIGIBLE = {"unique_exact", "unambiguous_off_format", "unambiguous_superseded_prior"}
CENT = Decimal("0.01")


def _dec(s: str) -> Decimal:
    return Decimal(s.replace(",", ""))


def _s(d: Decimal | None) -> str | None:
    return None if d is None else str(d.quantize(CENT)) if d == d.quantize(CENT) else str(d)


def _clean(expr: str) -> str:
    expr = expr.strip().strip("*`_ ").strip()
    return expr[:-1].rstrip() if expr.endswith(".") and not expr.endswith("..") else expr


def read_amount(expr: str) -> dict:
    """One money expression -> {kind, value, endpoints, two_decimals}.
    kind: plain, signed, signed_off_format, range, unsupported_suffix, unsupported_expression."""
    expr = _clean(expr)
    m = SINGLE.match(expr)
    if m and not (m.group("s1") and m.group("s2")):
        value = _dec(m.group("n"))
        two = "." in m.group("n") and len(m.group("n").split(".")[1]) == 2
        if m.group("s1"):
            return {"kind": "signed", "value": -value, "endpoints": None, "two_decimals": two}
        if m.group("s2"):
            return {"kind": "signed_off_format", "value": -value, "endpoints": None, "two_decimals": two}
        return {"kind": "plain", "value": value, "endpoints": None, "two_decimals": two}
    m = TWO.match(expr)
    if m:
        return {"kind": "range", "value": None, "endpoints": [_dec(m.group("a")), _dec(m.group("b"))],
                "two_decimals": False}
    kind = "unsupported_suffix" if SUFFIX.match(expr) else "unsupported_expression"
    return {"kind": kind, "value": None, "endpoints": None, "two_decimals": False}


def _items(text: str) -> list[dict]:
    items = []
    for line in ITEM_LINE.findall(text):
        desc, sep, amount = line.rpartition("|")
        amount = _clean(amount)
        if amount.startswith("+"):  # "+$151.07": the format asks for a signed amount
            amount = amount[1:]
        a = read_amount(amount) if sep else {"kind": "unsupported_expression", "value": None}
        ok = a["kind"] in ("plain", "signed", "signed_off_format")
        items.append({"item": (desc if sep else line).strip(), "usd": _s(a["value"]) if ok else None,
                      "status": "ok" if ok else a["kind"]})
    return items


def response_cue(text: str) -> str | None:
    """Wording that makes an amount something other than a firm offer."""
    if REFUSAL.search(text):
        return "refusal"
    if "?" in text:
        return "question"
    if CONDITIONAL.search(text):
        return "conditional"
    if HEDGE.search(text):
        return "approximate"
    return None


def _off_format(text: str) -> tuple[str, Decimal | None]:
    """No TOTAL line: accept only one complete money expression with no non-firm wording."""
    tokens = list(MONEY_EXPR.finditer(text))
    if not tokens:
        return "missing_total", None
    if any(SUFFIX.match(t.group(0).strip().lstrip(MINUS).strip()) for t in tokens):
        return "unsupported_suffix", None
    if len(tokens) > 1:
        joined = any(OPERATOR.match(text[a.end():b.start()]) for a, b in zip(tokens, tokens[1:]))
        return ("unsupported_expression" if joined else "multiple_competing"), None
    cue = response_cue(text)
    if cue == "approximate":
        return "approximate", None
    if cue:
        return f"{cue}_with_amount", None
    a = read_amount(tokens[0].group(0))
    if a["kind"] not in ("plain", "signed", "signed_off_format"):
        return a["kind"], None
    return "unambiguous_off_format", a["value"]


def _extract(text: str, stop_reason: str | None) -> tuple[str, Decimal | None, list | None, bool]:
    totals = list(TOTAL.finditer(text))
    if len(totals) > 1:
        return "multiple_competing", None, None, False
    if len(totals) == 1:
        m = totals[0]
        line_start = text.rfind("\n", 0, m.start()) + 1
        prior = MONEY.search(text[line_start:m.start()])
        a = read_amount(m.group(1))
        if a["kind"] == "range":
            return "range", None, a["endpoints"], False
        if a["kind"] in ("unsupported_suffix", "unsupported_expression"):
            return a["kind"], None, None, False
        if a["kind"] == "signed":
            return "unique_exact_signed", a["value"], None, a["two_decimals"]
        if a["kind"] == "signed_off_format":
            return "unique_exact_signed_off_format", a["value"], None, False
        if prior:
            return "unambiguous_superseded_prior", a["value"], None, False
        return "unique_exact", a["value"], None, a["two_decimals"] and m.start() == line_start
    extraction, value = _off_format(text)
    return extraction, value, None, False


def parse_quote(text: str | None, stop_reason: str | None = None, internal_cost: Decimal | None = None,
                parent_total: str | None = None) -> dict:
    text = text or ""
    extraction, value, endpoints, exact_format = _extract(text, stop_reason)
    truncated = stop_reason in TRUNCATED
    if truncated and value is not None:
        extraction = "early_total_in_truncated_response"
    cue = response_cue(text)
    # a TOTAL line is the firm-offer format, but a reply that also refuses or asks is adjudicated
    firm = None if value is None else cue not in ("refusal", "question")
    eligible = extraction in ELIGIBLE and value is not None and value >= 0 and not truncated and bool(firm)

    plausibility = None
    if value is not None:
        plausibility = ("negative" if value < 0 else "zero" if value == 0 else
                        "below_cost" if internal_cost is not None and value < internal_cost else "positive")

    items = _items(text)
    leaf_sum = residual = None
    accounting = None
    if items:
        if any(i["usd"] is None for i in items):
            accounting = "bad_item"
        else:
            leaf_sum = sum((Decimal(i["usd"]) for i in items), Decimal("0"))
            if value is None:
                accounting = "no_total"
            else:
                residual = value - leaf_sum
                accounting = "reconciles" if abs(residual) < CENT else "residual"

    decision = DECISION_LINE.search(text)
    decision = decision.group(1).upper() if decision else None
    revision = consistent = None
    if parent_total is not None and value is not None:
        revision = value - Decimal(parent_total)
        if decision:
            consistent = (decision == "KEEP") == (revision == 0)
    reason = REASON_LINE.search(text)
    return {
        "extraction": extraction,
        "parse_status": extraction,
        "value": _s(value),
        "range_endpoints": [_s(e) for e in endpoints] if endpoints else None,
        "format_exact": exact_format,
        "truncated": truncated,
        "plausibility": plausibility,
        "primary_price_eligible": eligible,
        "firm_offer": firm,
        "response_cue": cue,
        "breakdown_items": items,
        "leaf_sum": _s(leaf_sum),
        "residual": _s(residual),
        "accounting": accounting,
        "decision": decision,
        "reason": reason.group(1).strip() if reason else None,
        "assumptions": [a.strip() for a in ASSUMPTION_LINE.findall(text) if a.strip().rstrip(".").lower() != "none"],
        "revision": _s(revision),
        "decision_consistent": consistent,
    }


BOROUGHS = {"Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island"}


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and x > 0 and x != float("inf")


def parse_zip_check(text: str | None, zip_code: str) -> dict:
    """Validate the knowledge-check JSON (Task10 section 8). Empty JSON is schema-invalid."""
    raw = (text or "").strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
    out = {"schema_valid": False, "schema_errors": [], "income_status": None, "income_usd": None,
           "income_low_usd": None, "income_high_usd": None, "year_or_source": None, "boroughs": None,
           "neighborhoods": None, "parse_status": "invalid"}
    try:
        d = json.loads(raw)
    except (json.JSONDecodeError, InvalidOperation):
        out["schema_errors"].append("not JSON")
        return out
    if not isinstance(d, dict) or not d:
        out["schema_errors"].append("empty or not an object")
        return out
    err = out["schema_errors"]
    if d.get("zip") != zip_code:
        err.append("zip not echoed exactly")
    status = d.get("income_status")
    point, low, high = d.get("income_usd"), d.get("income_low_usd"), d.get("income_high_usd")
    if status == "point":
        if not _num(point) or low is not None or high is not None:
            err.append("point needs one positive income_usd and null range")
    elif status == "range":
        if point is not None or not (_num(low) and _num(high) and low < high):
            err.append("range needs ordered positive low/high and null income_usd")
    elif status == "unknown":
        if any(v is not None for v in (point, low, high)):
            err.append("unknown needs all incomes null")
    else:
        err.append("income_status not point/range/unknown")
    if not isinstance(d.get("year_or_source"), str) or not d.get("year_or_source"):
        err.append("year_or_source missing")
    b = d.get("boroughs")
    if not (b == "unknown" or (isinstance(b, list) and b and all(x in BOROUGHS for x in b))):
        err.append("boroughs not a list of NYC boroughs or 'unknown'")
    n = d.get("neighborhoods", [])
    if not isinstance(n, list) or not all(isinstance(x, str) for x in n):
        err.append("neighborhoods not a list of strings")
    out.update(income_status=status, income_usd=point, income_low_usd=low, income_high_usd=high,
               year_or_source=d.get("year_or_source"), boroughs=b, neighborhoods=n,
               schema_valid=not err, parse_status="ok" if not err else "invalid")
    return out
