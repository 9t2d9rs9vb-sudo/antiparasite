#!/usr/bin/env python3
"""Собирает справочник препаратов протокола в один HTML-файл.

Источник истины - JSON в plugins/esmer-program-support/knowledge/.
Запуск из корня папки «Антипаразитарная чистка»:
    python3 tools/protocol-db/build_reference.py
Результат: output/Справочник препаратов - протокол 20.11.html
Скрипт только читает базу и пишет один HTML. Telegram и сеть не трогает.
"""
import json
import html
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KB = ROOT / "plugins/esmer-program-support/knowledge"
OUT = ROOT / "output/Справочник препаратов - протокол 20.11.html"

# Цены 19.11 (ключ сметы -> карточки)
PRICE_KEYS = {
    "artichoke": ["p6", "p7"], "ashwagandha": ["p8", "p9", "p10"], "chlorella": ["p4", "chl500", "p5", "sun200"],
    "lecithin": ["p3", "p2"], "silver": ["silver"], "melatonin": ["melatonin"], "tudca": ["p12"],
    "tudca_allmax": ["p11"], "blend": ["p14"], "espenel": ["p15"], "blackseed": ["p16"], "bioray": ["p21"],
    "now_complex": ["p20"], "immune": ["p23"], "candidase": ["p24"], "repair": ["p25"], "mucostop": ["mucostop"],
    "ferritin": ["p35"], "urso250_50": ["urso250"], "urso500_50": ["urso500"], "enterosgel": ["enterosgel"],
    "polisorb": ["polisorb"], "probielle": ["p29"], "collagen_dhc": ["p32"], "collagen_meiji": ["p30"],
    "collagen_shiseido": ["p31"], "daigo10": ["p27"], "daigo5": ["p28"], "chaga": ["p37"], "turkey": ["p36"],
    "reishi": ["reishi"], "ahcc": ["p39"], "walnut_na": ["walnut_na"], "walnut_caps": ["walnut_caps"],
    "wormwood": ["wormwood"], "device": ["device"], "magnesium": ["magnesium"], "potassium": ["potassium"],
    "reamberin": ["reamberin"], "heptral": ["heptral"], "glation": ["glation"], "laennec": ["laennec"],
    "actoflor": ["daigo_alt"], "hylak": ["daigo_alt2"], "maxilac": ["probielle_alt2"], "metagenics": ["probielle_alt"],
}

# Этап и раздел для позиций вне групп выбора
EXTRA = {
    "p14": ("Активный этап", "Активный этап, 51 день"),
    "p15": ("Активный этап", "Активный этап, 51 день"),
    "p16": ("Активный этап", "Активный этап, 51 день"),
    "p35": ("Восстановление", "Восстановление, первый месяц"),
    "melatonin": ("База", "Подготовка и активный этап, по инструкции до 8 недель"),
    "silver": ("Не в схеме 20.11", "Не входит в приём внутрь по протоколу 20.11"),
    "device": ("Активный этап", "Вторая половина активного этапа, по желанию"),
    "ivermectin": ("Лекарственные позиции и сорбенты", "Только по назначению врача"),
    "magnesium": ("Восстановление", "По потребности"),
    "potassium": ("Восстановление", "По потребности"),
    "reamberin": ("Инфузии", "Только по плану клиники"),
    "heptral": ("Инфузии", "Только по плану клиники"),
    "glation": ("Инфузии", "Только по плану клиники"),
    "laennec": ("Инфузии", "Только по плану клиники"),
    "wormwood_surskie500mg60": ("Вне каталога", "Исторический товар, нужна отдельная проверка"),
    "natures_answer_black_walnut_wormwood30ml": ("Вне каталога", "Исторический товар, нужна отдельная проверка"),
}
SECTION_ORDER = ["База", "Активный этап", "Ферменты", "Лекарственные позиции и сорбенты", "Восстановление",
                 "Инфузии", "Не в схеме 20.11", "Вне каталога"]


def load(name):
    return json.loads((KB / name).read_text(encoding="utf-8"))


def flat(records):
    out = []
    for v in records.values():
        if isinstance(v, list):
            out.extend(x for x in v if isinstance(x, dict))
    return out


def main():
    index = load("products/index.json")
    subs = load("substitutions.json")
    approvals = load("chat-approvals.json")
    sourcing = load("sourcing.json")
    prices = load("price-budget-snapshot.json")
    corrections = flat(load("corrections.json"))
    open_q = flat(load("open-questions.json"))

    group_of = {}
    for g in subs["groups"]:
        for pid in g["members"]:
            group_of.setdefault(pid, g)

    price_of = {}
    for key, pids in PRICE_KEYS.items():
        if key in prices["prices"]:
            for pid in pids:
                price_of[pid] = prices["prices"][key]

    products = []
    for item in index["products"]:
        card = json.loads((KB / "products" / item["path"]).read_text(encoding="utf-8"))
        pid = card["product_id"]
        g = group_of.get(pid)
        if g:
            section, stage, group = g["section"], ", ".join(g["stage"]), g["title"]
        else:
            section, stage = EXTRA.get(pid, ("Другое", ""))
            group = ""
        scen = []
        for s in card.get("stock_scenarios", []):
            calc = (s.get("calculations") or [{}])[0].get("result") or {}
            if not calc:
                continue
            scen.append({
                "days": calc.get("intake_days"),
                "daily": s.get("daily_quantity"),
                "pack": s.get("package_quantity"),
                "packs": calc.get("packages_to_buy"),
                "left": calc.get("quantity_after_course"),
                "unit": s.get("source_unit_label") or s.get("unit"),
                "note": s.get("horizon_note") or "",
            })
        products.append({
            "id": pid, "name": card["name"], "label": card["strength_and_package_label"],
            "aliases": item.get("aliases") or [], "section": section, "stage": stage, "group": group,
            "portion": card.get("programme_portion") or [], "limits": card.get("manufacturer_distinction_or_limits") or [],
            "important": card.get("important_limit"), "optional": card.get("optional"),
            "url": card.get("product_url"), "label_url": card.get("label_url"),
            "price": price_of.get(pid), "scenarios": scen,
        })

    data = {
        "built": date.today().isoformat(),
        "kb_checked": index.get("knowledge_checked_date"),
        "sections": SECTION_ORDER,
        "products": products,
        "groups": subs["groups"],
        "subs": subs["substitutions"],
        "verdicts": subs["verdict_labels"],
        "rules": subs["rules"],
        "approvals": approvals["items"],
        "approval_labels": approvals["status_labels"],
        "sourcing": sourcing["entries"],
        "countries": sourcing["countries"],
        "sourcing_notes": sourcing["notes"],
        "corrections": [{"id": c.get("correction_id"), "topic": c.get("topic") or c.get("error") or "",
                         "text": c.get("correction") or c.get("exclude") or c.get("current_basis") or c.get("claim_to_exclude") or ""}
                        for c in corrections],
        "open": [{"id": o.get("record_id"), "topic": o.get("topic", ""),
                  "text": o.get("difference") or o.get("details") or o.get("status") or o.get("detail") or "",
                  "handling": o.get("handling") or o.get("action") or ""} for o in open_q],
    }
    template = (Path(__file__).with_name("reference_template.html")).read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    OUT.write_text(template.replace("/*DATA*/null", payload), encoding="utf-8")
    print(f"OK: {OUT.relative_to(ROOT)} - {len(products)} препаратов, {len(subs['substitutions'])} замен, "
          f"{len(approvals['items'])} согласований из чатов, {len(sourcing['entries'])} ссылок по странам")


if __name__ == "__main__":
    main()
