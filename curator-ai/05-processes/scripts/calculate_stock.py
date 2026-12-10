#!/usr/bin/env python3
"""Stock arithmetic from supplied quantities, not a dose or treatment recommendation.

No network, third-party dependencies, account access, or persistent storage.
Read JSON from a path or stdin and write a JSON result to stdout.
All quantities within each record must use the same unit.
"""

import argparse
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_FLOOR
import json
from pathlib import Path
import sys


UNITS = {"capsule", "tablet", "ml", "g", "mg", "sachet", "portion"}


def quantity(value, field):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Decimal)):
        raise ValueError(f"{field}: требуется неотрицательное число")
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{field}: некорректное число") from exc
    if not result.is_finite() or result < 0:
        raise ValueError(f"{field}: требуется конечное неотрицательное число")
    return result


def whole(value, field, minimum=0):
    result = quantity(value, field)
    if result != result.to_integral_value() or result < minimum:
        raise ValueError(f"{field}: требуется целое число не меньше {minimum}")
    return int(result)


def number(value):
    if value == 0:
        return "0"
    result = format(value, "f")
    return result.rstrip("0").rstrip(".") if "." in result else result


def require_fields(value, required, allowed, context):
    if not isinstance(value, dict):
        raise ValueError(f"{context}: требуется объект")
    missing = required - value.keys()
    unknown = value.keys() - allowed
    if missing:
        raise ValueError(f"{context}: отсутствуют поля {', '.join(sorted(missing))}")
    if unknown:
        raise ValueError(f"{context}: неизвестные поля {', '.join(sorted(unknown))}")


def calculate_record(record):
    common = {"id", "unit", "package_quantity", "people", "remaining_quantity",
              "manufacturer_course_days", "price_per_package", "currency"}
    require_fields(record, {"id", "unit", "package_quantity"},
                   common | {"daily_quantity", "intake_days", "segments"}, "record")
    if not isinstance(record["id"], str) or not record["id"].strip():
        raise ValueError("id: требуется непустая строка")
    if not isinstance(record["unit"], str) or record["unit"] not in UNITS:
        raise ValueError(f"unit: допустимы {', '.join(sorted(UNITS))}")

    package = quantity(record["package_quantity"], "package_quantity")
    if package == 0:
        raise ValueError("package_quantity: количество в упаковке должно быть больше нуля")
    people = whole(record.get("people", 1), "people", minimum=1)
    remaining = quantity(record.get("remaining_quantity", 0), "remaining_quantity")

    if "segments" in record:
        if "daily_quantity" in record or "intake_days" in record:
            raise ValueError("Используйте либо segments, либо daily_quantity и intake_days")
        segments = record["segments"]
        if not isinstance(segments, list) or not segments:
            raise ValueError("segments: требуется непустой список этапов")
    else:
        require_fields(record, {"daily_quantity", "intake_days"},
                       common | {"daily_quantity", "intake_days"}, "record")
        segments = [{"daily_quantity": record["daily_quantity"],
                     "intake_days": record["intake_days"]}]

    total = Decimal(0)
    total_days = 0
    segment_results = []
    for index, segment in enumerate(segments, 1):
        require_fields(segment, {"daily_quantity", "intake_days"},
                       {"label", "daily_quantity", "intake_days"}, f"segment {index}")
        label = segment.get("label", str(index))
        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"segment {index}: label должен быть непустой строкой")
        daily = quantity(segment["daily_quantity"], f"segment {index}.daily_quantity")
        days = whole(segment["intake_days"], f"segment {index}.intake_days")
        segment_total = daily * days * people
        total += segment_total
        total_days += days
        segment_results.append({"label": label, "daily_quantity_per_person": number(daily),
                                "intake_days": days, "total_quantity": number(segment_total)})

    needed = max(Decimal(0), total - remaining)
    packages = int((needed / package).to_integral_value(rounding=ROUND_CEILING))
    after = remaining + packages * package - total
    warnings = []
    if "manufacturer_course_days" in record:
        course = whole(record["manufacturer_course_days"], "manufacturer_course_days", minimum=1)
        if total_days > course:
            warnings.append("Расчётные приёмные дни превышают указанный курс производителя. "
                            "Расчёт запаса не разрешает продление или повторение курса.")

    result = {"id": record["id"], "unit": record["unit"], "people": people,
              "intake_days": total_days, "segments": segment_results,
              "package_quantity": number(package), "total_quantity": number(total),
              "remaining_quantity": number(remaining), "quantity_to_buy": number(needed),
              "packages_to_buy": packages, "quantity_after_course": number(after),
              "warnings": warnings}
    if len(segment_results) == 1:
        use_per_day = quantity(segment_results[0]["daily_quantity_per_person"], "daily") * people
        if use_per_day > 0:
            result["full_intake_days_per_package"] = int(
                (package / use_per_day).to_integral_value(rounding=ROUND_FLOOR))

    if ("price_per_package" in record) != ("currency" in record):
        raise ValueError("Для стоимости нужны вместе price_per_package и currency")
    if "price_per_package" in record:
        currency = record["currency"]
        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("currency: требуется непустая строка")
        price = quantity(record["price_per_package"], "price_per_package")
        result["price_per_package"] = number(price)
        result["purchase_cost"] = number(price * packages)
        result["currency"] = currency
    return result


def calculate(payload):
    require_fields(payload, {"records"}, {"records"}, "input")
    records = payload["records"]
    if not isinstance(records, list) or not records:
        raise ValueError("records: требуется непустой список")
    results = [calculate_record(record) for record in records]
    ids = [record["id"] for record in results]
    if len(ids) != len(set(ids)):
        raise ValueError("id записей должны быть уникальными")
    return {"calculation_only": True, "treatment_approved": False, "records": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="-", help="Путь к JSON или - для stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            payload = json.load(sys.stdin, parse_float=Decimal)
        else:
            payload = json.loads(Path(args.input).read_text(encoding="utf-8"), parse_float=Decimal)
        print(json.dumps(calculate(payload), ensure_ascii=False, indent=2))
    except (OSError, ValueError, InvalidOperation) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
