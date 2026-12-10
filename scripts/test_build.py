import csv
import unittest
from pathlib import Path

class SourceRefresh(unittest.TestCase):
    def test_complete_real_dollar_source(self):
        rows=list(csv.DictReader(Path('data/household-income-us-historical.csv').read_text().splitlines()))
        self.assertEqual(len(rows),61)
        self.assertEqual(rows[0]['Year'],'2025')
        self.assertEqual(float(rows[0]['Top 5 percent']),354000)
        self.assertEqual(float(rows[-1]['Lowest']),23620)
        self.assertEqual(sum(r['Year']=='2017' for r in rows),2)
        self.assertEqual(sum(r['Year']=='2013' for r in rows),2)
        self.assertEqual(set(int(r['Year']) for r in rows),set(range(1967,2026)))
    def test_labels_preserved(self):
        rows=list(csv.DictReader(Path('data/source-year-labels.csv').read_text().splitlines()))
        self.assertEqual(len(rows),61)
        self.assertEqual([r['Source label'] for r in rows if r['Year']=='2013'],['2013 (39)','2013 (38)'])

if __name__=='__main__':unittest.main()
