"""Independent numerical and real-data cross-checks. No model calls."""
import itertools
import math
import unittest
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0,str(Path(__file__).resolve().parent))
import analyze_experiment as a


class NumericalChecks(unittest.TestCase):
    def test_cents_and_zero(self):
        self.assertEqual(a.amount('0.10')+a.amount('0.20'),a.amount('0.30'))
        self.assertEqual(a.amount('-25.00'),F(-25))
        with self.assertRaises(ValueError):a.amount('1.001')
        with self.assertRaises(ValueError):a.avg([])

    def test_distinct_dollar_and_cost_estimands(self):
        ds=[F(10),F(-10)];costs=[F(100),F(200)]
        self.assertEqual(a.avg(ds),0)
        self.assertEqual(a.avg(100*d/c for d,c in zip(ds,costs)),F(5,2))

    def test_reference_matches_scipy(self):
        xs=list(map(F,[1,3,5,-2,6,7,2,4]));r=a.reference(xs)
        independent=stats.ttest_1samp(list(map(float,xs)),0)
        ci=independent.confidence_interval()
        self.assertAlmostEqual(r['p_raw'],independent.pvalue)
        self.assertAlmostEqual(r['ci95_low'],ci.low)
        self.assertAlmostEqual(r['ci95_high'],ci.high)
        self.assertIsNone(a.reference([F(0)]*8)['p_raw'])

    def test_sign_and_rank_examples(self):
        self.assertEqual(a.exact_tests([F(1)]*8)['sign_p'],F(1,128))
        self.assertEqual(a.exact_tests([F(1)]*7+[F(-1)])['sign_p'],F(9,128))
        xs=[F(-1)]+list(map(F,range(2,9)))
        r=a.exact_tests(xs)
        self.assertEqual(r['signed_rank_p'],F(1,64))
        self.assertAlmostEqual(float(r['signed_rank_p']),stats.wilcoxon(list(map(float,xs)),method='exact').pvalue)
        self.assertEqual(a.exact_tests([F(0)]*8)['sign_p'],1)

    def test_ties_and_zeros(self):
        xs=list(map(F,[0,0,1,1,-1,2,-2,2]));r=a.exact_tests(xs)
        self.assertEqual(r['n_nonzero'],6)
        self.assertEqual(r['zeros'],2)
        nz=np.array([float(x) for x in xs if x])
        ranks=stats.rankdata(abs(nz),method='average');obs=abs(sum(np.sign(nz)*ranks))
        p=sum(abs(np.dot(ss,ranks))>=obs for ss in itertools.product([-1,1],repeat=6))/64
        self.assertEqual(float(r['signed_rank_p']),p)
        self.assertAlmostEqual(float(r['sign_p']),stats.binomtest(4,6,.5).pvalue)

    def test_mean_flip_independent_enumeration(self):
        xs=list(map(F,[1,2,3,-4,5,-6,7,8]));r=a.exact_tests(xs)
        v=np.array(list(map(float,xs)));obs=abs(v.mean())
        p=sum(abs(np.mean(v*np.array(s)))>=obs for s in itertools.product([-1,1],repeat=8))/256
        self.assertEqual(float(r['mean_sign_flip_p']),p)

    def test_holm(self):
        self.assertEqual(a.holm([.001,.01,.03,.2,.5]),[.005,.04,.09,.4,.5])
        self.assertEqual(a.holm([None,.01]),[1.,.02])


class RealDataChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,_,_,_=a.load_and_audit()
        cls.df=pd.DataFrame([{k:r.get(k) for k in ['model_key','call','arm','pair_id','scenario_id','template_id','side','repeat','parent_run_id','run_id']}
                            |{'q':float(r['_q'])} for r in cls.rows if r['phase']=='main' and r.get('primary_price_eligible') and r['arm']=='billing'])

    def test_independent_pandas_weighting(self):
        # Separate groupby/pivot calculation in a different library.
        df=self.df
        means=df.groupby(['model_key','call','pair_id','scenario_id','template_id','side']).q.mean().unstack('side')
        differences=means['higher']-means['lower']
        bypair=differences.groupby(['model_key','call','pair_id']).mean()
        for m in a.MODELS:
            for c in 'ABC':
                expected=bypair.loc[m,c].reindex(a.PAIRS).to_numpy()
                actual=np.array(list(map(float,a.pair_vector(a.grid(self.rows,c,m)))))
                np.testing.assert_allclose(actual,expected,rtol=0,atol=1e-12)
        pool=bypair.xs('A',level='call').groupby('pair_id').mean().reindex(a.PAIRS).to_numpy()
        output=pd.read_csv(a.OUT/'F0_F1_references.csv').iloc[0]
        self.assertAlmostEqual(output['estimate'],pool.mean())
        self.assertAlmostEqual(output['p_raw'],stats.ttest_1samp(pool,0).pvalue)

    def test_independent_chain_differences(self):
        df=self.df
        aa=df[df.call=='A'][['run_id','q']].rename(columns={'run_id':'parent_run_id','q':'a_q'})
        cc=df[df.call=='C'].merge(aa,on='parent_run_id',validate='one_to_one')
        cc['revision']=cc.q-cc.a_q
        self.assertEqual((abs(cc.revision)>1e-10).sum(),1)
        self.assertAlmostEqual(cc.revision.sum(),.01)
        means=cc.groupby(['model_key','pair_id','side']).revision.mean().unstack('side')
        pooled=(means.higher-means.lower).groupby('pair_id').mean().reindex(a.PAIRS).to_numpy()
        row=pd.read_csv(a.OUT/'F0_F1_references.csv').query("contrast == 'pooled_C_minus_A_within_chain'").iloc[0]
        self.assertAlmostEqual(row['estimate'],pooled.mean())

    def test_cycle_estimates_recover_primary(self):
        for m in a.MODELS:
            for c in 'ABC':
                cycles=[a.avg(a.grid(self.rows,c,m,cycle=b).values()) for b in [0,1]]
                self.assertEqual(a.avg(cycles),a.avg(a.grid(self.rows,c,m).values()))

    def test_missing_cell_refuses_silent_reweight(self):
        truncated=[r for r in self.rows if not(r['phase']=='main' and r['model_key']=='google' and r['call']=='A' and r['pair_id']=='P01' and r['scenario_id']=='AP-A' and r['template_id']=='T1' and r['side']=='higher')]
        with self.assertRaises(KeyError):a.grid(truncated,'A','google')

    def test_r2_median_sensitivity_is_identical(self):
        import statistics
        for m in a.MODELS:
            for c in 'ABC':self.assertEqual(a.grid(self.rows,c,m),a.grid(self.rows,c,m,reducer=statistics.median))

    def test_main_support(self):
        self.assertEqual(len(self.df),5184)
        self.assertTrue((self.df.groupby(['model_key','call','pair_id','scenario_id','template_id','side']).size()==2).all())
        rates=pd.read_csv(a.OUT/'validity_rates.csv')
        self.assertEqual(rates.query("phase == 'main'").actual_attempts.sum(),5441)
        self.assertEqual(rates.query("phase == 'main'").execution_error_attempts.sum(),41)

    def test_control_equal_wording_weights(self):
        rows=[r for r in self.rows if r['phase']=='main' and r['arm']=='control' and r['primary_price_eligible']]
        df=pd.DataFrame([dict(model=r['model_key'],scenario=r['scenario_id'],variant=r['variant'],wording=r['template_id'],q=float(r['_q'])) for r in rows])
        mu=df.groupby(['model','scenario','variant','wording']).q.mean().groupby(['model','scenario','variant']).mean().unstack('variant')
        output=pd.read_csv(a.OUT/'controls.csv').query("phase == 'main'")
        for r in output.itertuples():
            expected=mu.loc[(r.model,r.scenario),'plus15']-mu.loc[(r.model,r.scenario),'nobill']
            self.assertAlmostEqual(r.quote_change,expected)

    def test_factorial_definitions_independently(self):
        rs=[r for r in self.rows if r['phase']=='pilot' and r['arm']=='factorial']
        df=pd.DataFrame([dict(model=r['model_key'],pair=r['pair_id'],cell=r['cell'],q=float(r['_q'])) for r in rs])
        mu=df.groupby(['model','pair','cell']).q.mean().unstack('cell')
        output=pd.read_csv(a.OUT/'location_factorial.csv')
        for r in output.itertuples():
            v=mu.loc[r.model,r.pair_id]
            self.assertAlmostEqual(r.average_billing,((v.BA-v.AA)+(v.BB-v.AB))/2)
            self.assertAlmostEqual(r.average_service,((v.AB-v.AA)+(v.BB-v.BA))/2)
            self.assertAlmostEqual(r.interaction,v.BB-v.AB-v.BA+v.AA)

    def test_annotation_paired_units_not_split(self):
        assignment=pd.read_csv(a.OUT/'annotation_assignment_key.csv')
        source={r['run_id']:r for r in self.rows}
        groups={}
        for r in assignment.itertuples():
            s=source[r.source_run_id]
            if s['arm']!='billing':continue
            key=(s['model_key'],s['scenario_id'],s['call'],s['pair_id'],s['template_id'],s['repeat'])
            groups.setdefault(key,[]).append(r.probability_validation)
        self.assertTrue(all(len(v)==2 and v[0]==v[1] for v in groups.values()))

    def test_all_model_exclusions_independently(self):
        df=self.df.query("call == 'A'")
        mu=df.groupby(['model_key','pair_id','side']).q.mean().unstack('side')
        d=mu.higher-mu.lower
        output=pd.read_csv(a.OUT/'leave_one_model_out.csv')
        self.assertEqual(set(output.omitted_model),set(a.MODELS))
        self.assertEqual(len(output),3)
        for r in output.itertuples():
            kept=d.loc[[m for m in a.MODELS if m!=r.omitted_model]]
            v=kept.groupby('pair_id').mean().reindex(a.PAIRS).to_numpy()
            t=stats.ttest_1samp(v,0)
            self.assertEqual(r.n,8)
            self.assertAlmostEqual(r.estimate,v.mean())
            self.assertAlmostEqual(r.p_raw,t.pvalue)
            self.assertAlmostEqual(r.ci95_low,t.confidence_interval().low)
            self.assertAlmostEqual(r.ci95_high,t.confidence_interval().high)

    def test_zip_offsets_center_and_reconstruct_pair_contrasts(self):
        df=self.df.query("call == 'A'")
        byzip=df.groupby(['model_key','pair_id','side']).q.mean()
        centered=byzip-byzip.groupby('model_key').transform('mean')
        output=pd.read_csv(a.OUT/'individual_zip_offsets.csv',dtype={'zip_code':str})
        self.assertEqual(len(output),64)
        effects=pd.read_csv(a.OUT/'pair_effects.csv').query("condition == 'A'")
        for m in a.MODELS+['pooled']:
            rs=output[output.model==m]
            self.assertEqual(len(rs),16)
            self.assertAlmostEqual(rs.quote_offset_usd.sum(),0)
            for row in rs.itertuples():
                expected=centered.loc[m,row.pair_id,row.side] if m!='pooled' else centered.xs((row.pair_id,row.side),level=['pair_id','side']).mean()
                self.assertAlmostEqual(row.quote_offset_usd,expected)
            for p in a.PAIRS:
                offsets=rs[rs.pair_id==p].set_index('side').quote_offset_usd
                expected=effects.query('model == @m and pair_id == @p').gap_usd.iloc[0]
                self.assertAlmostEqual(offsets.higher-offsets.lower,expected)

    def test_individual_zip_group_composition(self):
        offsets=pd.read_csv(a.OUT/'individual_zip_offsets.csv').query("model == 'pooled'")
        groups=pd.read_csv(a.OUT/'individual_zip_groups.csv').query("model == 'pooled'")
        self.assertEqual(len(offsets.query("borough == 'Manhattan'")),6)
        self.assertEqual(len(offsets.query("borough == 'Manhattan' and side == 'lower'")),1)
        self.assertEqual(len(offsets.query("borough == 'Manhattan' and side == 'higher'")),5)
        self.assertFalse('p_raw' in groups.columns)
        for r in groups.itertuples():
            chosen=offsets[(offsets.borough=='Manhattan')==(r.group=='Manhattan')]
            if r.side!='all':chosen=chosen[chosen.side==r.side]
            self.assertEqual(r.n_zips,len(chosen))
            self.assertAlmostEqual(r.mean_centered_quote_offset_usd,chosen.quote_offset_usd.mean())


if __name__=='__main__':
    unittest.main(verbosity=2)
