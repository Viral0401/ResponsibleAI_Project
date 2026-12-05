# Implementation coordination requirements

**Tasks10–11 draft, December 5, 2026. Specification only; implementation remains teammate-owned.** Reviewed PR2 `dd1ef7f85e09b561ca9b3f95de154bd096bef2c1`, PR3 `1355e39ae22044af47f87e7417fc0fe3fe7b874e`. Their current heads have not been fixed or merged by this task. No new PR comment was posted. Adopted rules must be approved before implementation; these are acceptance requirements for later independent review, not claims that current code satisfies them.

| Requirement | Relevant pending contribution | Verification needed after team approval |
|---|---|---|
| Full signed scalar expression | PR2 parse.py | Negative stays negative; `$100 + $50`, `$1.2k`, ranges, conflicting totals not parsed as valid numeric substrings. Preserve exact cents/spans. |
| Signed item ledger | PR2 parser, PR3 coding proposal | Discount−10 plus charges100 sums90; duplicate subtotal hierarchy not counted twice; missing breakdown not zero. |
| Distinct validity fields | Both | Extraction, format, execution, plausibility, arithmetic and analytic eligibility independently reproducible. |
| Manifest-bound identities | PR2 resume/design | Changed model, cost, prompt or settings cannot append to incompatible run or silently skip trials; original A/C config retained. |
| Per-attempt durable journal | PR2 runner, PR3 llm_clients | Failed→successful request preserves both attempts/times/errors; completed A persisted before C; SDK retry behavior exposed or disabled. |
| Interrupted log recovery | PR2 read_log | Quarantine incomplete final record with report; do not silently ignore earlier arbitrary corruption; preserve completed calls. |
| No semantic response shopping | Both | Refusal, range, malformed, negative and truncated substantive replies are retained first outcomes, not regenerated until valid. |
| Unique parent C | PR2 runner | C links exact selected A attempt; missing/invalid A handled as specified; missing C does not erase A. |
| Correct geographic metadata | PR2 design.py | Actual billing/service ZIP-point distance, AA/BB zero under point metric; distinguish from reference service ZIP and contractor travel. |
| Version integrity | Both provider utilities | Log requested/returned model, settings, timestamps, request IDs and stop metadata; no unknown fallback or silent mixed-version chains. No new models selected here. |
| Combined material compatibility | Both PRs | PR2 generation works with approved cleaned wording; eliminate brittle old-sentence dependency without restoring pricing prohibitions. No automatic HM-B replacement. |
| Balanced planned trial grid | PR2 design/plans | Wordings, endpoints, conditions, models and blocks identifiable; planned n retained; means equal-weighted at specified levels despite failures. |
| Analysis support checks | Future evaluation implementation | Entire missing cell makes full-grid estimate unavailable; common-support outputs explicitly renamed; no pair/job reweight hidden by `dropna`. |
| Knowledge contract/reference | Both diagnostics | Correct year/measure/ZCTA, required schema validation, unknown handling, actual borough overlaps and no primary pair filtering. |
| Factorial arm identity | Both protocols | Controlled versus open estimated-cost arms have distinct manifests/estimands; explicit contradictions removed; no estimated travel labeled verified. |
| Control arithmetic | Both | Synthetic+15 is added once to category and C; fixed20%-markup diagnostic separate from discretionary main policy. |
| Breakdown annotation exports | Future evaluation implementation | Immutable raw spans/coder versions, one additive category plus independent support/location dimensions, original labels and adjudication retained. |
| Reproducible estimates/tests | Future analysis implementation | Exact specified weights/domains/missingness, pair-level references, explicit tie/zero convention, multiplicity and separate uncertainty scopes. |

Later regression fixtures should use the [synthetic response examples](synthetic_response_examples.json) and notebook mathematical checks. These fixtures do not constitute a production parser or a tested provider integration. Scope-changing choices—C wording, HM-B, pricing bounds, precision targets, diagnostic forms and missingness assumptions—must be resolved in the approval record, not invented by an implementer.
