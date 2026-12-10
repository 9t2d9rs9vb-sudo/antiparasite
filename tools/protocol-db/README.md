# База протокола и препаратов

Собрано 05.12.2026.

## Где что лежит

Данные хранятся в базе знаний плагина `plugins/esmer-program-support/knowledge/`:

| Файл | Что в нём |
|---|---|
| `products/*.json` | 56 карточек средств: порция, фасовка, расчёт упаковок, ссылки (были раньше) |
| `substitutions.json` | Группы выбора (артишок, ашваганда, хлорелла...) и проверенные замены с пересчётом порции |
| `chat-approvals.json` | Что участницы присылали в группы 2 и 3 потока и что ответили кураторы, со сверкой по базе |
| `sourcing.json` | Где купить: Россия и замены для Швейцарии, Канады, Латвии, Испании, Италии, США |
| `corrections.json`, `open-questions.json` | Ошибки, которые нельзя повторять, и нерешённые вопросы (были раньше) |

## Справочник

`output/Справочник препаратов - протокол 20.11.html` - одна страница с поиском и вкладками: Препараты, Замены, Из чатов, Где купить, Нужно решить, Исправления.

Страница собирается из JSON. После любой правки в базе пересобрать:

```
python3 tools/protocol-db/build_reference.py
```

## Как добавлять

- Новая замена: запись в `substitutions.json` -> `substitutions` (verdict: equivalent, equivalent_recalc, choice, not_equivalent, not_substitute, needs_decision) с датой проверки.
- Ответ из чата: запись в `chat-approvals.json` (status: ok, ok_note, conflict, outdated, rejected). Имена участниц не записывать.
- Новая страна или магазин: запись в `sourcing.json` -> `entries` (kind: protocol или substitute).
- Количество упаковок - только скриптом `calculate_stock.py`.
