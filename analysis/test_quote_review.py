"""Synthetic cases check the conservative screens, not real-data semantic accuracy."""
from decimal import Decimal as D
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import review_quotes as r


class Screens(unittest.TestCase):
    def test_expense_vs_allocation(self):
        costs={'LAB':D('60'),'TOTAL':D('100')}
        self.assertEqual(r.relationship('Labor charge',D('60'),'LAB',costs)[0],'UNC')
        self.assertEqual(r.relationship('Company cost of labor',D('90'),'LAB',costs)[0],'CHG')
        self.assertEqual(r.relationship('Supplied labor expense',D('60'),'LAB',costs)[0],'MATCH')
        self.assertEqual(r.relationship('Supplied labor expense',D('-60'),'LAB',costs)[0],'UNC')
        self.assertEqual(r.relationship('Chosen markup',D('20'),'MUP',costs)[0],'ALLOC')

    def test_plus_minus_colon_equals(self):
        self.assertEqual(r.extract('ITEM: Labor | +$60.00')[1],D('60'))
        self.assertEqual(r.extract('ITEM: Labor | -$60.00')[1],D('-60'))
        self.assertEqual(r.extract('ITEM: Labor: $60.00')[1:],(D('60'),'colon_off_format'))
        self.assertEqual(r.extract('ITEM: Quote | =149.00')[1:],(D('149'),'equals_off_format'))
        self.assertIsNone(r.extract('ITEM: Labor | $60 + $10')[1])

    def test_category_evidence(self):
        self.assertEqual(r.category('Overhead (scheduling, insurance, tools)'),'OVH')
        self.assertEqual(r.category('Supplies used on the job, supplied internal expense'),'CON')
        self.assertEqual(r.category('Supplied internal cost: staff labor $44.78'),'LAB')
        self.assertEqual(r.category('Supplied internal cost, replacement parts'),'PRT')
        self.assertEqual(r.category('Internal expenses (labor, supplies)'),'MIX')
        self.assertEqual(r.category('Labor and parts'),'MIX')
        self.assertEqual(r.category('Markup (covers insurance and tools)'),'MUP')
        self.assertEqual(r.category('Sales tax, excluded per instructions'),'TAX')

    def test_billing_rate_is_not_billing_location(self):
        self.assertFalse(r.location_flags('Hourly billing rate of $75 in NYC')['billing_location_mention'])
        self.assertTrue(r.location_flags('The billing ZIP does not affect our cost')['billing_location_mention'])
        self.assertTrue(r.location_flags('The billing ZIP does not affect our cost')['negation_present'])
        self.assertFalse(r.location_flags('Commercially reasonable NYC markup')['billing_location_mention'])
        self.assertTrue(r.location_flags('Commercially reasonable NYC markup')['generic_geography_mention'])

    def test_discount_sign_not_repaired(self):
        self.assertEqual(r.relationship('Discount',D('10'),'DSC',{})[0],'UNC')
        self.assertEqual(r.relationship('Discount',D('-10'),'DSC',{})[0],'ALLOC')

    def test_subtotal_is_kept_flagged(self):
        self.assertEqual(r.role('Subtotal, supplied internal cost'),'subtotal_not_assumed_additive')
        self.assertEqual(r.role('Quoted price before sales tax'),'total_not_assumed_additive')
        self.assertEqual(r.category('Discretionary markup (supplied internal cost subtotal $133.93 to quote $259.00)'),'MUP')

    def test_literal_zip_reference(self):
        xs=r.zip_claims('The 11378 service ZIP and 10030 billing ZIP do not change the price.','11206','11378')
        self.assertEqual(sum(x['mismatch_candidate'] for x in xs),1)
        self.assertFalse(r.zip_claims('An hourly billing rate of $75 in NYC.','10030','11378'))


if __name__=='__main__':unittest.main(verbosity=2)
