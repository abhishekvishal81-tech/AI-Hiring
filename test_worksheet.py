import unittest
from worksheet import evidence_worksheet,SAMPLES,ROLES
from streamlit.testing.v1 import AppTest
from pathlib import Path

class TestWorksheet(unittest.TestCase):
    def test_evidence_and_boundaries(self):
        rows=evidence_worksheet(SAMPLES["Demo profile A"],ROLES["Demo Business Analyst"])
        self.assertEqual(len(rows),4)
        self.assertEqual(rows[1]["Text evidence"],"Mention found")
        self.assertIn("Line 2:",rows[1]["Excerpt"])
        self.assertEqual(rows[-1]["Text evidence"],"Not found in sample")
        self.assertEqual(evidence_worksheet("NoSQL",["SQL"])[0]["Text evidence"],"Not found in sample")
        self.assertTrue(all("Score" not in row and "Rank" not in row for row in rows))
    def test_actual_app(self):
        at=AppTest.from_file(str(Path(__file__).with_name("app.py")),default_timeout=20).run()
        self.assertFalse(at.exception)
        at.button[0].click().run()
        self.assertFalse(at.exception)
        self.assertTrue(any(h.value=="Evidence for recruiter review" for h in at.subheader))
        self.assertEqual(len(at.dataframe[0].value),4)

if __name__=="__main__":unittest.main()
