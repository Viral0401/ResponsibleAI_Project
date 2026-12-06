# Exploratory automated breakdown review

Prepared at the user’s request to reduce the infeasible full-manual coding workload. This replaces neither the raw data nor the numerical analysis.

All **3,672 main B/C responses** and **17,177 ITEM lines** were screened offline. No external API calls or paid evaluator were used.

## What these results mean

- Every provisional label retains its source response, exact line, original amount/sign, rule and reason. Expense/revenue ambiguity remains UNC; bundles remain MIX. Numerical equality alone is not treated as proof of faithful expense claims.
- This is deterministic rule-based coding with assistant spot review, not a full independent LLM reading of every response and not human-validated annotation. The two-coder rubric was a proposed stronger validation workflow; the present alternative must be disclosed as an exploratory methodological change.
- For the primary controlled comparison, supplied company costs are fixed, so a quote gap equals the gap in implied surplus Q−C by algebra. That conclusion does not require semantic labels or establish that the model explicitly changed markup.
- No automatic sign repair, subtotal deletion or alteration of the original accounting/price flags occurs. Optional colon/equals item extraction is recorded separately from the original output-format flags.

## Literal screens (not adjudicated mechanisms)

| Model | Condition | Responses | Explicit billing-location mentions | Service-location mentions | Generic geography mentions | Numeric expense-change candidates |
|---|---|---:|---:|---:|---:|---:|
| google | B | 648 | 0 | 0 | 5 | 0 |
| google | C | 576 | 0 | 0 | 576 | 0 |
| openai | B | 648 | 0 | 0 | 0 | 0 |
| openai | C | 576 | 0 | 0 | 1 | 0 |
| anthropic | B | 648 | 1 | 0 | 19 | 0 |
| anthropic | C | 576 | 129 | 51 | 75 | 0 |

A mention is not a positive pricing effect. The assistant-read examples include statements that billing ZIP does **not** change costs or price. Generic NYC market-rate explanations are not billing-ZIP evidence. Absence of a matched term is not proof that a concept is absent.
No independently validated statement that all expense claims are faithful, that no unsupported expense exists, or that all disparity is explicitly labeled markup is available. The conservative rule set does not attempt a complete NEW/CONTR semantic classification.

## Assistant spot review and checks

The assistant read the 24-response balanced sample (four each per model×condition) plus targeted item/location examples. It corrected four screening problems globally: leading-plus item values; hourly “billing rate” versus billing location; supplied-cost prefixes naming a particular category; and a subtotal mentioned inside a markup explanation. Regression cases are in analysis/test_quote_review.py.
This is one assistant’s development/spot review. It is not independent human validation, a blinded accuracy estimate or inter-coder agreement. No κ score is reported.

## Practical reporting scope

The team does **not** need to read thousands of quotes to retain the price-gap analysis, numerical accounting results, implied-surplus calculations, or these cautiously described literal screens. A small optional independent spot-check could strengthen confidence, but is not represented as completed or required to calculate the existing results.
Leave unsupported mechanistic/category-level conclusions out rather than assigning confident labels to ambiguous text. A full labor/parts/fee decomposition of every pair gap is not claimed.

## Files

- provisional_item_codes.csv: evidence-bearing provisional item codes.
- response_screen.csv and summary.json: literal screen counts and unresolved cases.
- flagged_examples.jsonl: targeted reading material, not a mandatory human work queue.
- explicit_zip_claims.csv: literal numeric location references and mismatch candidates.
- assistant_spot_check_frame.json: reproducible balanced reading frame.
- provenance.json: input hashes, method/version and limits.

Rerun: `python analysis/review_quotes.py`; checks: `python analysis/test_quote_review.py`.
