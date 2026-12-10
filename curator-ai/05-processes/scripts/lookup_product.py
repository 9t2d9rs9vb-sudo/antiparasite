#!/usr/bin/env python3
"""Find a packaged product record without conflating formulations or package sizes."""
import argparse
import json
from pathlib import Path
import unicodedata

PLUGIN = Path(__file__).resolve().parents[3]
BASE = PLUGIN / 'knowledge' / 'products'


def key(value):
    return unicodedata.normalize('NFKC', str(value)).casefold().strip().replace('ё', 'е')


def lookup(query):
    query = key(query)
    if not query:
        raise ValueError('Нужен товар или его идентификатор')
    rows = json.loads((BASE / 'index.json').read_text(encoding='utf-8'))['products']
    exact = [r for r in rows if query in {key(r['product_id']), key(r['name'])}]
    if len(exact) == 1:
        path = (BASE / exact[0]['path']).resolve()
        if not path.is_relative_to(BASE.resolve()) or not path.is_file():
            raise ValueError('Некорректный путь продукта в индексе')
        return {'status': 'found', 'record': json.loads(path.read_text(encoding='utf-8'))}
    aliases = {'дайга': 'daigo', 'дайго': 'daigo', 'тудка': 'tudca', 'тутка': 'tudca',
               'пробиель': 'пробиэль', 'эспенель': 'эспенэль'}
    query = aliases.get(query, query)
    found = exact or [r for r in rows if query in key(' '.join([r['name'], r.get('strength_and_package_label', ''), *r.get('aliases', [])]))]
    return {'status': 'choose_exact_variant' if found else 'not_found',
            'candidates': [{'product_id': r['product_id'], 'name': r['name'],
                            'strength_and_package_label': r.get('strength_and_package_label'),
                            'path': r['path']} for r in found],
            'next_step': 'Выберите точную форму, дозировку и фасовку. Совпадение названия не подтверждает взаимозаменяемость.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query')
    args = parser.parse_args()
    try:
        print(json.dumps(lookup(args.query), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
