import importlib.util
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('simulator', ROOT/'streaming'/'SmartRetail_Test_Streaming.py')
simulator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(simulator)


class TestProject(unittest.TestCase):
    def test_notebooks(self):
        notebooks = list((ROOT/'notebooks').glob('*.ipynb'))
        self.assertEqual(len(notebooks), 7)
        for path in notebooks:
            n = json.loads(path.read_text(encoding='utf-8'))
            self.assertEqual(n['nbformat'], 4)
            self.assertTrue(n['cells'])
            self.assertFalse(any(o.get('output_type') == 'error' for c in n['cells'] for o in c.get('outputs', [])))

    def test_dry_run(self):
        out = subprocess.check_output([sys.executable,str(ROOT/'streaming'/'SmartRetail_Test_Streaming.py'),'--dry-run'], text=True)
        events = [json.loads(line) for line in out.splitlines() if line.startswith('{')]
        self.assertEqual(len(events), 5)
        self.assertEqual(len(set(r['transaction_id'] for r in events)), 5)
        for r in events:
            self.assertTrue(r['is_simulated'])
            self.assertEqual(r['event_type'], 'SALE')
            self.assertTrue(1 <= r['unit_sales'] <= 8)
            self.assertTrue(r['event_time'].endswith('Z'))
            self.assertEqual(set(r), {'transaction_id','event_time','store_nbr','item_nbr','family','unit_sales','onpromotion','event_type','is_simulated'})

    @unittest.skipUnless(importlib.util.find_spec('pandas'),'pandas optionnel')
    def test_application_csv(self):
        sp = importlib.util.spec_from_file_location('utils', ROOT/'application'/'data_utils.py')
        utils = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(utils)
        csv = 'date,store_nbr,family,ventes_predites,horizon_jours\n2017-08-16,12,GROCERY I,4.5,1\n'
        self.assertEqual(utils.load_predictions(io.StringIO(csv)).ventes_predites.sum(), 4.5)
        with self.assertRaises(ValueError):
            utils.load_predictions(io.StringIO(csv+csv.splitlines()[1]+'\n'))
        with self.assertRaises(ValueError):
            utils.load_predictions(io.StringIO('date,value\n2017-08-16,5\n'))

if __name__ == '__main__':
    unittest.main()
