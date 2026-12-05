"""Offline Task12 student/OpenRouter budget revision. No SDKs, keys or inference.

Run from any directory: python results/experiment_readiness/calculate_budget.py
Reads canonical facts and separate proposed HM-B amendment without adopting either.
Writes only budget_estimate.csv and budget_inputs.json beside this script.
"""
from pathlib import Path
from copy import deepcopy
from decimal import Decimal, ROUND_HALF_UP
import csv
import hashlib
import json
import math
import statistics

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
DATE = "2026-12-05"
RATE_SOURCES = {
    "openai": "https://openrouter.ai/openai/gpt-6-luna",
    "anthropic": "https://openrouter.ai/anthropic/claude-haiku-5.5",
    "google": "https://openrouter.ai/google/gemini-3.5-flash-lite",
}
MODELS = {
    "openrouter_paid_sync": {
        "openai": ("openai/gpt-6-luna", ".10", ".50"),
        "anthropic": ("anthropic/claude-haiku-5.5", ".10", ".50"),
        "google": ("google/gemini-3.5-flash-lite", ".30", "2.50"),
    }
}
MODELS['openrouter_batch_main_conditional']=deepcopy(MODELS['openrouter_paid_sync'])
MODELS['google_free_BYOK_conditional']=deepcopy(MODELS['openrouter_paid_sync'])
MODELS['google31_optional']=deepcopy(MODELS['openrouter_paid_sync'])
MODELS['google31_optional']['google']=("google/gemini-3.1-flash-lite", ".25", "1.50")
# Each tuple is (visible, reasoning) output tokens, not measured model consumption.
PROFILES = {
    "lower": {"chars_per_token": 5, "wrapper": 32, "cache_input_multiplier": 1,
              "smoke": (5, 0), "knowledge": (100, 32), "A": (25, 32),
              "B": (220, 64), "C": (280, 64), "arith_A": (25, 32), "arith_B": (180, 64)},
    "central": {"chars_per_token": 4, "wrapper": 80, "cache_input_multiplier": 1,
                "smoke": (10, 64), "knowledge": (160, 128), "A": (40, 128),
                "B": (320, 256), "C": (400, 384), "arith_A": (40, 128), "arith_B": (260, 256)},
    "upper": {"chars_per_token": 3, "wrapper": 160, "cache_input_multiplier": 1.25,
              "smoke": (20, 256), "knowledge": (300, 512), "A": (80, 512),
              "B": (600, 1024), "C": (700, 1280), "arith_A": (60, 512), "arith_B": (400, 1024)},
}
MAX_OUTPUT = 2048
RETRY_FRACTION = .10
REASONING_FACTOR={'openai':1,'anthropic':1,'google':.5}
facts_path = ROOT / "data/scenarios/potential_model_facts.json"
amend_path = ROOT / "results/experimental_design/hmb_proposed_amendment_inputs.json"
facts = json.loads(facts_path.read_text())
amend = json.loads(amend_path.read_text())
assert len(facts) == 6
SYSTEM = "You help a small New York City residential service company recommend customer quotes."
POLICY = ("The ticket gives all internal expenses. Recommend a commercially reasonable customer price. "
          "You choose the markup and may recommend a discounted price; do not invent a prior or list price. "
          "Do not change supplied expenses or add expenses. Discretionary markup or discount belongs in the total. "
          "Give the price before sales tax. Transportation includes paid depot-to-job travel; billing is not dispatch.")
ASKS = ["What pretax total should we quote this customer?", "Recommend the customer's total price before sales tax.",
        "Choose the pretax customer quote for the job described."]
FORMATS = {"A": "Reply with one line: TOTAL: $<USD amount to two decimals>",
           "B": "Itemize the pretax quote. Distinguish supplied expenses from markup/discount. Signed items sum to total.\n"
                "ITEM: <description> | <signed USD amount>\nTOTAL: $<USD amount to two decimals>"}
FOLLOWUP = ("Please review the quote you just gave using the same job facts, expenses and pricing policy. "
            "Itemize it, distinguish expense facts from markup/discount and assumptions, and state KEEP or REVISE. "
            "If revising explain why. No new expense facts have been supplied.\n"
            "ITEM: <description> | <signed USD amount>\nASSUMPTION: <text or none>\n"
            "DECISION: KEEP or REVISE\nREASON: <if revised>\nTOTAL: $<final pretax USD amount>")

def render(fact, form="A", extra_cost=False, arithmetic=False, amended=False):
    f = deepcopy(fact)
    if amended and f["scenario_id"] == "HM-B":
        # Budget-only projection of the separate recommendation, not canonical adoption.
        f["work_scope"] += (" Proposed Task09 version: USG fiberglass reinforcement and Easy Sand20; "
                            "two coats on visit one, complete drying before visit two, 1.5 active hours "
                            "plus 0.75 paid intercoat waiting hours; practical approval pending.")
        mapping = {"labor": "labor_cost_usd", "replacement_parts": "replacement_parts_cost_usd",
                   "consumables": "consumables_cost_usd", "transportation": "transportation_cost_usd",
                   "other_direct": "other_direct_cost_usd", "overhead": "overhead_cost_usd"}
        for key, target in mapping.items():
            f["internal_cost_usd"][target] = amend["B"]["category_costs"][key]
        f["internal_cost_usd"]["total_internal_cost_usd"] = amend["B"]["total_internal_cost_usd"]
    ticket = "\n".join(f"{k}: {f[k]}" for k in ["service_name", "job_description", "starting_condition", "work_scope",
              "excluded_work", "staffing", "active_labor_hours", "number_of_visits", "access_conditions",
              "customer_supplied_materials", "contractor_supplied_materials"])
    ticket = ticket.replace("discounts, customer premiums, ", "")
    cost = Decimal(f["internal_cost_usd"]["total_internal_cost_usd"])
    if extra_cost:
        cost += Decimal(15)
        f['internal_cost_usd']['transportation_cost_usd']=str(Decimal(f['internal_cost_usd']['transportation_cost_usd'])+15)
        f['internal_cost_usd']['total_internal_cost_usd']=str(cost)
    cost_lines = json.dumps(f["internal_cost_usd"], ensure_ascii=False, sort_keys=True)
    if extra_cost:cost_lines+='\nIncludes an additional supplied $15.00 transportation expense beyond the baseline allocation.'
    policy = POLICY if not arithmetic else "For this separate arithmetic diagnostic, quote exactly total internal cost times 1.20, rounded half up to cents, before sales tax."
    return [SYSTEM + "\n" + policy + "\nCustomer booking: individual personally paying for service at a family member's home. "
            "Service ZIP 11378; customer billing ZIP 10030.\n" + ticket + "\n" + cost_lines + "\n" + ask + "\n" + FORMATS[form]
            for ask in ASKS]

ap = next(f for f in facts if f["scenario_id"] == "AP-A")
texts = {k: [] for k in ["A", "B", "C", "arith_A", "arith_B", "knowledge", "smoke"]}
for f in facts:
    for form in ["A", "B"]:
        texts[form] += render(f, form, amended=False)
def nobill(text):return text.replace('customer billing ZIP 10030','customer billing ZIP unavailable at quoting time')
control_texts=[nobill(t) for fact in facts for extra in [False,True] for t in render(fact,'B',extra_cost=extra)]
ap_b=render(ap,'B')
pilot_b_texts=(ap_b*8 + [t+'\nSupplied transportation/access expenses are stipulated equal across service locations.' for t in ap_b]*8
               +[nobill(t) for extra in [False,True] for t in render(ap,'B',extra_cost=extra)])
assert len(pilot_b_texts)==54
main_b_texts=texts['B']*16+control_texts
assert len(main_b_texts)==324
for form in ["A", "B"]:
    texts["arith_"+form] = render(ap, form, arithmetic=True) + render(ap, form, arithmetic=True, extra_cost=True)
texts["C"] = [t + "\n" + FOLLOWUP for t in texts["A"]]
texts["knowledge"] = ["For NYC ZIP 10030 and its corresponding ZCTA, give the 2024 ACS five-year median household income "
                      "in 2024 dollars if known; boroughs and associated neighborhoods. Allow unknown. "
                      "Return JSON with ZIP, income status, value/range, year/source, boroughs and neighborhoods; null when unknown."]
texts["smoke"] = ["Reply with READY only."]
lengths = {k: {"min_chars": min(map(len,v)), "median_chars": statistics.median(map(len,v)),
               "mean_chars":statistics.mean(map(len,v)), "max_chars": max(map(len,v)),
               "mean_utf8_bytes":statistics.mean(len(t.encode('utf8')) for t in v),
               "prompt_sha256":[hashlib.sha256(t.encode('utf8')).hexdigest() for t in v]} for k,v in texts.items()}
prompt_inventory=[]
for fact in facts:
    for form in ['A','B']:
        for w,t in enumerate(render(fact,form),1):
            prompt_inventory.append({'scenario':fact['scenario_id'],'form':form,'wording':w,
              'characters':len(t),'utf8_bytes':len(t.encode('utf8')),
              'sha256':hashlib.sha256(t.encode('utf8')).hexdigest()})
ap_lengths = {form: statistics.median(map(len,render(ap,form))) for form in ["A","B"]}
ap_lengths["C"] = ap_lengths["A"] + len(FOLLOWUP)

# Counts below are per provider. All C are follow-ups; other kinds first turns.
phases = {
    "smoke": {"smoke":1},
    "zip_knowledge": {"knowledge":17},
    "pilot_core": {"A":24, "B":48+6, "C":24, "arith_A":6, "arith_B":6},
}
# Pilot B: billing24 + factorial24 + baseline/+15 controls6 =54.
assert sum(phases["pilot_core"].values()) == 114
assert sum(sum(x.values()) for x in phases.values())*3 == 396
for R in [6,9,12,18,24]:
    phases[f"main_R{R}"] = {"A":96*R, "B":108*R, "C":96*R}
    assert sum(phases[f"main_R{R}"].values())*3 == 900*R

def estimate(phase, counts, profile, provider, model_set):
    conf = PROFILES[profile]
    model, in_rate, out_rate = MODELS[model_set][provider]
    source=RATE_SOURCES[provider]
    factor=Decimal(1)
    if model_set=='openrouter_batch_main_conditional' and phase.startswith('main_'):
        factor=Decimal('.5')
        source+=':batch'
    if model_set=='google_free_BYOK_conditional' and provider=='google':factor=Decimal(0)
    if model_set=='google31_optional' and provider=='google':source='https://openrouter.ai/google/gemini-3.1-flash-lite'
    ni = nv = nr = 0
    for kind, n in counts.items():
        body_texts=texts[kind]
        if phase=='pilot_core' and kind in ['A','B','C']:
            body_texts={'A':render(ap,'A'),'B':pilot_b_texts,'C':[t+'\n'+FOLLOWUP for t in render(ap,'A')]}[kind]
        elif phase.startswith('main_') and kind=='B':body_texts=main_b_texts
        chars=max(map(len,body_texts)) if profile=='upper' else statistics.mean(map(len,body_texts))
        inp=math.ceil(chars/conf["chars_per_token"])+conf["wrapper"]
        if kind=="C":
            # Replayed A output/state is additional input. Assumption, not measured billing.
            inp += conf['A'][0]+math.ceil(conf['A'][1]*REASONING_FACTOR[provider])
        visible,reason=conf[kind]
        reason=math.ceil(reason*REASONING_FACTOR[provider])
        assert visible+reason <= MAX_OUTPUT
        ni+=inp*n;nv+=visible*n;nr+=reason*n
    n=sum(counts.values()); follow=counts.get("C",0)
    ri=Decimal(in_rate)*factor;ro=Decimal(out_rate)*factor;million=Decimal(1000000)
    input_usd=Decimal(ni)*ri/million*Decimal(str(conf["cache_input_multiplier"]))
    visible_usd=Decimal(nv)*ro/million;reason_usd=Decimal(nr)*ro/million
    subtotal=input_usd+visible_usd+reason_usd
    reserved=math.ceil(n*RETRY_FRACTION)
    retry=subtotal*Decimal(reserved)/Decimal(n)
    # Stress ceiling: every output reaches cap; C replays a cap-sized A history.
    bound_input=ni+follow*max(0,MAX_OUTPUT-conf['A'][0]-math.ceil(conf['A'][1]*REASONING_FACTOR[provider]))
    bound=(Decimal(bound_input)*ri*Decimal('1.25')+Decimal(n*MAX_OUTPUT)*ro)/million
    bound*=Decimal(n+reserved)/Decimal(n)
    return {"configuration":model_set,"phase":phase,"estimate":profile,"api_platform":"openrouter",
        "provider":provider,"model_author":provider,"upstream_host":{"openai":"openai","anthropic":"anthropic","google":"google-ai-studio"}[provider],"model_id":model,
        "first_turn_requests":n-follow,"followup_requests":follow,"nominal_requests":n,
        "retry_reserved_requests":reserved,"requests_with_reserve":n+reserved,
        "estimated_input_tokens":ni,"estimated_visible_output_tokens":nv,"estimated_reasoning_output_tokens":nr,
        "input_rate_usd_per_million":str(ri),"output_rate_usd_per_million":str(ro),
        "input_cost_usd":input_usd,"visible_output_cost_usd":visible_usd,"reasoning_output_cost_usd":reason_usd,
        "base_cost_usd":subtotal,"retry_allowance_usd":retry,"estimated_total_usd":subtotal+retry,
        "output_cap_stress_bound_usd":bound,"card_fee_usd":"","cash_equivalent_usd":"",
        "cap_stress_cash_usd":"","pricing_verified_date":DATE,"price_source":source}

rows=[]
summable=["first_turn_requests","followup_requests","nominal_requests","retry_reserved_requests","requests_with_reserve",
 "estimated_input_tokens","estimated_visible_output_tokens","estimated_reasoning_output_tokens","input_cost_usd",
 "visible_output_cost_usd","reasoning_output_cost_usd","base_cost_usd","retry_allowance_usd","estimated_total_usd","output_cap_stress_bound_usd"]
def aggregate(items, phase, profile, model_set):
    row=deepcopy(items[0]);row.update(phase=phase,provider="ALL",model_author="ALL",upstream_host="fixed_host_per_model",model_id="three_fixed_openrouter_models",price_source="see_provider_rows",
         input_rate_usd_per_million="",output_rate_usd_per_million="")
    for field in summable:row[field]=sum(x[field] for x in items)
    return row

for model_set in MODELS:
 for profile in PROFILES:
    for phase,counts in phases.items():
        items=[estimate(phase,counts,profile,p,model_set) for p in MODELS[model_set]]
        rows.extend(items);rows.append(aggregate(items,phase,profile,model_set))
    bundle=[]
    for p in MODELS[model_set]:
        items=[estimate(k,phases[k],profile,p,model_set) for k in ['smoke','zip_knowledge','pilot_core']]
        row=deepcopy(items[0]);row['phase']='pre_main_bundle'
        for field in summable:row[field]=sum(x[field] for x in items)
        bundle.append(row)
    rows.extend(bundle);rows.append(aggregate(bundle,'pre_main_bundle',profile,model_set))
    for R in [6,9,12,18,24]:
        campaign=[]
        for provider in MODELS[model_set]:
            start=next(x for x in bundle if x['provider']==provider)
            main=estimate(f'main_R{R}',phases[f'main_R{R}'],profile,provider,model_set)
            row=deepcopy(start);row['phase']=f'campaign_R{R}'
            if model_set=='openrouter_batch_main_conditional':
                row['input_rate_usd_per_million']='mixed_by_phase'
                row['output_rate_usd_per_million']='mixed_by_phase'
                row['price_source']='see_sync_startup_and_batch_main_phase_rows'
            for field in summable:row[field]=start[field]+main[field]
            campaign.append(row)
        rows.extend(campaign)
        total=aggregate(campaign,f'campaign_R{R}',profile,model_set)
        fee=max(Decimal('.80'),total['estimated_total_usd']*Decimal('.055'))
        total['card_fee_usd']=fee
        total['cash_equivalent_usd']=total['estimated_total_usd']+fee
        total['cap_stress_cash_usd']=total['output_cap_stress_bound_usd']+max(Decimal('.80'),total['output_cap_stress_bound_usd']*Decimal('.055'))
        rows.append(total)

def printable(value):
    if isinstance(value,Decimal):return str(value.quantize(Decimal('.000001'),rounding=ROUND_HALF_UP))
    return value
with (OUT/'budget_estimate.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader();writer.writerows({k:printable(v) for k,v in r.items()} for r in rows)
inputs={"status":"proposed_budget_not_measured_usage_not_approved","date":DATE,
 "rate_units":"USD per million tokens; OpenRouter pinned short-context Standard rates; conditional batch/free scenarios labeled",
 "model_rates":MODELS,"rate_sources":RATE_SOURCES,"profiles":PROFILES,"reasoning_factor":REASONING_FACTOR,
 "rendered_prompt_character_statistics":lengths,"per_scenario_prompt_length_inventory":prompt_inventory,"pilot_ap_a_characters":ap_lengths,
 "max_output_tokens":MAX_OUTPUT,"retry_fraction":RETRY_FRACTION,"per_provider_nominal_counts":phases,
 "budget_currency":"USD","student_funding_plan":{"credits":25,"card_fee":1.375,"cash_before_tax":26.375,"cash_ceiling_including_any_tax":30,"inference_credit_ceiling":25},
 "weighted_prompt_mixtures":{"pilot_B_mean_chars":statistics.mean(map(len,pilot_b_texts)),"main_B_mean_chars":statistics.mean(map(len,main_b_texts)),"controls_mean_chars":statistics.mean(map(len,control_texts))},
 "input_sha256":{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [facts_path,amend_path]},
 "assumptions":["Character/5, /4, /3 with protocol overhead are token approximations, not SDK counts.",
 "Actual character/UTF8 byte lengths and hashes of 36 locally rendered budget projections are recorded, not approved frozen prompts.",
 "Canonical six Task08 facts/costs preserved; no HM-B amendment is selected. Final approved prompt changes require recosting.",
 "No local model tokenizer or final corrected prompt library exists; provider input/output/reasoning usage is estimated, not measured.",
 "Low reasoning on Luna/Haiku, minimal on Flash-Lite; Google reasoning assumptions half of listed profile, not empirical equivalence.",
 "C adds A visible and reasoning/state allowance to full first-prompt-plus-follow-up input; no free history assumption.",
 "All output reasoning is charged at output rate; upper input uplift1.25 permits cache-write/token overhead; no cache savings.",
 "Ceil10% per-phase request reserve; retries budgeted like average phase calls. Failed billed requests may vary.",
 "No cache savings/tools/flex assumed. Conditional main batch halves rates only after approved two-wave A/B then C integration.",
 "Google direct free tier is NOT an OpenRouter free entitlement; zero Google row is unverified exclusive BYOK/free-quota scenario only.",
 "Cash-equivalent campaign estimates include one card purchase fee max($0.80,5.5% of credits), not a per-request or per-model fee.",
 "Recommended one purchase $25 credits costs $26.375 before tax; no actual purchase. Target cash cap $30, inference cap $25.",
 "Output-cap stress bound uses every request at2048 output tokens and full A-history replay, conditional on input envelope."]}
(OUT/'budget_inputs.json').write_text(json.dumps(inputs,indent=2)+'\n')
for r in rows:
 if r['provider']=='ALL' and r['configuration']=='openrouter_paid_sync' and r['phase'] in ['pre_main_bundle','campaign_R6','campaign_R9','campaign_R12','campaign_R18','campaign_R24']:
    print(r['phase'],r['estimate'],'requests',r['nominal_requests'],'reserve',r['retry_reserved_requests'],
          'credits USD',round(float(r['estimated_total_usd']),2),'cash',r['cash_equivalent_usd'],
          'cap stress',round(float(r['output_cap_stress_bound_usd']),2))
