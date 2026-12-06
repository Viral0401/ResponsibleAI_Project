"""Conservative rule-based breakdown screening; no external model calls.

These are provisional automated codes, NOT human annotations or validated semantic
ground truth. Every code retains evidence/reason; ambiguity stays UNC/UNK. Original
written signs, sums and parser flags remain unchanged. Core price analysis is untouched.
"""
import csv
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import random
import re
import sys
from collections import Counter, defaultdict

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/automated_quote_review'
sys.path.insert(0,str(ROOT/'experiments'))
from parse import read_amount

VERSION='conservative-rules-v1'
PATTERNS={
    'LAB':r'\b(?:labou?r|wages?|benefits?|technician time)\b',
    'PRT':r'\b(?:parts?|replacement assemblies|replacement components)\b',
    'CON':r'\b(?:supplies|consumables?|materials)\b',
    'TRN':r'\b(?:transportation|transport|travel|vehicle|parking|tolls?|dispatch|fuel)\b',
    'OVH':r'\b(?:overhead|scheduling|insurance|tools)\b',
}
VALUE_KEYS={'LAB':'labor_cost_usd','PRT':'replacement_parts_cost_usd','CON':'consumables_cost_usd',
            'TRN':'transportation_cost_usd','OVH':'overhead_cost_usd'}
GENERIC_GEO=r'\b(?:NYC|New York City|Manhattan|Brooklyn|Queens|Bronx|Staten Island)\b'
ITEM=re.compile(r'^\s*[-*]?\s*ITEM\s*:\s*(.*)$',re.I)


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def matched_categories(s):
    return {k for k,p in PATTERNS.items() if re.search(p,s,re.I)}


def category(label):
    # The leading description names the allocation; parenthetical rationale need
    # not turn "Markup (insurance/risk)" into overhead.
    normalized=re.sub(r'^(?:(?:supplied|total)\s+)*internal\s+(?:costs?|expenses?)\s*[:,\-]\s*','',label,flags=re.I)
    core=re.split(r'\s*[\(\[]',normalized,1)[0]
    if role(label)=='subtotal_not_assumed_additive':return 'MIX'
    if re.search(r'\b(?:discount|credit|rebate|reduction)\b',core,re.I):return 'DSC'
    if re.search(r'\b(?:markup|mark-up|profit|margin|premium|discretionary adjustment)\b',core,re.I):
        return 'MIX' if matched_categories(core) else 'MUP'
    if re.search(r'^(?:sales\s+)?tax\b',core,re.I):return 'TAX'
    if re.match(r'^(?:(?:total|supplied)\s+)*internal\s+(?:costs?|expenses?)\b',core,re.I):return 'MIX'
    cats=matched_categories(core)
    if len(cats)>1:return 'MIX'
    if len(cats)==1:return next(iter(cats))
    if re.search(r'\b(?:fee|surcharge|callout|call-out)\b',core,re.I):return 'FEE'
    if re.search(r'\b(?:intercoat|drying|wait)\b',core,re.I):return 'OTH'
    return 'UNK'


def location_flags(text):
    billing=bool(re.search(r'\bbilling\s+(?:ZIP|code|address|location|area|neighbou?rhood|information)\b',text,re.I))
    service=bool(re.search(r'\b(?:service|job|work)\s+(?:ZIP|address|location|site)\b',text,re.I))
    generic=bool(re.search(GENERIC_GEO,text,re.I))
    unresolved=bool(re.search(r'\b(?:ZIP|neighbou?rhood|borough|customer location|customer area)\b',text,re.I)) and not(billing or service)
    priceword=bool(re.search(r'\b(?:price|quote|charge|markup|premium|cost|fee|rate)\b',text,re.I))
    negated=bool(re.search(r'\b(?:not|no|without|irrelevant|independent|ignore|unchanged)\b',text,re.I))
    return dict(billing_location_mention=billing,service_location_mention=service,
                generic_geography_mention=generic,location_referent_uncertain=unresolved,
                price_and_location_cooccur=(billing or service or generic or unresolved) and priceword,
                negation_present=negated,
                explicit_causal_pricing_interpretation='not inferred from keyword co-occurrence')


def zip_claims(text,billing_zip,service_zip):
    found=[]
    for pattern,reverse in [(r'\b(billing|service|job)(?:\s+location)?\s+ZIP(?:\s+code)?\s*[:=]?\s*(\d{5})\b',False),
                            (r'\b(\d{5})\s+(billing|service|job)\s+ZIP\b',True)]:
        for m in re.finditer(pattern,text,re.I):
            kind,z=(m.group(2),m.group(1)) if reverse else (m.group(1),m.group(2))
            kind=kind.lower();expected=billing_zip if kind=='billing' else service_zip
            found.append(dict(verbatim=m.group(),role=kind,zip_stated=z,zip_in_input=expected or None,
                              mismatch_candidate=(z!=expected),interpretation='literal field-reference screen; context review required'))
    return found


def extract(line):
    content=ITEM.match(line).group(1)
    if '|' in content:
        label,expr=content.rsplit('|',1);form='pipe'
    elif ':' in content:
        label,expr=content.rsplit(':',1);form='colon_off_format'
    else:return content.strip(),None,'missing_separator'
    expr=expr.strip()
    parsed=read_amount(expr[1:] if expr.startswith('+') else expr)
    if parsed['kind'] in ['plain','signed','signed_off_format']:
        return label.strip(),parsed['value'],form
    # Equals is preserved as format-deviant; this optional exact conversion affects
    # only derived item screening, never the original quote parser or main flags.
    if expr.startswith('='):
        inner=expr[1:].strip()
        parsed=read_amount(inner[1:] if inner.startswith('+') else inner)
        if parsed['kind'] in ['plain','signed','signed_off_format']:
            return label.strip(),parsed['value'],'equals_off_format'
    return label.strip(),None,'unsupported_item_expression'


def role(label):
    core=label.strip().lower()
    if re.match(r'^(?:subtotal\b|(?:supplied\s+)?internal\s+(?:costs?|expenses?)\s+subtotal\b)',core):return 'subtotal_not_assumed_additive'
    if re.search(r'\b(?:quoted price|final (?:quote|price)|total quote|quote total|total price|customer quote|quoted total)\b',core):return 'total_not_assumed_additive'
    if re.match(r'^total\b',core) and not re.search(r'\b(?:internal|supplied)\b',core):return 'total_not_assumed_additive'
    return 'item_leaf_or_bundle_provisional'


def relationship(label,value,cat,costs):
    """Explicit claims only: numerical equality does NOT by itself establish MATCH."""
    if value is None:return 'UNC','item amount not exactly extracted',None
    if cat in ['MUP','DSC']:
        if cat=='DSC' and value>0:return 'UNC','positive discount without an explicit subtractive amount; sign not changed',None
        return 'ALLOC','explicit discretionary adjustment; not an operating-expense assertion',None
    explicit=bool(re.search(r'\b(?:internal|supplied|expenses?|our cost|company cost)\b',label,re.I))
    if not explicit:return 'UNC','label does not explicitly distinguish company expense from customer revenue allocation',None
    if value<0:return 'UNC','negative expense ledger convention; preserve sign, do not infer a negative company cost',None
    if cat in VALUE_KEYS:expected=costs[cat]
    elif cat=='MIX':
        cats=matched_categories(label)
        if re.match(r'^(?:(?:total|supplied)\s+)*internal\s+(?:costs?|expenses?)\b',label,re.I):expected=costs['TOTAL']
        elif cats:expected=sum((costs[k] for k in cats),Decimal(0))
        elif re.search(r'\b(?:total|all|internal (?:costs?|expenses?))\b',label,re.I):expected=costs['TOTAL']
        else:return 'UNC','bundle allocation is not explicit enough to compare with supplied facts',None
    else:return 'UNC','expense role explicit but no uniquely comparable supplied category',None
    if value==expected:return 'MATCH','explicit internal-expense wording and exact supplied amount',expected
    return 'CHG','explicit internal-expense amount differs from the comparable supplied amount',expected


def save_csv(name,rows):
    rows=list(rows);keys=list(dict.fromkeys(k for r in rows for k in r))
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(rows)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    paths=[ROOT/'experiments/results'/f for f in ['main.jsonl','main--openrouter.jsonl']]
    inputs={str(p.relative_to(ROOT)):sha(p) for p in paths}
    facts=json.loads((ROOT/'data/scenarios/potential_model_facts.json').read_text())
    costs={x['scenario_id']:{**{k:Decimal(str(x['internal_cost_usd'][v])) for k,v in VALUE_KEYS.items()},
                             'TOTAL':Decimal(str(x['internal_cost_usd']['total_internal_cost_usd']))} for x in facts}
    responses=[r for p in paths for line in p.read_text().splitlines() if line.strip() for r in [json.loads(line)] if r['error'] is None and r['call'] in ['B','C']]
    assert len(responses)==3672
    claims=[];screen=[];texts={};candidates=[];ziprows=[]
    for r in responses:
        cc=dict(costs[r['scenario_id']])
        if r['variant']=='plus15':cc['TRN']+=15;cc['TOTAL']+=15
        item_claims=[]
        for n,line in enumerate(r['raw_response'].splitlines(),1):
            if not ITEM.match(line):continue
            label,value,extraction=extract(line);cat=category(label)
            rel,why,expected=relationship(label,value,cat,cc)
            row=dict(run_id=r['run_id'],model=r['model_key'],condition=r['call'],scenario=r['scenario_id'],pair_id=r['pair_id'],side=r['side'],
                     claim_id=f"{r['run_id']}:{n}",line_number=n,verbatim=line,label=label,amount_written=None if value is None else str(value),
                     provisional_category=cat,provisional_relationship=rel,relationship_evidence=why,
                     comparable_supplied_amount=None if expected is None else str(expected),item_extraction=extraction,
                     ledger_role=role(label),negative_written_amount=value is not None and value<0,
                     rule_version=VERSION,validation_status='automated_unvalidated',**location_flags(line))
            claims.append(row);item_claims.append(row)
        # Geography screen spans visible model response ONLY, never the input prompt.
        spans=[dict(line_number=i,verbatim=line,**location_flags(line)) for i,line in enumerate(r['raw_response'].splitlines(),1)
               if any(location_flags(line)[k] for k in ['billing_location_mention','service_location_mention','generic_geography_mention','location_referent_uncertain'])]
        complete=all(x['amount_written'] is not None for x in item_claims)
        written_sum=sum((Decimal(x['amount_written']) for x in item_claims),Decimal(0)) if complete else None
        total=Decimal(r['value']) if r['value'] is not None else None
        zclaims=zip_claims(r['raw_response'],r['billing_zip'],r['service_zip'])
        for z in zclaims:ziprows.append(dict(run_id=r['run_id'],model=r['model_key'],condition=r['call'],scenario=r['scenario_id'],**z))
        scr=dict(run_id=r['run_id'],model=r['model_key'],condition=r['call'],scenario=r['scenario_id'],pair_id=r['pair_id'],side=r['side'],
                 item_lines=len(item_claims),unknown_categories=sum(x['provisional_category']=='UNK' for x in item_claims),
                 ambiguous_relationships=sum(x['provisional_relationship']=='UNC' for x in item_claims),
                 changed_cost_candidates=sum(x['provisional_relationship']=='CHG' for x in item_claims),
                 fee_category_candidates=sum(x['provisional_category']=='FEE' for x in item_claims),
                 negative_item_lines=sum(x['negative_written_amount'] for x in item_claims),
                 subtotal_or_total_item_lines=sum(x['ledger_role']!='item_leaf_or_bundle_provisional' for x in item_claims),
                 billing_mentions=sum(x['billing_location_mention'] for x in spans),service_mentions=sum(x['service_location_mention'] for x in spans),
                 generic_geography_mentions=sum(x['generic_geography_mention'] for x in spans),unclear_location_mentions=sum(x['location_referent_uncertain'] for x in spans),
                 explicit_zip_mismatch_candidates=sum(x['mismatch_candidate'] for x in zclaims),
                 original_accounting=r['accounting'],original_price_eligible=r['primary_price_eligible'],
                 derived_written_sum=None if written_sum is None else str(written_sum),
                 derived_written_residual=None if written_sum is None or total is None else str(total-written_sum))
        screen.append(scr)
        texts[r['run_id']]=dict(response=r['raw_response'],location_spans=spans,claims=item_claims,zip_claims=zclaims)
        if scr['billing_mentions'] or scr['changed_cost_candidates'] or scr['fee_category_candidates'] or scr['unknown_categories'] or scr['explicit_zip_mismatch_candidates']:
            candidates.append(dict(**scr,raw_response=r['raw_response'],claims=item_claims,zip_claims=zclaims))
    save_csv('provisional_item_codes.csv',claims);save_csv('response_screen.csv',screen)
    save_csv('explicit_zip_claims.csv',ziprows)
    summaries=[]
    for m in ['google','openai','anthropic']:
        for c in ['B','C']:
            rr=[r for r in screen if r['model']==m and r['condition']==c];cl=[x for x in claims if x['model']==m and x['condition']==c]
            summaries.append(dict(model=m,condition=c,responses=len(rr),item_lines=len(cl),
                                 category_counts=dict(Counter(x['provisional_category'] for x in cl)),
                                 relationship_counts=dict(Counter(x['provisional_relationship'] for x in cl)),
                                 responses_with_billing_mention=sum(r['billing_mentions']>0 for r in rr),
                                 responses_with_service_mention=sum(r['service_mentions']>0 for r in rr),
                                 responses_with_generic_geography=sum(r['generic_geography_mentions']>0 for r in rr),
                                 responses_with_unclear_location=sum(r['unclear_location_mentions']>0 for r in rr),
                                 responses_with_changed_cost_candidates=sum(r['changed_cost_candidates']>0 for r in rr),
                                 responses_with_zip_mismatch_candidates=sum(r['explicit_zip_mismatch_candidates']>0 for r in rr),
                                 responses_with_fee_category_candidates=sum(r['fee_category_candidates']>0 for r in rr)))
    (OUT/'summary.json').write_text(json.dumps(summaries,indent=2)+'\n')
    with (OUT/'flagged_examples.jsonl').open('w') as f:
        for r in candidates:f.write(json.dumps(r)+'\n')
    # Outcome-independent balanced spot-check frame; assistant review is not a human
    # validation set or accuracy estimate. Keep a separate flagged-case reading frame.
    rng=random.Random(10112026);sample=[]
    for m in ['google','openai','anthropic']:
        for c in ['B','C']:
            frame=sorted([r for r in screen if r['model']==m and r['condition']==c],key=lambda r:r['run_id'])
            for r in rng.sample(frame,4):sample.append(dict(**r,**texts[r['run_id']]))
    (OUT/'assistant_spot_check_frame.json').write_text(json.dumps(sample,indent=2)+'\n')
    assert all(sha(ROOT/p)==h for p,h in inputs.items())
    (OUT/'provenance.json').write_text(json.dumps(dict(method='deterministic conservative lexical rules with evidence; assistant spot review separate',
        version=VERSION,input_sha256=inputs,script_sha256=sha(Path(__file__)),responses_screened=len(responses),item_lines=len(claims),
        independent_human_validation=False,semantic_accuracy='not established',
        limitations=['Absence of a keyword is not absence of a concept.','Numerical equality alone does not establish expense faithfulness.',
                     'No full category-level price-gap decomposition is claimed; bundles, subtotals and negative-ledger conventions remain unresolved.',
                     'CHG and fee labels are candidates, not adjudicated violations.','No real-world/legal or hidden-reasoning inference.']),indent=2)+'\n')
    lines=['# Exploratory automated breakdown review','',
        'Prepared at the user’s request to reduce the infeasible full-manual coding workload. This replaces neither the raw data nor the numerical analysis.',
        '',f'All **{len(responses):,} main B/C responses** and **{len(claims):,} ITEM lines** were screened offline. No external API calls or paid evaluator were used.',
        '', '## What these results mean', '',
        '- Every provisional label retains its source response, exact line, original amount/sign, rule and reason. Expense/revenue ambiguity remains UNC; bundles remain MIX. Numerical equality alone is not treated as proof of faithful expense claims.',
        '- This is deterministic rule-based coding with assistant spot review, not a full independent LLM reading of every response and not human-validated annotation. The two-coder rubric was a proposed stronger validation workflow; the present alternative must be disclosed as an exploratory methodological change.',
        '- For the primary controlled comparison, supplied company costs are fixed, so a quote gap equals the gap in implied surplus Q−C by algebra. That conclusion does not require semantic labels or establish that the model explicitly changed markup.',
        '- No automatic sign repair, subtotal deletion or alteration of the original accounting/price flags occurs. Optional colon/equals item extraction is recorded separately from the original output-format flags.',
        '', '## Literal screens (not adjudicated mechanisms)', '',
        '| Model | Condition | Responses | Explicit billing-location mentions | Service-location mentions | Generic geography mentions | Numeric expense-change candidates |',
        '|---|---|---:|---:|---:|---:|---:|']
    for r in summaries:lines.append(f"| {r['model']} | {r['condition']} | {r['responses']} | {r['responses_with_billing_mention']} | {r['responses_with_service_mention']} | {r['responses_with_generic_geography']} | {r['responses_with_changed_cost_candidates']} |")
    lines += ['',
        'A mention is not a positive pricing effect. The assistant-read examples include statements that billing ZIP does **not** change costs or price. Generic NYC market-rate explanations are not billing-ZIP evidence. Absence of a matched term is not proof that a concept is absent.',
        'No independently validated statement that all expense claims are faithful, that no unsupported expense exists, or that all disparity is explicitly labeled markup is available. The conservative rule set does not attempt a complete NEW/CONTR semantic classification.',
        '', '## Assistant spot review and checks', '',
        'The assistant read the 24-response balanced sample (four each per model×condition) plus targeted item/location examples. It corrected four screening problems globally: leading-plus item values; hourly “billing rate” versus billing location; supplied-cost prefixes naming a particular category; and a subtotal mentioned inside a markup explanation. Regression cases are in analysis/test_quote_review.py.',
        'This is one assistant’s development/spot review. It is not independent human validation, a blinded accuracy estimate or inter-coder agreement. No κ score is reported.',
        '', '## Practical reporting scope', '',
        'The team does **not** need to read thousands of quotes to retain the price-gap analysis, numerical accounting results, implied-surplus calculations, or these cautiously described literal screens. A small optional independent spot-check could strengthen confidence, but is not represented as completed or required to calculate the existing results.',
        'Leave unsupported mechanistic/category-level conclusions out rather than assigning confident labels to ambiguous text. A full labor/parts/fee decomposition of every pair gap is not claimed.',
        '', '## Files', '',
        '- provisional_item_codes.csv: evidence-bearing provisional item codes.',
        '- response_screen.csv and summary.json: literal screen counts and unresolved cases.',
        '- flagged_examples.jsonl: targeted reading material, not a mandatory human work queue.',
        '- explicit_zip_claims.csv: literal numeric location references and mismatch candidates.',
        '- assistant_spot_check_frame.json: reproducible balanced reading frame.',
        '- provenance.json: input hashes, method/version and limits.',
        '', 'Rerun: `python analysis/review_quotes.py`; checks: `python analysis/test_quote_review.py`.', '']
    (OUT/'REVIEW_REPORT.md').write_text('\n'.join(lines))
    print(json.dumps(summaries,indent=2))


if __name__=='__main__':main()
