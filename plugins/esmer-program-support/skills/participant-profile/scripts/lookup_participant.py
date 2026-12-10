#!/usr/bin/env python3
"""Look up one private cohort-3 record; never expose health data for ambiguous names."""
import argparse
import json
from pathlib import Path
import unicodedata

PLUGIN = Path(__file__).resolve().parents[3]
BASE = PLUGIN / 'knowledge' / 'cohort3'


def key(value):
    return unicodedata.normalize('NFKC', str(value)).casefold().strip().lstrip('@')


def load_record(record, collection):
    path = (BASE / record['path']).resolve()
    if not path.is_relative_to(BASE.resolve()) or not path.is_file():
        raise ValueError('Некорректный путь карточки в индексе')
    return {'status': 'found', 'collection': collection, 'record': json.loads(path.read_text(encoding='utf-8'))}


def lookup(query):
    query = key(query)
    if not query:
        raise ValueError('Нужен ник, ID или имя')
    index = json.loads((BASE / 'index.json').read_text(encoding='utf-8'))
    unmatched = json.loads((BASE / 'unmatched-index.json').read_text(encoding='utf-8'))
    rows = index['participants']
    exact, possible = [], []
    for row in rows:
        ids = {str(row['telegram_user_id'])}
        if row.get('gc_user_id'):
            ids.add(str(row['gc_user_id']))
        usernames = {key(x) for x in [row.get('username'), *row.get('aliases', [])] if x}
        names = {key(x) for x in [row.get('name'), row.get('gc_name'), *row.get('known_names', [])] if x}
        if query in ids or query in usernames or query in names:
            exact.append(('telegram_profile', row))
        elif any(query in name for name in names):
            possible.append(('telegram_profile', row))
    for row in unmatched['questionnaires']:
        if query == str(row['gc_user_id']) or query == key(row['name']):
            exact.append(('unmatched_questionnaire', row))
        elif query in key(row['name']):
            possible.append(('unmatched_questionnaire', row))
    if len(exact) == 1:
        return load_record(exact[0][1], exact[0][0])
    candidates = exact or possible
    return {'status': 'ambiguous' if candidates else 'not_found', 'medical_data_included': False,
            'candidates': [{'collection': kind, 'name': r['name'],
                            'telegram_user_id': r.get('telegram_user_id'),
                            'username': r.get('username'), 'gc_user_id': r.get('gc_user_id')}
                           for kind, r in candidates],
            'next_step': 'Уточните конкретный ник или ID; не соединяйте анкеты по похожему имени.'}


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
