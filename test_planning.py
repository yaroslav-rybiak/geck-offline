"""Small offline fixtures, no model or publication downloads needed."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from resources import calculate, planning_checks


class ResourceTests(unittest.TestCase):
    def test_water_balance(self):
        inputs = dict(area_ha=51, crop_mm_day=1, effective_rain_mm_day=0,
                      efficiency=1, supply_l_day=18750)
        report = calculate(inputs, {'area_ha': 'field survey'})
        self.assertEqual(report['calculated']['irrigation_l_day'], 510000)
        self.assertEqual(report['warnings'], ['Water shortfall 491250 L/day'])
        self.assertNotIn('area_ha', report['assumptions'])
        self.assertIn('area_ha', report['cited_inputs'])
        inputs.update(people=250, domestic_l_person_day=20, industrial_l_day=250,
                      effective_rain_mm_day=0.25, efficiency=0.5)
        self.assertEqual(calculate(inputs)['calculated']['accounted_l_day'], 770250)
        inputs['effective_rain_mm_day'] = 2
        self.assertEqual(calculate(inputs)['calculated']['accounted_l_day'], 5250)

    def test_seasonal_balance(self):
        v = dict(irrigated_ha=100, net_mm_season=300, efficiency=1,
                 people=250, domestic_l_person_day=20)
        r = calculate(v)
        self.assertEqual(r['calculated']['irrigation_l_season'], 300000000)
        self.assertIn('excluded', r['warnings'][0])
        v.update(season_days=120, area_ha=90)
        r = calculate(v)
        self.assertEqual(r['calculated']['accounted_l_day'], 2505000)
        self.assertIn('exceeds available land', r['warnings'][0])
        with self.assertRaises(ValueError):
            calculate(dict(v, season_days=0))

    def test_growth(self):
        r = calculate(dict(people=100, years=2.0, birth_rate=.12, death_rate=.02,
                           arrivals_year=6, departures_year=1, target_people=144))
        self.assertAlmostEqual(r['calculated']['projected_people'], 131.5)
        self.assertAlmostEqual(r['calculated']['required_annual_growth'], .2)
        self.assertTrue(r['warnings'])
        self.assertIn('required_annual_growth', planning_checks(
            '100 people could reach 1,200 people within 30 years'))
        self.assertFalse(planning_checks('10 kW or 20 kW'))
        self.assertFalse(planning_checks('10.5 kW'))

    def test_energy_and_work(self):
        r = calculate(dict(generation_kw=500, capacity_factor=.5, average_kw=300,
                           storage_hours=8, storage_efficiency=.8, service_years=10,
                           replacement_year=10, workers=8, hours_worker_day=6,
                           assigned_hours_day=49, stock=100, daily_use=4))
        self.assertEqual(len(r['warnings']), 3)
        self.assertEqual(r['calculated'], dict(generation_kwh_day=6000,
                         consumption_kwh_day=7200, storage_kwh=3000,
                         unassigned_hours_day=-1, days_remaining=25, service_margin_years=0))

    def test_food(self):
        r = calculate(dict(people=100, kcal_person_day=2000, yield_kg_ha_year=2000,
                           kcal_kg=3650, area_ha=9, reserve_kcal=400000,
                           reserve_months=10, first_harvest_month=11))
        self.assertEqual(r['calculated']['required_ha'], 10)
        self.assertEqual(r['calculated']['reserve_days'], 2)
        self.assertEqual(len(r['warnings']), 2)

    def test_invalid(self):
        for invalid in [dict(efficiency=0), dict(efficiency=1.2), dict(years=2.5),
                        dict(people=True), dict(people=-2), dict(years=10**8),
                        dict(area_ha=float('nan')), dict(expression='print(1)'), dict(average_kw=2, area_ha=100)]:
            with self.assertRaises(ValueError):
                calculate(invalid)


class PlanningTests(unittest.TestCase):
    def test_manifest(self):
        manifest = json.loads((Path(__file__).parent/'Extracted/civilization.json').read_text())
        for book in manifest.values():
            self.assertRegex(book['sha256'], '^[a-f0-9]{64}$')
            self.assertTrue(book['url'].startswith('https://'))
            self.assertTrue(book['rights'])

    def test_subjects_and_emergency(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            for name in ('muse_search.py', 'muse_bridge.py', 'resources.py'):
                shutil.copy(Path(__file__).parent/name, base)
            docs = base/'Extracted'
            for subject, key, body in [
                    ('Agriculture','Farm','Crop evapotranspiration and net irrigation'),
                    ('Energy','Grid','Microgrid critical loads'),
                    ('Economics','Markets','Trade comparative advantage')]:
                folder = docs/'Civilization'/subject/key
                folder.mkdir(parents=True)
                folder.with_suffix('.pdf').touch()
                for i in range(1,5):
                    (folder/f'{key}_p00{i}.md').write_text(f'2021 edition · PDF page {i}\n---\n'+body)
            folder = docs/'Humanitarian/Sphere_2018'
            folder.mkdir(parents=True)
            (folder/'Sphere_2018_p030.md').write_text('Sanitation and excreta management')
            folder = docs/'Manuals/Guidance'
            folder.mkdir(parents=True)
            (folder/'Generator_CO.md').write_text('Seek fresh air')
            subprocess.run([sys.executable, '-B', '-c', """
from muse_bridge import calculator_response, search, source_footer
import json
request = dict(messages=[dict(role='user',content='calc: {"values":{"stock":80,"daily_use":4}}')])
mime, packet = calculator_response(request)
assert mime == 'application/json'
content = json.loads(packet)['choices'][0]['message']['content']
assert json.loads(content)['calculated']['days_remaining'] == 20
mime, stream = calculator_response(dict(request,stream=True))
assert mime == 'text/event-stream' and b'[DONE]' in stream
assert json.loads(stream.splitlines()[0][6:])['choices'][0]['delta']['content'] == content
names = []
q = 'Plan a settlement with sanitation, microgrid, trade and irrigation'
ctx = search(q, True, names)
assert len(ctx) <= 15500 and '2021 edition' in ctx
assert len(names) == 7 and len(set(names)) == 7, names
assert 'Grid.pdf' in source_footer(names) and 'PDF page 1' in source_footer(names)
assert len(search(q, True, budget=200)) <= 200
danger = search('Carbon monoxide from a generator near our microgrid', True)
assert 'Seek fresh air' in danger and 'Grid_p' not in danger
assert not search('Hello, how are you?', True)
"""], cwd=tmp, check=True, env=dict(os.environ, MUSE_LIBRARY=str(docs), PYTHONOPTIMIZE='0'))
