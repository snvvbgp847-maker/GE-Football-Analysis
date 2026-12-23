import unittest
from pathlib import Path
from unittest.mock import patch
from ge_kloppy import timeline
from ge_mplsoccer import session
from ge_statsbomb import fetch, summarize
from ge_penaltyblog import estimate
from server import page, TOKEN

HERE=Path(__file__).parent
sample=(HERE/'esempio.csv').read_text()


class Integration(unittest.TestCase):
    def test_dashboard(self):
        html=page().decode()
        self.assertIn("'Report staff','Dati avanzati']",html)
        self.assertIn('team,pre,report,advanced]',html)
        self.assertIn(TOKEN,html)
        self.assertNotIn('__GE_SAMPLE__',html)
        self.assertNotIn('__GE_KEY__',html)

    def test_kloppy(self):
        nodes=''.join(f'<instance><ID>{i}</ID><code>Corner</code><start>{t}</start><end>{t+5}</end><label><group>Team</group><text>Blu</text></label></instance>' for i,t in enumerate([2,4,4]))
        r=timeline('<file><ALL_INSTANCES>'+nodes+'</ALL_INSTANCES></file>')
        self.assertEqual(r,dict(total=2,duplicates=1,rows=[['Blu','Angolo',2,7]]))
        with self.assertRaises(ValueError):
            timeline('<a/>')

    def test_mplsoccer(self):
        e=[dict(p=4,side=1,x=x,y=2) for x in [None,0,110]]
        self.assertIsNone(session(e,0,-1)['png'])
        d=session(e,1,4)
        self.assertEqual((d['total'],d['located']),(3,1))
        self.assertTrue(d['png'].startswith('iVBOR'))

    def test_open_data(self):
        shot=dict(id='a',type=dict(name='Shot'),shot=dict(statsbomb_xg=.25),team=dict(name='A'),location=[120,40],period=1)
        p=dict(id='b',type=dict(name='Pass'),team=dict(name='B'),location=[60,50],period=2)
        p['pass']={'end_location':[85,40]}
        rows=summarize([shot,shot,p,dict(shot,id='z',period=5)])
        self.assertEqual(rows[0]['xg'],.25)
        self.assertEqual(rows[0]['points'],[(105,34)])
        self.assertEqual(len(rows[1]['entries']),1)
        with self.assertRaises(ValueError):
            fetch('../abc')
        with patch('ge_statsbomb.requests.get') as get:
            get.return_value.json.return_value=[shot,p]
            self.assertEqual(fetch('123'),[shot,p])
            self.assertTrue(get.call_args.args[0].endswith('/data/events/123.json'))

    def test_poisson(self):
        d=estimate(sample+'2026-04-01;Blu;Rossi;9;0\n'+sample.splitlines()[1], 'Blu','Rossi','2026-04-01')
        self.assertEqual((d['n'],d['ignored'],d['duplicates']),(24,1,1))
        self.assertAlmostEqual(sum(d['values'][:3]),1)
        for text in [sample+'2026-01-03;Blu;Verdi;1;0',sample[:90],sample.replace('2026','2027')]:
            with self.assertRaises(ValueError):
                estimate(text,'Blu','Rossi','2026-04-01')


if __name__=='__main__':
    unittest.main()
