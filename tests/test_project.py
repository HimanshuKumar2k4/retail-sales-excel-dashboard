import unittest
import pandas as pd
from run import make_sales,clean_sales,retail
class TestProject(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw=make_sales();cls.df=clean_sales(cls.raw)
    def test_determinism(self):
       pd.testing.assert_frame_equal(self.raw,make_sales())
    def test_keys_and_refunds(self):
       self.assertFalse(self.df.duplicated(["order_id","line_id"]).any())
       self.assertTrue((self.df.loc[self.df.status.ne("Completed"),"revenue"]==0).all())
       self.assertTrue((self.df.loc[self.df.status.ne("Completed"),"gross_profit"]==0).all())
    def test_duplicate_cleaning(self):
       self.assertEqual(len(clean_sales(pd.concat([self.raw,self.raw.iloc[:1]]))),len(self.raw))
    def test_invalid_discount(self):
       raw=self.raw.copy();raw.loc[0,"discount"]=1.1
       with self.assertRaises(ValueError):clean_sales(raw)
    def test_metrics_reconcile(self):
       metrics,monthly,categories,groups=retail(self.df)
       for data in (monthly,categories,groups):
         self.assertAlmostEqual(data.revenue.sum(),metrics["revenue"],places=2)
         self.assertAlmostEqual(data.gross_profit.sum(),metrics["gross_profit"],places=2)
       self.assertEqual(groups.orders.sum(), metrics["orders"])
       self.assertAlmostEqual(metrics["aov"],metrics["revenue"]/metrics["orders"],places=2)
