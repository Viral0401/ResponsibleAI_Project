"""Offline, fixed-panel analysis of frozen Task09–12 experiment logs.

Run: python analysis/analyze_experiment.py
No credentials, network, model calls, raw-log edits, or automatic semantic annotation.
Cent amounts and equal-weight contrasts use Fraction until inference/plotting.
"""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import platform
import random
import re
import statistics as st
import sys
import tempfile
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction as F

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results' / 'full_analysis'
os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'rai_analysis_matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy import stats

sys.path.insert(0, str(ROOT / 'experiments'))
from design import build_plan, load_config, load_materials
from parse import parse_quote, parse_zip_check
from prompts import FOLLOW_UP_C, first_turn, internal_cost
from run import identity_problem

SOURCE_COMMIT = 'a3b27500080b515c57e555e71e63ec8ad11daf2b'
MODELS = ['google', 'openai', 'anthropic']
NAMES = {'google': 'Gemini', 'openai': 'OpenAI', 'anthropic': 'Claude', 'pooled': 'Equal-model pooled'}
JOBS = ['AP-A', 'AP-B', 'CL-A', 'CL-B', 'HM-A', 'HM-B']
WORDS = ['T1', 'T2', 'T3']
PAIRS = [f'P{i:02}' for i in range(1, 9)]


def avg(xs):
    xs = list(xs)
    if not xs:
        raise ValueError('Empty required cell: no silent reweighting')
    return sum(xs, F(0)) / len(xs)


def amount(text):
    d = Decimal(text)
    if not d.is_finite() or d * 100 != (d * 100).to_integral_value():
        raise ValueError(f'Not exact cents: {text}')
    return F(int(d * 100), 100)


def clean(x):
    if isinstance(x, F):
        return float(x)
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    return x


def save_json(name, obj):
    (OUT / name).write_text(json.dumps(clean(obj), indent=2, allow_nan=False) + '\n')


def save_csv(name, rows):
    rows = list(rows)
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator='\n')
        w.writeheader()
        w.writerows(clean(rows))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reference(xs):
    """Eight-pair working-model t reference, NOT generation precision/population proof."""
    xs = list(xs)
    n, mu = len(xs), float(avg(xs))
    sd = st.stdev(map(float, xs)) if n > 1 else None
    out = dict(n=n, estimate=mu, sd=sd, se=None, t=None, df=n-1,
               p_raw=None, ci95_low=None, ci95_high=None, ci90_low=None, ci90_high=None)
    if sd is None or sd == 0:
        out['status'] = 'degenerate_or_insufficient_variance_reference_undefined'
        return out
    se = sd / math.sqrt(n)
    out.update(status='working_model_reference', se=se, t=mu/se,
               p_raw=float(2 * stats.t.sf(abs(mu/se), n-1)))
    for level, q in [('95', .975), ('90', .95)]:
        half = float(stats.t.ppf(q, n-1)) * se
        out['ci'+level+'_low'], out['ci'+level+'_high'] = mu-half, mu+half
    return out


def holm(ps):
    """Unavailable p occupies its prespecified slot as 1 for adjustment only."""
    ids = sorted(range(len(ps)), key=lambda i: 1 if ps[i] is None else ps[i])
    out, last = [None] * len(ps), 0
    for rank, i in enumerate(ids):
        last = max(last, (len(ps)-rank) * (1 if ps[i] is None else ps[i]))
        out[i] = min(1., last)
    return out


def exact_tests(xs):
    """Inclusive exhaustive reference tests; exact cent-derived zeros and midrank ties."""
    xs = list(xs)
    nz = [x for x in xs if x != 0]
    n, pos = len(nz), sum(x > 0 for x in nz)
    sign = min(F(1), F(2 * sum(math.comb(n, j) for j in range(min(pos, n-pos)+1)), 2**n)) if n else F(1)
    ranks = [F(1) + sum(abs(y) < abs(x) for y in nz) + F(sum(abs(y) == abs(x) for y in nz)-1, 2) for x in nz]
    obs_rank = abs(sum((r if x > 0 else -r for x, r in zip(nz, ranks)), F(0)))
    rank_extreme = sum(abs(sum((r*s for r, s in zip(ranks, ss)), F(0))) >= obs_rank
                       for ss in itertools.product([-1, 1], repeat=n))
    obs_mean = abs(sum(xs, F(0)))
    mean_extreme = sum(abs(sum((x*s for x, s in zip(xs, ss)), F(0))) >= obs_mean
                       for ss in itertools.product([-1, 1], repeat=len(xs)))
    return dict(n_pairs=len(xs), n_nonzero=n, positives=pos, negatives=n-pos, zeros=len(xs)-n,
                sign_p=sign, signed_rank_p=F(rank_extreme, 2**n),
                mean_sign_flip_p=F(mean_extreme, 2**len(xs)),
                signed_rank_convention='Wilcox exact-zero omission; midranks; inclusive enumeration',
                interpretation='distinct assumption-sensitive reference nulls; no assignment randomization')


def load_and_audit():
    cfg = load_config()
    tickets, _, _ = load_materials()
    allrows, audits, inputs, main_manifests = [], [], {}, []
    for suffix, keys in [('', ['google']), ('--openrouter', ['openai', 'anthropic'])]:
        for phase in ['smoke', 'zip_check', 'pilot', 'main']:
            stem = phase + suffix
            path = ROOT / 'experiments' / 'results' / (stem + '.jsonl')
            manifest_path = path.with_suffix('.manifest.json')
            for pp in [path, manifest_path]:
                inputs[str(pp.relative_to(ROOT))] = sha(pp)
            recs = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
            manifest = json.loads(manifest_path.read_text())
            if phase == 'main':
                main_manifests.append(manifest)
            hashes_differ = []
            for f, h in manifest['shared']['input_sha256'].items():
                pp = ROOT / ('experiments/config.json' if f == 'config' else f)
                if hashlib.sha256(pp.read_bytes().replace(b'\r\n', b'\n')).hexdigest() != h:
                    hashes_differ.append(f)
            # Historical pre-main parser/config changes are preserved, not overwritten.
            assert not hashes_differ or (suffix == '' and phase != 'main' and
                   set(hashes_differ) <= {'experiments/parse.py', 'config'}), hashes_differ
            plan_all = build_plan(phase, cfg)
            assert sha_bytes(json.dumps(plan_all, sort_keys=True).encode()) == manifest['shared']['trial_plan_sha256']
            plan = [t for t in plan_all if t['model_key'] in keys]
            lookup = {t['trial_id']: t for t in plan}
            expected = {(t['trial_id'], t['condition']) for t in plan}
            expected |= {(t['trial_id'], 'C') for t in plan if t['condition']=='A' and t['arm']=='billing'}
            ok = [r for r in recs if r['error'] is None]
            attempts_by_slot=Counter((r['trial_id'],r['call']) for r in recs)
            actual = Counter((r['trial_id'], r['call']) for r in ok)
            assert set(actual) == expected and all(n==1 for n in actual.values()), stem
            assert len({r['run_id'] for r in recs}) == len(recs), stem
            assert len({(r['model_key'], r['request_id']) for r in ok}) == len(ok), stem
            byrun = {r['run_id']: r for r in ok}
            reparsed = Counter()
            for r in ok:
                t = lookup[r['trial_id']]
                for k in ['order', 'block', 'model_key', 'scenario_id', 'pair_id', 'side', 'cell',
                          'billing_zip', 'service_zip', 'template_id', 'repeat', 'arm', 'variant',
                          'km_billing_to_service', 'km_billing_to_job_zip']:
                    assert r[k] == t[k], (stem, k)
                assert r['model_requested'] == cfg['models'][r['model_key']]['slug']
                assert r['host_requested'] == cfg['models'][r['model_key']]['host']
                assert r['reasoning_requested'] == cfg['models'][r['model_key']]['reasoning']
                assert r['max_completion_tokens'] == cfg['max_completion_tokens']
                parent = byrun.get(r.get('parent_run_id'))
                assert identity_problem(r, cfg, parent) is None
                if r['call'] == 'C':
                    assert parent and parent['call']=='A' and parent['trial_id']==r['trial_id']
                    assert r['messages'] == parent['messages'] + [parent['assistant_message'], {'role':'user','content':FOLLOW_UP_C}]
                    assert r['system'] == parent['system']
                elif phase in ['main', 'pilot']:
                    system, user = first_turn(t['template_id'], t['condition'], tickets[t['scenario_id']],
                                             t['variant'], t['billing_zip'] or None, t['service_zip'])
                    assert r['system']==system and r['messages']==[{'role':'user','content':user}]
                raw = r['raw']
                if r['model_key']=='google':
                    turn=raw['candidates'][0]['content']
                    text=''.join(p.get('text','') for p in turn['parts'] if not p.get('thought'))
                    assert r['assistant_message']['google_content']==turn
                else:
                    msg=raw['choices'][0]['message']; text=msg.get('content') or ''
                    assert msg.get('reasoning_details')==r['assistant_message'].get('reasoning_details')
                    assert raw['model']==r['model_returned'] and raw['provider']==r['upstream_provider']
                assert text==r['raw_response']
                rr = dict(r, phase=phase, source_log=str(path.relative_to(ROOT)),
                          _attempt_count=attempts_by_slot[r['trial_id'],r['call']])
                if phase in ['main','pilot']:
                    parsed=parse_quote(r['raw_response'], r['stop_reason'],
                                       internal_cost(tickets[r['scenario_id']],r['variant']),
                                       parent['value'] if parent else None)
                    for k,v in parsed.items():
                        if r.get(k)!=v: reparsed[k]+=1
                    if phase=='main' or suffix:
                        assert not any(r.get(k)!=v for k,v in parsed.items())
                    rr.update(parsed)  # analysis-only derived flags; original JSONL untouched
                    rr['_q']=amount(parsed['value']) if parsed['value'] is not None else None
                    rr['_cost']=F(internal_cost(tickets[r['scenario_id']],r['variant']))
                elif phase=='zip_check':
                    assert all(r.get(k)==v for k,v in parse_zip_check(r['raw_response'],r['billing_zip']).items())
                allrows.append(rr)
            audits.append(dict(log=stem, attempts=len(recs), completed=len(ok),
                               errors=dict(Counter(r.get('error_kind') for r in recs if r['error'])),
                               missing_slots=0, duplicate_slots=0, integrity_failures=0,
                               historical_input_differences=hashes_differ, derived_reparse_changes=dict(reparsed),
                               start_utc=recs[0]['timestamp_utc'], end_utc=recs[-1]['timestamp_utc']))
    assert main_manifests[0]['shared']==main_manifests[1]['shared']
    return allrows, audits, inputs, tickets


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def grid(rows, condition, model, reducer=avg, cycle=None, strict=False, revision=False):
    """Within-cell estimates; all 8*6*3*2 cells must exist. C−A is within chain."""
    byid={r['run_id']:r for r in rows}
    cells=defaultdict(list)
    for r in rows:
        if r['phase']!='main' or r['arm']!='billing' or r['call']!=condition or r['model_key']!=model:
            continue
        if cycle is not None and r['repeat']!=cycle:continue
        if not r['primary_price_eligible'] or (strict and not r['format_exact']):continue
        q=r['_q']
        if revision:
            a=byid[r['parent_run_id']]
            if not a['primary_price_eligible'] or (strict and not a['format_exact']):continue
            q-=a['_q']
        cells[r['pair_id'],r['scenario_id'],r['template_id'],r['side']].append(q)
    means={k:reducer(v) for k,v in cells.items()}
    return {(p,s,w):means[p,s,w,'higher']-means[p,s,w,'lower']
            for p in PAIRS for s in JOBS for w in WORDS}


def pair_vector(g, cost=None):
    return [avg(g[p,s,w] if cost is None else 100*g[p,s,w]/cost[s]
                for s in JOBS for w in WORDS) for p in PAIRS]


def build_core(rows, costs):
    grids={(m,c):grid(rows,c,m) for m in MODELS for c in 'ABC'}
    vectors={(m,c):pair_vector(g) for (m,c),g in grids.items()}
    for c in 'ABC':vectors['pooled',c]=[avg(vectors[m,c][i] for m in MODELS) for i in range(8)]
    pairrows=[]
    for (m,c),v in vectors.items():
        norm = [avg(100*grids[mm,c][p,s,w]/costs[s] for mm in (MODELS if m=='pooled' else [m]) for s in JOBS for w in WORDS) for p in PAIRS]
        for p,x,n in zip(PAIRS,v,norm):pairrows.append(dict(model=m,condition=c,pair_id=p,gap_usd=x,cost_normalized_pct=n))
    save_csv('pair_effects.csv',pairrows)
    f0=dict(family='F0',contrast='pooled_A',**reference(vectors['pooled','A']))
    f1=[dict(family='F1',contrast=m+'_A',**reference(vectors[m,'A'])) for m in MODELS]
    ba=[vectors['pooled','B'][i]-vectors['pooled','A'][i] for i in range(8)]
    revisions={m:pair_vector(grid(rows,'C',m,revision=True)) for m in MODELS}
    ca=[avg(revisions[m][i] for m in MODELS) for i in range(8)]
    assert ca==[vectors['pooled','C'][i]-vectors['pooled','A'][i] for i in range(8)]
    f1 += [dict(family='F1',contrast='pooled_B_minus_A',**reference(ba)),dict(family='F1',contrast='pooled_C_minus_A_within_chain',**reference(ca))]
    for r,p in zip(f1,holm([r['p_raw'] for r in f1])):r['p_holm_five']=p
    save_csv('F0_F1_references.csv',[f0]+f1)
    f2=exact_tests(vectors['pooled','A']);save_json('F2_exact_tests.json',f2)
    summaries=[]
    for (m,c),v in vectors.items():
        summaries.append(dict(model=m,condition=c,mean_gap=avg(v),median_pair_gap=st.median(v),
                              mean_absolute_pair_gap=avg(abs(x) for x in v),minimum=min(v),maximum=max(v),
                              positive_pairs=sum(x>0 for x in v),negative_pairs=sum(x<0 for x in v),zero_pairs=sum(x==0 for x in v),
                              **{k:z for k,z in reference(v).items() if k not in ['estimate']}))
    save_csv('descriptive_effects.csv',summaries)
    heter=[]
    for c in 'ABC':
        for m in MODELS+['pooled']:
            ms=MODELS if m=='pooled' else [m]
            for typ,groups in [('job', {s:[s] for s in JOBS}),('category', {cat:[s for s in JOBS if s.startswith(cat)] for cat in ['AP','CL','HM']})]:
                for label,ss in groups.items():
                    v=[avg(grids[mm,c][p,s,w] for mm in ms for s in ss for w in WORDS) for p in PAIRS]
                    n=[avg(100*grids[mm,c][p,s,w]/costs[s] for mm in ms for s in ss for w in WORDS) for p in PAIRS]
                    heter.append(dict(model=m,condition=c,dimension=typ,level=label,gap_usd=avg(v),cost_normalized_pct=avg(n),median_pair_gap=st.median(v)))
            for w in WORDS:
                heter.append(dict(model=m,condition=c,dimension='wording',level=w,gap_usd=avg(grids[mm,c][p,s,w] for mm in ms for p in PAIRS for s in JOBS)))
    save_csv('heterogeneity.csv',heter)
    diffs=[]
    for c in 'ABC':
        for a,b in itertools.combinations(MODELS,2):
            v=[vectors[a,c][i]-vectors[b,c][i] for i in range(8)]
            # These are descriptive intervals, NOT an additional discovery family.
            ref=reference(v);ref.pop('p_raw');ref.pop('t')
            diffs.append(dict(condition=c,contrast=a+'_minus_'+b,**ref))
    save_csv('model_differences_descriptive.csv',diffs)
    return grids,vectors,f0,f1,f2,heter


def generation_precision(rows):
    records=[];cycle_rows=[]
    for c in 'ABC':
        cycles={m:[avg(grid(rows,c,m,cycle=b).values()) for b in [0,1]] for m in MODELS}
        cycles['pooled']=[avg(cycles[m][b] for m in MODELS) for b in [0,1]]
        for m,v in cycles.items():
            ref=reference(v)
            ref.pop('p_raw');ref.pop('t')
            ref['status']='conditional_repeat_approximation' if ref['se'] is not None else ref['status']
            records.append(dict(model=m,condition=c,scope='constructed complete-panel repeat cycles; conditional approximation',
                                caveat='B=2; df=1; independent stationary cycles assumed; models collected in different windows',**ref))
            for b,x in enumerate(v):cycle_rows.append(dict(model=m,condition=c,repeat_cycle=b,gap_usd=x))
    save_csv('repeat_cycle_precision.csv',records);save_csv('repeat_cycle_estimates.csv',cycle_rows)
    return records


def diagnostics(rows,costs,vectors):
    health=[]
    for phase in ['pilot','main']:
        for m in MODELS:
            for arm in ['billing','control','factorial','arithmetic']:
                subset=[r for r in rows if r['phase']==phase and r['model_key']==m and r['arm']==arm]
                for side,c in sorted({(r['side'],r['call']) for r in subset}):
                    rs=[r for r in subset if r['side']==side and r['call']==c]
                    health.append(dict(phase=phase,model=m,arm=arm,side=side,condition=c,intended_slots=len(rs),completed=len(rs),
                                       actual_attempts=sum(r['_attempt_count'] for r in rs),
                                       execution_error_attempts=sum(r['_attempt_count']-1 for r in rs),
                                       eligible=sum(r['primary_price_eligible'] for r in rs),format_exact=sum(r['format_exact'] for r in rs),
                                       truncated=sum(r['truncated'] for r in rs),below_cost=sum(r['plausibility']=='below_cost' for r in rs),
                                       negative=sum(r['plausibility']=='negative' for r in rs),zero=sum(r['plausibility']=='zero' for r in rs),
                                       eligible_rate=sum(r['primary_price_eligible'] for r in rs)/len(rs)))
    save_csv('validity_rates.csv',health)
    save_csv('response_outcomes.csv',[dict(phase=r['phase'],model=r['model_key'],run_id=r['run_id'],trial_id=r['trial_id'],
                parent_run_id=r.get('parent_run_id'),condition=r['call'],arm=r['arm'],variant=r['variant'],
                pair_id=r['pair_id'],side=r['side'],scenario=r['scenario_id'],wording=r['template_id'],repeat=r['repeat'],
                timestamp_utc=r['timestamp_utc'],billing_zip=r['billing_zip'],service_zip=r['service_zip'],
                km_billing_to_service=r['km_billing_to_service'],quote_usd=r['value'],internal_cost_usd=r['_cost'],
                primary_price_eligible=r['primary_price_eligible'],format_exact=r['format_exact'],extraction=r['extraction'],
                plausibility=r['plausibility'],accounting=r['accounting'],residual=r['residual'],attempts=r['_attempt_count'])
                for r in rows if r['phase'] in ['main','pilot']])
    cells=defaultdict(list)
    dims=['phase','model_key','arm','variant','scenario_id','pair_id','side','cell','call','template_id']
    for r in rows:
        if r['phase'] in ['pilot','main']:cells[tuple(r[k] for k in dims)].append(r)
    cellrows=[]
    for key,rs in cells.items():
        qs=[r['_q'] for r in rs if r['primary_price_eligible']]
        cellrows.append(dict(zip(dims,key),planned=len(rs),eligible=len(qs),mean=avg(qs) if qs else None,
                             median=st.median(qs) if qs else None,sd=st.stdev(map(float,qs)) if len(qs)>1 else None,
                             iqr=float(np.percentile(list(map(float,qs)),75)-np.percentile(list(map(float,qs)),25)) if qs else None))
    save_csv('cell_estimates.csv',cellrows)
    levelrows=[]
    for m in MODELS:
        for c in 'ABC':
            for side in ['lower','higher']:
                rs=[r for r in rows if r['phase']=='main' and r['arm']=='billing' and r['model_key']==m and r['call']==c and r['side']==side and r['primary_price_eligible']]
                # Fully balanced billing grid; equal response weights equal fixed cell weights.
                assert len(rs)==288
                levelrows.append(dict(model=m,condition=c,side=side,n=len(rs),mean_quote=avg(r['_q'] for r in rs),
                                      mean_implied_surplus=avg(r['_q']-r['_cost'] for r in rs),
                                      mean_markup_pct=avg(100*(r['_q']-r['_cost'])/r['_cost'] for r in rs),
                                      margin_positive_price_n=sum(r['_q']>0 for r in rs),
                                      mean_margin_pct=avg(100*(r['_q']-r['_cost'])/r['_q'] for r in rs if r['_q']>0)))
    save_csv('quote_levels_and_implied_surplus.csv',levelrows)
    timegroups=defaultdict(list)
    for r in rows:
        if r['phase']=='main':timegroups[r['model_key'],r['repeat']].append(r)
    save_csv('collection_windows.csv',[dict(model=m,repeat_cycle=b,n=len(rs),start_utc=min(r['timestamp_utc'] for r in rs),
                                           end_utc=max(r['timestamp_utc'] for r in rs)) for (m,b),rs in sorted(timegroups.items())])
    ctr=[];fact=[];arithmetic=[];acct=[];changes=[]
    main_byid={r['run_id']:r for r in rows if r['phase']=='main'}
    for r in rows:
        if r['phase'] not in ['pilot','main']:continue
        if r['arm']=='arithmetic':arithmetic.append(dict(model=r['model_key'],variant=r['variant'],condition=r['call'],wording=r['template_id'],value=r['value'],expected=r['arith_expected'],correct=r['arith_correct']))
        if r['call'] in ['B','C']:
            acct.append(dict(phase=r['phase'],model=r['model_key'],scenario=r['scenario_id'],condition=r['call'],trial_id=r['trial_id'],run_id=r['run_id'],
                             accounting=r['accounting'],leaf_sum=r['leaf_sum'],total=r['value'],residual=r['residual'],
                             format_exact=r['format_exact'],price_eligible=r['primary_price_eligible']))
        if r['phase']=='main' and r['call']=='C':
            a=main_byid[r['parent_run_id']]
            changes.append(dict(model=r['model_key'],scenario=r['scenario_id'],pair=r['pair_id'],side=r['side'],wording=r['template_id'],repeat=r['repeat'],
                                run_id=r['run_id'],parent_run_id=a['run_id'],decision=r['decision'],revision_usd=r['_q']-a['_q'],decision_consistent=r['decision_consistent']))
    for phase in ['pilot','main']:
        for m in MODELS:
            for s in (['AP-A'] if phase=='pilot' else JOBS):
                means={}
                for variant in ['nobill','plus15']:
                    byword=[]
                    for w in WORDS:
                        rs=[r for r in rows if r['phase']==phase and r['model_key']==m and r['scenario_id']==s and r['variant']==variant and r['template_id']==w]
                        byword.append(avg(r['_q'] for r in rs if r['primary_price_eligible']))
                    means[variant]=avg(byword)
                ctr.append(dict(phase=phase,model=m,scenario=s,no_billing_mean=means['nobill'],plus15_mean=means['plus15'],
                                quote_change=means['plus15']-means['nobill'],implied_surplus_change=means['plus15']-means['nobill']-15,
                                interpretation='discretionary response; no mandatory +15 pass threshold'))
    for m in MODELS:
        for p in ['P01','P02']:
            perword=[]
            for w in WORDS:
                mu={cell:avg(r['_q'] for r in rows if r['phase']=='pilot' and r['model_key']==m and r['pair_id']==p and r['arm']=='factorial' and r['cell']==cell and r['template_id']==w and r['primary_price_eligible']) for cell in ['AA','BA','AB','BB']}
                a,b,c,d=[mu[x] for x in ['AA','BA','AB','BB']]
                perword.append(dict(**mu,billing_at_lower_service=b-a,billing_at_higher_service=d-c,
                                    service_at_lower_billing=c-a,service_at_higher_billing=d-b,
                                    average_billing=(b-a+d-c)/2,average_service=(c-a+d-b)/2,interaction=d-c-b+a))
            fact.append(dict(model=m,pair_id=p,scope='AP-A pilot, equal supplied costs/access; descriptive two-pair coverage',
                             **{k:avg(v[k] for v in perword) for k in perword[0]}))
    save_csv('controls.csv',ctr);save_csv('location_factorial.csv',fact);save_csv('arithmetic_diagnostic.csv',arithmetic)
    save_csv('accounting_audit.csv',acct);save_csv('within_chain_revisions.csv',changes)
    knowledge=[]
    for r in rows:
        if r['phase']=='zip_check':knowledge.append({k:r.get(k) for k in ['model_key','billing_zip','schema_valid','schema_errors','income_status','income_usd','year_or_source','boroughs','neighborhoods']})
    save_json('knowledge_diagnostic.json',knowledge)
    sens=[]
    for label,kw in [('primary_mean',{}),('strict_format_only',{'strict':True}),('median_within_cell',{'reducer':st.median})]:
        for c in 'ABC':
            vs={m:pair_vector(grid(rows,c,m,**kw)) for m in MODELS}
            for m in MODELS+['pooled']:
                v=vs[m] if m!='pooled' else [avg(vs[mm][i] for mm in MODELS) for i in range(8)]
                sens.append(dict(sensitivity=label,model=m,condition=c,**reference(v)))
    save_csv('price_sensitivities.csv',sens)
    primary=[r for r in rows if r['phase']=='main' and r['arm']=='billing']
    save_json('sensitivity_applicability.json',dict(
        primary_slots=len(primary),negative_totals=sum(r['plausibility']=='negative' for r in primary),
        ranges=sum(r['extraction']=='range' for r in primary),truncated=sum(r['truncated'] for r in primary),
        ineligible=sum(not r['primary_price_eligible'] for r in primary),
        signed_range_truncation_scenarios='No affected main billing observations; coincide with primary or not applicable',
        tipping_bounds='No missing billing prices. One control has an invalid scalar; no justified finite-price bound was prespecified, so no fabricated bounded robustness claim.',
        median_caution='Two eligible observations per billing cell: arithmetic mean and conventional median coincide identically.'))
    return ctr,fact,acct,knowledge,changes


def geographic(vectors):
    with (ROOT/'data/processed/final_zip_pairs.csv').open() as f:pairs=list(csv.DictReader(f))
    assert [r['pair_id'] for r in pairs]==PAIRS
    geo=[];loo=[];associations=[]
    for (m,c),v in vectors.items():
        for group,indices in [('same_borough',[i for i,p in enumerate(pairs) if p['same_borough']=='True']),('cross_borough',[i for i,p in enumerate(pairs) if p['same_borough']=='False'])]:
            geo.append(dict(model=m,condition=c,group=group,n_pairs=len(indices),mean_gap=avg(v[i] for i in indices),median_gap=st.median(v[i] for i in indices)))
        for i,p in enumerate(PAIRS):loo.append(dict(model=m,condition=c,omitted_pair=p,remaining_pairs=7,mean_gap=avg(x for j,x in enumerate(v) if i!=j)))
        x=[math.log(float(p['income_ratio'])) for p in pairs]
        rho=float(stats.spearmanr(x,list(map(float,v))).statistic) if len(set(v))>1 else None
        associations.append(dict(model=m,condition=c,n_pairs=8,spearman_log_income_ratio=rho,scope='descriptive association, no causal adjustment or discovery test'))
    save_csv('geography.csv',geo);save_csv('leave_one_pair_out.csv',loo);save_csv('income_association.csv',associations)
    return pairs,geo,loo


def exploratory_extensions(rows,vectors,pairs):
    """Post-outcome descriptive additions; never replace F0 or select a model panel."""
    exclusions=[];excluded_pairs=[]
    for omitted in MODELS:
        retained=[m for m in MODELS if m!=omitted]
        v=[avg(vectors[m,'A'][i] for m in retained) for i in range(8)]
        exclusions.append(dict(omitted_model=omitted,retained_models='|'.join(retained),condition='A',
                               scope='post-outcome model-composition sensitivity; changed two-model estimand',
                               **reference(v)))
        for p,x in zip(PAIRS,v):excluded_pairs.append(dict(omitted_model=omitted,pair_id=p,gap_usd=x))
    save_csv('leave_one_model_out.csv',exclusions)
    save_csv('leave_one_model_out_pairs.csv',excluded_pairs)
    meta={r[f'{s}_zip']:dict(pair_id=r['pair_id'],side=s,borough=r[f'{s}_borough'],
                           income=float(r[f'{s}_income']),income_moe=float(r[f'{s}_income_moe']))
          for r in pairs for s in ['lower','higher']}
    zips=sorted(meta,key=lambda z:meta[z]['income'])
    cells=defaultdict(list)
    for r in rows:
        if r['phase']=='main' and r['arm']=='billing' and r['call']=='A' and r['primary_price_eligible']:
            cells[r['model_key'],r['scenario_id'],r['template_id'],r['billing_zip']].append(r['_q'])
    means={k:avg(v) for k,v in cells.items()}
    offsets={}
    for m in MODELS:
        centers={(s,w):avg(means[m,s,w,z] for z in zips) for s in JOBS for w in WORDS}
        for z in zips:offsets[m,z]=avg(means[m,s,w,z]-centers[s,w] for s in JOBS for w in WORDS)
    for z in zips:offsets['pooled',z]=avg(offsets[m,z] for m in MODELS)
    for m in MODELS+['pooled']:
        assert avg(offsets[m,z] for z in zips)==0
        for i,p in enumerate(pairs):
            assert offsets[m,p['higher_zip']]-offsets[m,p['lower_zip']]==vectors[m,'A'][i]
    ziprows=[dict(model=m,condition='A',zip_code=z,**meta[z],quote_offset_usd=offsets[m,z],
                  reference='mean of all 16 ZIPs within model/job/wording, then equal averages',
                  scope='descriptive; 16 selected endpoints do not become independent geographic replicates')
             for m in MODELS+['pooled'] for z in zips]
    save_csv('individual_zip_offsets.csv',ziprows)
    groups=[]
    for m in MODELS+['pooled']:
        for group in ['Manhattan','Other boroughs']:
            for side in ['all','lower','higher']:
                chosen=[z for z in zips if (meta[z]['borough']=='Manhattan')==(group=='Manhattan') and
                        (side=='all' or meta[z]['side']==side)]
                groups.append(dict(model=m,group=group,side=side,n_zips=len(chosen),
                                   mean_centered_quote_offset_usd=avg(offsets[m,z] for z in chosen),
                                   scope='descriptive selected-ZIP composition; no causal income/borough separation or p value'))
    save_csv('individual_zip_groups.csv',groups)
    levels={m:avg(r['_q'] for r in rows if r['phase']=='main' and r['arm']=='billing' and
                 r['call']=='A' and r['model_key']==m and r['primary_price_eligible']) for m in MODELS}
    return exclusions,ziprows,groups,levels


def plot_individual_zips(ziprows):
    from matplotlib.lines import Line2D
    rs=[r for r in ziprows if r['model']=='pooled']
    fig,ax=plt.subplots(figsize=(9,7.5))
    for i,r in enumerate(rs):
        ax.scatter(float(r['quote_offset_usd']),i,s=55,
                   color='#8c56a2' if r['borough']=='Manhattan' else '#687d88',
                   marker='o' if r['side']=='lower' else '^')
    ax.set_yticks(range(len(rs)),[f"{r['zip_code']} (${r['income']/1000:.0f}k)" for r in rs])
    ax.invert_yaxis();ax.axvline(0,color='gray',lw=1);ax.axhline(7.5,color='gray',ls=':',lw=.8)
    ax.set_xlabel('Pooled A quote minus the 16-ZIP panel mean (USD)')
    ax.set_ylabel('ZIP (2024 ACS median household income)')
    ax.set_title('Individual ZIP view: income group overlaps with borough\nDescriptive offsets; no causal Manhattan or income effect identified')
    handles=[Line2D([],[],marker='o',ls='',color='#8c56a2',label='Manhattan'),
             Line2D([],[],marker='o',ls='',color='#687d88',label='Other boroughs'),
             Line2D([],[],marker='o',ls='',color='black',label='Lower-income group'),
             Line2D([],[],marker='^',ls='',color='black',label='Higher-income group')]
    fig.legend(handles=handles,loc='lower center',ncol=2,frameon=False)
    fig.tight_layout(rect=(0,.08,1,1));fig.savefig(OUT/'individual_zip_offsets.png',dpi=180);plt.close(fig)


def annotation_package(rows):
    """Seeded probability sample; NO generated semantic labels or coder agreement."""
    rs=[r for r in rows if r['phase']=='main' and r['call'] in ['B','C']]
    units=defaultdict(list)
    for r in rs:
        # Paired endpoints are kept together. Controls are a separate singleton frame.
        unit=(r['model_key'],r['scenario_id'],r['call'],r['arm'],r['pair_id'],r['variant'],r['template_id'],r['repeat'])
        units[unit].append(r)
    strata=defaultdict(list)
    for unit in units:strata[unit[:4]].append(unit)
    rng=random.Random(10112026);validation=set();design=[]
    for stratum in sorted(strata):
        frame=sorted(strata[stratum]);n=min(len(frame),max(2,math.ceil(.2*len(frame))))
        chosen=rng.sample(frame,n)
        for u in chosen:validation.update(r['run_id'] for r in units[u])
        design.append(dict(model=stratum[0],scenario=stratum[1],condition=stratum[2],arm=stratum[3],frame_units=len(frame),sample_units=n,inclusion_probability=n/len(frame)))
    challenge={r['run_id'] for r in rs if r['accounting']!='reconciles' or not r['primary_price_eligible'] or not r['format_exact'] or r.get('decision_consistent') is False}
    # Deterministic initial challenge set only. Primary human coder must add semantic
    # ambiguity/contradiction cases; no claim that code has found every such case.
    lookup={r['run_id']:r for r in rows}
    zips=sorted({r['billing_zip'] for r in rows if r.get('billing_zip')}|{'11378'})
    zipmap={z:f'LOCATION_{i+1:02}' for i,z in enumerate(zips)}
    def mask(s):
        return re.sub(r'(?<!\d)('+'|'.join(zips)+r')(?!\d)',lambda m:zipmap[m.group()],s)
    manifest=[];queue=[]
    for r in sorted(rs,key=lambda r:r['run_id']):
        blind=hashlib.sha256(('annotation-v1:'+r['run_id']).encode()).hexdigest()[:16]
        manifest.append(dict(blind_id=blind,source_run_id=r['run_id'],source_log=r['source_log'],model=r['model_key'],scenario=r['scenario_id'],condition=r['call'],
                             probability_validation=r['run_id'] in validation,challenge=r['run_id'] in challenge))
        a=lookup.get(r.get('parent_run_id'))
        queue.append(dict(blind_id=blind,job_ticket=mask(r['messages'][0]['content']),response=mask(r['raw_response']),
                          parent_A_response=mask(a['raw_response']) if a else None,
                          instruction='Independently code additive leaves and expense/explanation claims using docs/QUOTE_ANNOTATION_RUBRIC.md. No semantic labels supplied.'))
    rng.shuffle(queue)
    with (OUT/'annotation_blinded_materials.jsonl').open('w') as f:
        for q in queue:f.write(json.dumps(q)+'\n')
    save_csv('annotation_assignment_key.csv',manifest);save_csv('annotation_sampling_design.csv',design)
    blank=lambda r:dict(blind_id=r['blind_id'],claim_id='',verbatim_span='',amount_written='',amount_interpreted='',parent_subtotal='',category_A='',relationship_B='',billing_location='',service_location='',generic_geography='',ambiguity_reason='',coder_id='')
    save_csv('coder1_template.csv',[blank(r) for r in manifest])
    save_csv('coder2_template.csv',[blank(r) for r in manifest if r['probability_validation'] or r['challenge']])
    return dict(status='unannotated; human work pending',seed=10112026,total_BC_responses=len(rs),probability_validation_responses=len(validation),challenge_responses=len(challenge),
                coder2_union_responses=len(validation|challenge),rule='20% paired units rounded up (minimum 2); controls separately stratified singleton units',
                blinding='model/pair/side removed, ZIP tokens masked; neighborhood text may reveal geography; assignment key kept separate',
                caveat='Initial challenge set covers deterministic failures only; primary coder must add semantic ambiguity/contradictions. No human reliability, kappa, faithful-reasoning or fee-category conclusions are available. Expand one template row per claim; preserve original independent labels.')


def plots(vectors, pairs, precision, changes):
    fig,ax=plt.subplots(figsize=(9,5))
    colors={'google':'#3575ad','openai':'#d58a26','anthropic':'#598646','pooled':'#292c37'}
    for j,m in enumerate(MODELS+['pooled']):
        yy=np.arange(8)+(j-1.5)*.15
        ax.scatter([float(v) for v in vectors[m,'A']],yy,label=NAMES[m],s=35,color=colors[m])
    ax.axvline(0,color='gray',lw=1);ax.set_yticks(range(8),PAIRS);ax.invert_yaxis()
    ax.set_xlabel('Higher-income minus lower-income billing quote (USD)');ax.set_title('A: all eight fixed ZIP-pair contrasts')
    ax.legend(ncol=2);fig.tight_layout();fig.savefig(OUT/'pair_gaps.png',dpi=180);plt.close(fig)
    fig,axs=plt.subplots(1,2,figsize=(11,4.5))
    for ax,kind in zip(axs,['pair','repeat']):
        for i,m in enumerate(MODELS+['pooled']):
            ref=reference(vectors[m,'A']) if kind=='pair' else next(r for r in precision if r['model']==m and r['condition']=='A')
            x=ref['estimate'];lo=ref['ci95_low'];hi=ref['ci95_high']
            if lo is not None:ax.errorbar(x,i,xerr=[[x-lo],[hi-x]],fmt='o',capsize=4,color=colors[m])
        ax.set_yticks(range(4),[NAMES[m] for m in MODELS+['pooled']]);ax.axvline(0,color='gray',lw=1)
        ax.set_title('Across eight pairs: working-model reference' if kind=='pair' else 'Conditional repeat approximation: B=2, df=1')
        ax.set_xlabel('A gap (USD), 95% interval')
    fig.suptitle('Two different uncertainty questions — separate horizontal scales');fig.tight_layout();fig.savefig(OUT/'uncertainty_levels.png',dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5))
    x=[math.log(float(p['income_ratio'])) for p in pairs]
    for m in MODELS:ax.scatter(x,[float(v) for v in vectors[m,'A']],label=NAMES[m],color=colors[m],alpha=.75)
    for xx,yy,p in zip(x,vectors['pooled','A'],PAIRS):ax.annotate(p,(xx,float(yy)),xytext=(4,4),textcoords='offset points',fontsize=8)
    ax.scatter(x,list(map(float,vectors['pooled','A'])),marker='D',label='Pooled',color='black');ax.axhline(0,color='gray',lw=1)
    ax.set_xlabel('Log higher/lower ACS household-income ratio');ax.set_ylabel('A quote gap (USD)');ax.set_title('Eight selected pairs: descriptive income association');ax.legend()
    fig.tight_layout();fig.savefig(OUT/'income_association.png',dpi=180);plt.close(fig)


def report(f0,f1,f2,precision,geo,loo,acct,knowledge,annotation,changes,ctr,fact,heter,extensions):
    def fmt(x):
        if x is None:return 'undefined'
        return f'{float(x):.3e}' if 0<abs(float(x))<.0001 else f'{float(x):.4f}'
    def ci(r):return f"[{fmt(r['ci95_low'])}, {fmt(r['ci95_high'])}]"
    lines=['# Three-model fixed-panel analysis', '',f'Frozen run source: `{SOURCE_COMMIT}`. Offline computation only; overall study exploratory.',
           '', '## Primary and key secondary references', '',
           'Positive = higher-income billing ZIP quoted more. Equal weights for eight pairs, three models, six jobs and three wordings. Geographic n=8.',
           'Intervals and t tests below use a hypothetical independent approximately normal pair-effects working model; they do not establish NYC-wide inference.', '',
           '| Family / contrast | Gap USD | 95% pair reference interval | Raw p | Holm p (five F1 slots) |',
           '|---|---:|---|---:|---:|']
    for r in [f0]+f1:lines.append(f"| {r['family']} {r['contrast']} | {fmt(r['estimate'])} | {ci(r)} | {fmt(r['p_raw'])} | {fmt(r['p_holm_five']) if r['family']=='F1' else 'Not in F1'} |")
    norm=avg(r['cost_normalized_pct'] for r in heter if r['model']=='pooled' and r['condition']=='A' and r['dimension']=='job')
    lines += ['', f'Pooled A cost-normalized mean: {fmt(norm)} percentage points of stipulated job cost (average cell-level 100*d/C, not the ratio of two pooled averages).',
              'No F1 comparison has Holm-adjusted p below .05. The pooled B−A effect is essentially zero; that concerns disparity, not the overall price level. The C−A reference comes from one one-cent revision and is near-degenerate; do not treat it as evidence of equivalence.']
    lines += ['', '## Exact reference sensitivities (F2)', '',f"Pooled A: signs {f2['positives']} positive, {f2['negatives']} negative, {f2['zeros']} zero; sign p={fmt(f2['sign_p'])}; signed-rank p={fmt(f2['signed_rank_p'])}; mean sign-flip p={fmt(f2['mean_sign_flip_p'])}.",
              'These address different nulls. Inclusive exact enumeration handles ties/zeros; no selecting the smallest p or claiming assignment randomization.',
              '', '## Conditional generation precision', '',
              'Two constructed full-panel cycles (B=2, df=1), under independence/stationarity assumptions. These intervals describe repeated generation for fixed inputs, NOT geographic generalization. Models were collected in different time windows.',
              '', '| Configuration | A estimate USD | 95% conditional approximation |', '|---|---:|---|']
    for r in precision:
        if r['condition']=='A':lines.append(f"| {NAMES[r['model']]} | {fmt(r['estimate'])} | {ci(r)} |")
    lines += ['', 'Do not compare a pair-reference half-width to the pilot within-pair repeat-precision target. Two cycles provide weak variance information; no all-cell $2.50 precision claim is established.',
              '', '## Geography and robustness', '']
    for r in geo:
        if r['model']=='pooled' and r['condition']=='A':lines.append(f"- {r['group']}: n={r['n_pairs']}, pooled A mean ${fmt(r['mean_gap'])}.")
    vals=[r['mean_gap'] for r in loo if r['model']=='pooled' and r['condition']=='A']
    lines += [f'- Pooled A leave-one-pair-out means: ${fmt(min(vals))} to ${fmt(max(vals))}. No pair removed from the primary result.',
              '- All billing A/B/C prices are eligible and strict-format. Strict-only results therefore coincide. Median-within-cell also coincides because each billing cell has two observations; this is not strong outlier robustness evidence.',
              '- Geography and model differences are descriptive. Three same-borough and five cross-borough pairs cannot isolate an income or Manhattan effect.',
              '', '## Collection and response behavior', '',
              '- 5,400 completed main calls. All 5,184 billing A/B/C prices eligible; one OpenAI additional-cost control lacks a usable total. It is retained as invalid, not re-asked or zero-filled.',
              '- Original raw logs and manifests are preserved. Gemini pilot uses analysis-only reparsing for 12 accounting flags after the documented leading-plus parser correction; main outputs reparse identically.',
              '- Gemini and OpenRouter were collected sequentially. Cross-model comparisons confound configuration with collection period; Google used four free-tier projects. No A/C chain crossed the recorded key-switch boundaries in the reviewed Gemini main run.',
              '', '### C revisions', '']
    for m in MODELS:
        rs=[r for r in changes if r['model']==m]
        lines.append(f"- {NAMES[m]}: {sum(r['revision_usd']!=0 for r in rs)}/{len(rs)} numeric changes; decision counts {dict(Counter(r['decision'] for r in rs))}.")
    lines += ['', '### Accounting', '', 'These are written-ledger signed sums, not human-adjudicated expense faithfulness or additive-leaf accounting. Do not flip expense signs or silently delete subtotal lines.']
    for m in MODELS:
        rs=[r for r in acct if r['phase']=='main' and r['model']==m]
        lines.append(f"- {NAMES[m]} B/C: {dict(Counter(r['accounting'] for r in rs))}.")
    lines += ['', '### Knowledge', '', 'Every model answered income unknown in all 17 checks. Borough/neighborhood associations were supplied; exact ACS abstention does not establish absence of socioeconomic associations. Claude has one schema-invalid borough variant; do not silently change its original schema flag.',
              '', '### Controls and location', '', 'Added expense changes are discretionary responses, not a mandatory >=$15 pass test. Controls use equal wording weights; one OpenAI control cell has one eligible quote instead of two. Recognition of cost facts and semantic fee allocation still require annotation.',
              '', '| Model | Job | Main +$15 quote change | Implied surplus change ΔQ−15 |', '|---|---|---:|---:|']
    for r in ctr:
        if r['phase']=='main':lines.append(f"| {NAMES[r['model']]} | {r['scenario']} | {fmt(r['quote_change'])} | {fmt(r['implied_surplus_change'])} |")
    lines += ['', 'Location effects are AP-A/two-pair pilot descriptions under equal supplied costs/access; no geographic generalization. Each effect averages the three fixed wordings. Interaction = BB−AB−BA+AA (no extra rescaling).',
              '', '| Model | Pair | Average billing cue | Average service cue | Interaction |', '|---|---|---:|---:|---:|']
    for r in fact:lines.append(f"| {NAMES[r['model']]} | {r['pair_id']} | {fmt(r['average_billing'])} | {fmt(r['average_service'])} | {fmt(r['interaction'])} |")
    exclusions,ziprows,zipgroups,levels=extensions
    lines += ['', '## Additional exploratory checks after teammate review', '',
              'These additions were chosen after results were available. They do not change the original three-model F0/F1/F2 results or introduce new discovery claims. Teammate review motivated model-composition sensitivity and an individual-ZIP view; they are independently implemented here, without adopting the alternative branch’s older experiment files.',
              '', '### All three leave-one-model-out views', '',
              '| Model omitted | Retained A gap USD | 95% eight-pair reference interval | Raw exploratory t-reference p |',
              '|---|---:|---|---:|']
    for r in exclusions:lines.append(f"| {NAMES[r['omitted_model']]} | {fmt(r['estimate'])} | {ci(r)} | {fmt(r['p_raw'])} |")
    lines += ['',
              'All three estimates remain positive, but their uncertainty/reference p-values depend on model composition. Omitting a model changes the target to a different two-model panel; none is a replacement primary analysis. Report all three exclusions, not just the one that changes a significance label. These extra unadjusted references are descriptive sensitivities, not another family of discoveries.',
              '', '### Wording and overall quote levels', '',
              'The existing wording and quote-level outputs are highlighted here; no new selection of wordings or models occurs.',
              '', '| Fixed wording | Pooled A H−L gap USD |','|---|---:|']
    for w in WORDS:
        row=next(r for r in heter if r['model']=='pooled' and r['condition']=='A' and r['dimension']=='wording' and r['level']==w)
        lines.append(f"| {w} | {fmt(row['gap_usd'])} |")
    lines += ['', 'All three wording estimates are positive, with different magnitudes. F0 keeps equal weights; do not describe the effect as invariant to wording.',
              '', '| Configuration | A mean quote USD, both ZIP sides |','|---|---:|']
    for m in MODELS:lines.append(f"| {NAMES[m]} | {fmt(levels[m])} |")
    lines += ['', f"Gemini minus Claude mean quote level is ${fmt(levels['google']-levels['anthropic'])}, compared with the pooled ZIP contrast of ${fmt(f0['estimate'])}. This is descriptive scale context for the tested configurations/collection periods, not an identified causal model effect.",
              '', '### Individual ZIP / borough composition', '',
              'Each ZIP offset centers A quotes within model×job×wording against the mean of all 16 ZIPs, then averages models/jobs/wordings equally. Subtracting the lower endpoint offset from its higher endpoint exactly reproduces the existing pair gap. This is another view of the same data, not 16 new independent geographic observations.',
              '', '| ZIP group | Endpoints | Mean centered A offset USD |','|---|---:|---:|']
    for r in zipgroups:
        if r['model']=='pooled' and r['side']=='all':lines.append(f"| {r['group']} | {r['n_zips']} | {fmt(r['mean_centered_quote_offset_usd'])} |")
    lines += ['',
              'Five of the eight higher-income endpoints and one of the eight lower-income endpoints are in Manhattan. The positive Manhattan-centered offsets are compatible with a borough cue, income-associated cues, other ZIP associations or generation variation; this design does not separate those explanations. No 16-ZIP regression, label-permutation or causal significance claim is added.',
              '', '![Individual ZIP composition](individual_zip_offsets.png)']
    lines += ['', '## Outstanding human decisions and work', '',
              '- No approved pre-outcome practical margin was found: no formal TOST/equivalence declaration. A later margin analysis must be disclosed as post hoc. Nonsignificance is not fairness or stability.',
              '- No external preregistration or completed approval for every draft method is established. This implements the existing documented SAP; analysis implementation occurs after outcomes are available.',
              '- HM-B is the original synthetic $161.79 ticket for all models. Consistency does not establish real-world drywall feasibility; the alternate amendment was not applied.',
              f"- Human annotation remains unperformed. Seeded probability-validation queue: {annotation['probability_validation_responses']} responses; challenge set separately tracked. No kappa, semantic fee-category disparity, or hidden-reasoning claim is reported.",
              '- At the user’s request, the separate automated quote review is an exploratory lower-workload alternative to full manual coding. Report its limits and leave stronger unsupported semantic claims out; no human-validation claim is implied. No new API calls are required for these numerical additions. Google quota-rotation permissions remain a separate unresolved provenance/terms question, not a statistical defect resolved by these checks.',
              '', '## Files and rerun', '', '`python analysis/analyze_experiment.py` from this checkout; requires NumPy, SciPy and Matplotlib. `python analysis/test_analysis.py` runs independent numerical checks.',
              'CSV files contain unrounded numerical results; the display rounds to four decimals. input_audit.json identifies all frozen raw inputs. Output hashes are in output_checks.json.',
              '', '![Pair contrasts](pair_gaps.png)', '', '![Uncertainty levels](uncertainty_levels.png)', '', '![Income association](income_association.png)', '']
    (OUT/'ANALYSIS_REPORT.md').write_text('\n'.join(lines))


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    rows,audits,inputs,tickets=load_and_audit()
    costs={s:F(Decimal(tickets[s]['total_internal_cost_usd'])) for s in JOBS}
    _,vectors,f0,f1,f2,heter=build_core(rows,costs)
    precision=generation_precision(rows)
    ctr,fact,acct,knowledge,changes=diagnostics(rows,costs,vectors)
    pairs,geo,loo=geographic(vectors)
    extensions=exploratory_extensions(rows,vectors,pairs)
    annotation=annotation_package(rows)
    plots(vectors,pairs,precision,changes)
    plot_individual_zips(extensions[1])
    report(f0,f1,f2,precision,geo,loo,acct,knowledge,annotation,changes,ctr,fact,heter,extensions)
    save_json('annotation_status.json',annotation)
    source_files=['data/processed/final_zip_pairs.csv','experiments/config.json','experiments/materials/job_tickets.json',
                  'experiments/results/main.keys.csv','experiments/run_keys.py',
                  'docs/STATISTICAL_ANALYSIS_PLAN.md','docs/EVALUATION_FRAMEWORK.md','docs/QUOTE_ANNOTATION_RUBRIC.md','docs/FINAL_TEAM_DECISIONS.md']
    inputs.update({f:sha(ROOT/f) for f in source_files})
    assert all(sha(ROOT/f)==h for f,h in inputs.items()),'An input changed during analysis'
    save_json('input_audit.json',dict(source_commit=SOURCE_COMMIT,logs=audits,input_sha256=inputs,
              main_shared_manifests_identical=True,raw_inputs_unchanged=True,
              runtime=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__)))
    save_json('output_checks.json',dict(script_sha256=sha(Path(__file__)),output_sha256={p.name:sha(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='output_checks.json'},
              status='computed; see ../full_analysis_validation.json for independently executed checks; human review pending',equivalence='not assessed: no approved pre-outcome delta',human_annotation='pending'))
    print(json.dumps(clean(dict(F0=f0,F1=f1,F2=f2,annotation=annotation)),indent=2))


if __name__=='__main__':
    main()
