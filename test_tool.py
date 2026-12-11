# Created and owned by Shoukhin.
import unittest
from tool import audit
def i(name="a",start=0,detected=None,restored=None,**kw):return dict(id=name,started_at=start,detected_at=detected,restored_at=restored,**kw)
def run(*items):return audit(dict(as_of=1000,default_rto_seconds=100,incidents=list(items)))
class Tests(unittest.TestCase):
    def test_boundary(self):self.assertEqual(run(i(restored=100))["incidents"][0]["status"],"restored_within_rto")
    def test_open(self):self.assertEqual(run(i(start=900))["incidents"][0]["status"],"open_within_budget")
    def test_overdue(self):self.assertEqual(run(i(),i("b",restored=101))["overdue_count"],2)
    def test_means(self):
        r=run(i(detected=10,restored=50),i("b",detected=11,restored=51),i("c"))
        self.assertEqual(r["mean_detection_seconds"],{"numerator":21,"denominator":2});self.assertEqual(r["mean_restoration_seconds"],{"numerator":101,"denominator":2})
    def test_missing(self):self.assertIsNone(run(i(restored=50))["mean_detection_seconds"])
    def test_override(self):self.assertEqual(run(i(restored=101,rto_seconds=200))["overdue_count"],0)
    def test_empty(self):self.assertEqual(run()["restored_count"],0)
    def test_invalid(self):
        for items in ([i(start=-1)],[i(start=1001)],[i(detected=5,restored=4)],[i(detected=True)],[i(),i()],[i(rto_seconds=-1)]):
            with self.assertRaises(ValueError):run(*items)
