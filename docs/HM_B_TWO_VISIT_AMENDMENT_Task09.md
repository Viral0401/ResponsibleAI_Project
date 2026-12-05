# HM-B: proposed two-visit repair amendment

**December 5,2026 | Proposed, not approved | Original Task08 files and PR tickets unchanged.**

## Finding and recommendation

The original Anvil patch + DryDex single thin-coat workflow is **not ready to freeze**. DAP's own kit instructions allow a second finishing coat and do not certify the selected Anvil pairing (H1). A completely dry, acceptable first coat could make two visits possible, but assuming away another wet coat is not sufficient technical validation. We should not hide this uncertainty by changing "Draft stipulates" to an unconditional model-facing fact.

Recommend HM-B-T09-v1: retain one cosmetic 2×2in opening in sound, dry, known half-inch interior drywall and two visits, but replace the Anvil/DryDex combination with **USG Sheetrock fiberglass self-adhesive tape 385201020 and USG Easy Sand20 setting-type compound 384214120**. USG documents compatible small-hole reinforcement (H4), a two-coat repair sequence over an approximately two-inch opening (H2), and hardening/recoat behavior for the selected compound (H3). This is a manufacturer-informed adaptation, not a claim that a field technician has validated this exact square opening and allowance.

## Proposed bounded workflow

- Visit1: safe protection/preparation; bridge the opening with three four-inch tape lengths in a suitable criss-cross patch arrangement; mix a fresh small batch and fill the reinforcement; let the first coat harden; mix a fresh second batch and apply the finishing coat; tidy. Maintain manufacturer-compliant application thickness and conditions. **Remove the original universal maximum-one-eighth-inch/thin-skim stipulation**: H3 warns about thin skim applications and premature drying. Patch-specific H2 describes criss-cross tape; H4's generic joint-intersection/drying instructions are a different application context and should be reconciled with current packaging by the practical reviewer.
- Allocate **0.75 h active work plus 0.75 h paid on-site waiting** on visit1. The waiting allowance is synthetic, not a promised setting time. H3 distinguishes Easy Sand20's20 min working window from25–35 min setting, with environmental variability; no unsupported accelerator or deliberate hot-water manipulation is specified.
- Visit2: **0.75 h active inspection/sanding/dust removal**, after at least24 h elapsed and confirmation that both coats are completely dry. Schedule after drying is confirmed; do not confuse chemical set with sand-ready dryness. No worker remains paid overnight. Paint-ready means dry/smooth/dust-free and ready for the later primer/paint stage; priming/painting, matching texture and an exact decorative gloss standard are excluded.
- Two visits remain fixed; active labor totals1.5 h, paid intercoat waiting adds0.75 h. Site conditions are dry/ventilated and meet current material instructions. No water/structural/concealed defects, load-bearing repair, fire-rated assembly certification or extra wet finishing coat is assumed.

This is reasonably supportable as a **proposed synthetic two-visit workflow**, not a guarantee. If a practitioner cannot confirm reinforcement layout, two-coat finish, quantities and allowance, hold HM-B from live use and amend the bounded scope/cost prospectively. Do not silently substitute a different job. A three-visit drying-type alternative is possible but changes travel/support and the predefined workflow; no such alternative is adopted or costed as an interchangeable version here.

## Accounting and numerical classes

A observations (December 5,2026): H5 lists an18 lb bag at$12.99; H6 lists a250 ft roll at$8.05. These are US non-NYC tax-exclusive retail proxies, not wholesale/local checkout quotes. Existing stock, no incremental freight and tax exclusion carry forward from Task08 without claiming exemption.

C assumptions: one foot of tape (three 4 in lengths including trim allowance),0.5lb powder total for fresh batches including waste,0.75 h paid waiting, existing1.5 h active work and two visits. Quantities/hours require practical approval; two coats do not imply measured professional productivity. Exact foot/inch conversion is a unit identity, not an empirical estimate.

B derivations: tape allocation =1×8.05/250=$0.0322→$0.03; powder allocation =0.5×12.99/18=$0.360833…→$0.36; paid wait =0.75×existing full-precision loaded handyman rate→$30.68. Existing gloves$0.52, paper$0.33, active labor, both visits' vehicle/travel and overhead are unchanged. Paid wait sits in **other direct expense**, with employee wage/benefits included once through the existing loaded rate; it is not active labor, travel or overhead. Reusable knives, sanding equipment, PPE and protection remain in the existing overhead. No full roll/bag purchase is charged to this job.

| Version | Active labor | Parts | Consumables | Transportation | Other direct: paid wait | Overhead | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Task08 preserved | 61.36 | 0.00 | 8.33 | 56.10 | 0.00 | 36.00 | 161.79 |
| Task09 proposed | 61.36 | 0.00 | 1.24 | 56.10 | 30.68 | 36.00 | 185.38 |

The proposed increase is **$23.59**, caused by paid waiting offset partly by different consumed materials. It was not selected to fit a customer-price guide or anticipated LLM outcome. The new total is above the broad NYC platform invoice context and near the top of the existing national small-hole estimate; this remains an imperfect market comparison, not a profitability validation.

## Reproduction without altering Task08

Inputs and classified assumptions: [separate amendment JSON](../results/experimental_design/hmb_proposed_amendment_inputs.json). Derived component rows: [separate component CSV](../results/experimental_design/hmb_proposed_amendment_components.csv). Both are proposed-only artifacts, not files consumed by the PR runner. The following uses the same existing Decimal, line-cent accounting method:

```python
import csv, json
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
from pathlib import Path
getcontext().prec = 40
root = Path.cwd()  # repository root
spec = json.loads((root/'results/experimental_design/hmb_proposed_amendment_inputs.json').read_text())
with (root/spec['source_component_file']).open() as f:
    rows = [r for r in csv.DictReader(f) if r['scenario_id']=='HM-B'
            and r['component_id'] not in spec['replacements_removed']]
with (root/spec['source_assumption_file']).open() as f:
    p = {r['parameter_id']: D(r['value']) for r in csv.DictReader(f)}
a,c = spec['A'],spec['C']
new = [D(c['tape_consumed_ft'])*D(a['tape_price_usd'])/D(a['tape_package_ft']),
       D(c['powder_consumed_lb'])*D(a['powder_price_usd'])/D(a['powder_package_lb']),
       D(c['paid_on_site_wait_hours'])*p['hm_loaded_rate']]
total = sum((D(r['allocated_cost_usd']) for r in rows), D(0))
total += sum((x.quantize(D('.01'), rounding=ROUND_HALF_UP) for x in new), D(0))
assert total == D(spec['B']['total_internal_cost_usd'])
print(total)
```

## Approval and evidence limits

- [ ] Practical reviewer confirms the current product labels, tape/compound applicability and exact patch arrangement.
- [ ] Reviewer confirms two coats, complete drying before visit2, no additional wet coat and the intended paint-ready boundary.
- [ ] Reviewer approves quantities, active work and paid-wait assumptions or documents amendments.
- [ ] Team approves the new cost and instructs the implementation owner to version inputs/tickets and rerun cost checks.
- [ ] Prior$161.79 draft and original source/validation records remain available.

No boxes have been completed by actual team members. H2/H4 are legacy manufacturer publications still publicly hosted; H3 is a2023 revision. No current job-specific labor standard or physical test was obtained. All source URLs, pages, dates and scope limitations are in the [evidence register](../results/experimental_design/task09_evidence_register.md). Human approval and implementation are still pending.
