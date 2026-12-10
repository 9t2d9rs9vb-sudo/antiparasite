"""Purchasing arithmetic only. Does not select doses or approve treatment."""
from __future__ import annotations
import argparse
import json
from decimal import Decimal, ROUND_CEILING
from pathlib import Path


def decimal(value):
    result = Decimal(str(value))
    if not result.is_finite() or result < 0:
        raise ValueError('Quantities must be finite and nonnegative')
    return result


def purchasing_stock(per_intake_day, intake_days, package_size, people=1, remaining=0):
    daily, days, size = map(decimal, (per_intake_day, intake_days, package_size))
    persons, balance = map(decimal, (people, remaining))
    if size <= 0 or persons < 1 or persons != persons.to_integral_value() or days != days.to_integral_value():
        raise ValueError('Positive package size, people >= 1, and whole intake days required')
    total = daily * days * persons
    needed = max(Decimal(0), total - balance)
    packs = int((needed / size).to_integral_value(rounding=ROUND_CEILING))
    return {'total_quantity': float(total), 'remaining_quantity': float(balance),
            'quantity_to_buy': float(needed), 'packages_to_buy': packs}


def labelled_cycle_days(calendar_days, on_days, off_days):
    """Only use when this exact on/off cycle is explicitly established by a source."""
    values = [decimal(x) for x in (calendar_days, on_days, off_days)]
    if any(v != v.to_integral_value() for v in values):
        raise ValueError('Cycle lengths must be whole days')
    calendar, on, off = map(int, values)
    if on < 1 or off < 1:
        raise ValueError('Both an intake block and a break are required')
    cycles, tail = divmod(calendar, on + off)
    return cycles * on + min(tail, on)


def calculate(record):
    if record.get('unit') not in {'g', 'mg', 'ml', 'capsule', 'tablet', 'sachet', 'portion'}:
        raise ValueError('Use one explicit unit for both daily quantity and package size')
    result = {'id': record['id'], 'unit': record['unit'],
              'calculation_only': True, 'treatment_approved': False}
    args = dict(per_intake_day=record['daily_quantity'], package_size=record['package_quantity'],
                people=record.get('people', 1), remaining=record.get('remaining_quantity', 0))
    if record.get('labelled_cycle'):
        cycle = record['labelled_cycle']
        days = labelled_cycle_days(record['calendar_days'], cycle['on_days'], cycle['off_days'])
        result['labelled_calendar_intake_days'] = days
        result['labelled_calendar_stock'] = purchasing_stock(intake_days=days, **args)
    if record.get('manufacturer_course_days') is not None:
        days = record['manufacturer_course_days']
        result['manufacturer_course_stock'] = purchasing_stock(intake_days=days, **args)
    if record.get('arithmetic_intake_days') is not None:
        days = record['arithmetic_intake_days']
        result['conditional_intake_day_stock'] = purchasing_stock(intake_days=days, **args)
        result['conditional_stock_is_not_course_extension'] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='JSON object with a records array')
    args = parser.parse_args()
    payload = json.loads(args.input.read_text())
    print(json.dumps({'results': [calculate(r) for r in payload['records']]}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
