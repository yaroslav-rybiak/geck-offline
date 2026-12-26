"""Unit-explicit planning calculations. Read one JSON object on stdin."""
import json
import math
import re
import sys


def calculate(values, sources=None):
    """Evaluate complete groups only. Sources are caller-provided input labels."""
    if not isinstance(values, dict) or not values:
        raise ValueError('Supply an object of numeric assumptions')
    sources = {} if sources is None else sources
    if (not isinstance(sources, dict) or not sources.keys() <= values.keys()
            or any(not isinstance(label, str) or not label.strip() for label in sources.values())):
        raise ValueError('Unknown input citation')
    for name, value in values.items():
        if type(value) not in (int, float) or not 0 <= value <= 1e15:
            raise ValueError(f'{name} must be a finite nonnegative number <= 1e15')
        if name in ('people','years','target_people','yield_kg_ha_year','kcal_kg',
                    'efficiency','daily_use','storage_efficiency','kcal_person_day') and not value:
            raise ValueError(f'{name} must be positive')
        if name in ('people','target_people','years','workers') and int(value) != value:
            raise ValueError(f'{name} must be integral')
        if name in ('birth_rate','death_rate','efficiency','storage_efficiency','capacity_factor') and value > 1:
            raise ValueError(f'{name} must be a fraction')
    if values.get('hours_worker_day', 0) > 24:
        raise ValueError('A day has 24 hours')
    if values.get('years', 0) > 200:
        raise ValueError('Projection horizon exceeds 200 years')
    result, formulas, warnings, known = {}, {}, [], set()
    v = values
    used = set()

    def ready(*keys):
        known.update(keys)
        if all(k in v for k in keys):
            used.update(keys)
            return True
        return False

    def emit(key, value, formula):
        if not math.isfinite(value):
            raise ValueError(f'Non-finite result for {key}')
        result[key] = value
        formulas[key] = formula

    if ready('people','target_people','years'):
        emit('required_annual_growth', (v['target_people']/v['people'])**(1/v['years'])-1,
             '(target_people / people) ** (1 / years) - 1 without migration')
    if ready('people','years','birth_rate','death_rate','arrivals_year','departures_year'):
        population = v['people']
        for year in range(int(v['years'])):
            population = population*(1+v['birth_rate']-v['death_rate']) + v['arrivals_year']-v['departures_year']
            if population < 0:
                raise ValueError(f'Excess departures in year {year+1}')
        emit('projected_people', population, 'repeat annually P*(1+birth_rate-death_rate)+arrivals_year-departures_year')
        if 'target_people' in v and population < v['target_people']:
            warnings.append('Population projection below target')
    if ready('people','kcal_person_day'):
        annual = v['people']*v['kcal_person_day']*365
        emit('kcal_year', annual, 'people * kcal_person_day * 365')
        if ready('yield_kg_ha_year','kcal_kg'):
            net_kcal = v['yield_kg_ha_year']*v['kcal_kg']
            if net_kcal == 0:
                raise ValueError('Net calories per hectare too small')
            required = annual / net_kcal
            emit('required_ha', required, 'kcal_year / (net yield_kg_ha_year * kcal_kg)')
            if ready('area_ha') and required > v['area_ha']:
                warnings.append('Available cropland below calculated requirement')
        if ready('reserve_kcal'):
            emit('reserve_days', v['reserve_kcal']*365/annual, 'reserve_kcal * 365 / kcal_year')
    if ready('reserve_months','first_harvest_month'):
        emit('food_margin_months', v['reserve_months']-v['first_harvest_month'],
             'reserve_months - first_harvest_month')
        if result['food_margin_months'] <= 0:
            warnings.append('No food reserve margin at first harvest')
    if ready('area_ha','crop_mm_day','effective_rain_mm_day','efficiency'):
        net = max(0, v['crop_mm_day']-v['effective_rain_mm_day'])
        emit('irrigation_l_day', net*v['area_ha']*10000/v['efficiency'],
             'max(0, crop_mm_day - effective_rain_mm_day) * area_ha * 10000 / efficiency')
    if ready('irrigated_ha','net_mm_season','efficiency'):
        emit('irrigation_l_season', v['net_mm_season']*v['irrigated_ha']*10000/v['efficiency'],
             'net_mm_season * irrigated_ha * 10000 / efficiency')
        if ready('area_ha') and v['irrigated_ha'] > v['area_ha']:
            warnings.append('Irrigated area exceeds available land')
        if ready('season_days'):
            if not v['season_days'] or int(v['season_days']) != v['season_days']:
                raise ValueError('Season length must be a positive integer')
            emit('season_mean_irrigation_l_day', result['irrigation_l_season']/v['season_days'],
                 'irrigation_l_season / season_days (average only, not peak demand)')
    if ready('people','domestic_l_person_day'):
        emit('domestic_l_day', v['people']*v['domestic_l_person_day'], 'people * domestic_l_person_day')
    known.update(('supply_l_day','industrial_l_day'))
    mean = result.get('season_mean_irrigation_l_day')
    if 'irrigation_l_season' in result and 'irrigation_l_day' in result:
        raise ValueError('Use separate reports for seasonal mean and daily irrigation')
    if mean is not None or 'industrial_l_day' in v or 'domestic_l_day' in result or 'irrigation_l_day' in result:
        used.update(('industrial_l_day','supply_l_day'))
        total = result.get('domestic_l_day',0)+result.get('irrigation_l_day',mean or 0)+v.get('industrial_l_day',0)
        emit('accounted_l_day', total, 'sum of specified domestic, irrigation and industrial L/day only')
        if 'irrigation_l_season' in result and mean is None:
            warnings.append('Seasonal irrigation excluded from daily balance without season_days')
        if 'supply_l_day' in v and total > v['supply_l_day']:
            warnings.append(f"Water shortfall {total-v['supply_l_day']:g} L/day")
    if ready('generation_kw','capacity_factor'):
        emit('generation_kwh_day', v['generation_kw']*24*v['capacity_factor'], 'generation_kw * 24 * capacity_factor')
    if ready('average_kw'):
        emit('consumption_kwh_day', v['average_kw']*24, 'average_kw * 24')
        if result.get('generation_kwh_day',math.inf) < result['consumption_kwh_day']:
            warnings.append('Average electricity demand exceeds generation')
        if ready('storage_hours','storage_efficiency'):
            emit('storage_kwh', v['average_kw']*v['storage_hours']/v['storage_efficiency'],
                 'average_kw * storage_hours / storage_efficiency')
    if ready('service_years','replacement_year'):
        emit('service_margin_years', v['service_years']-v['replacement_year'],
             'service_years - replacement_year')
        if result['service_margin_years'] <= 0:
            warnings.append('No commissioning margin before end of service')
    if ready('stock','daily_use'):
        emit('days_remaining', v['stock']/v['daily_use'], 'stock / daily_use in matching units')
    if ready('workers','hours_worker_day','assigned_hours_day'):
        available = v['workers']*v['hours_worker_day']
        used.add('people')
        if v['workers'] > v.get('people',math.inf):
            raise ValueError('Impossible workforce')
        emit('unassigned_hours_day', available-v['assigned_hours_day'], 'workers * hours_worker_day - assigned_hours_day')
        if available < v['assigned_hours_day']:
            warnings.append('Workforce overallocated')
    known.update('season_days yield_kg_ha_year kcal_kg reserve_kcal storage_hours storage_efficiency'.split())
    unknown = set(v)-known
    if unknown:
        raise ValueError(f'Unknown inputs {sorted(unknown)}')
    unused = sorted(set(v) - used)
    if unused:
        raise ValueError(f'Incomplete calculation for {unused}. Check required fields in README.md')
    return dict(assumptions={k:x for k,x in v.items() if k not in sources},
                cited_inputs={k:[v[k],sources[k]] for k in sources},
                calculated=result, formulas=formulas, warnings=warnings)


def planning_checks(text):
    """Extract only explicit, unambiguous quantities, without calling a model."""
    def one(pattern):
        matches = re.findall(pattern, text, re.I)
        return matches[0] if len(matches) == 1 else None

    def integer(s):
        return int(s.replace(',', ''))

    num = r'(?<![\d.,-])(\d{1,3}(?:,\d{3})+|\d{1,9})'
    inputs = {}
    target = one(num+r' people within (\d{1,3}) years\b')
    if target:
        initial = one(num+r' people\b(?! within)')
        if initial and 0 < int(target[1]) <= 200:
            inputs.update(people=integer(initial), target_people=integer(target[0]), years=int(target[1]))
    power = one(num+r'\s*kW\b')
    if power:
        inputs['generation_kw'] = integer(power)
        inputs['capacity_factor'] = 1
    if not inputs:
        return ''
    try:
        checks = calculate(inputs)
    except ValueError:
        return ''
    return ('Conditional arithmetic from apparent user quantities. Check interpretation. '
            'Capacity factor 1 gives an upper bound only. Growth is a required rate, not a forecast. '
            +json.dumps(checks))


if __name__ == '__main__':
    print(json.dumps(calculate(**json.load(sys.stdin)), indent=2, allow_nan=False))
