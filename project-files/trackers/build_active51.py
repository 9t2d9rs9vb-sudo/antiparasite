import html
sections = [
 ("УТРО - СРАЗУ ПОСЛЕ ПОДЪЁМА, СТРОГО НАТОЩАК", "#e4f0e9", [
  ("Сразу после подъёма", "Сбор №68-а - 1-й приём", "1 ч. л. измельчённого сбора. Не заваривать: запить<br>200-250 мл тёплой воды 40-50 °C."),
  ("После сбора", "Эспенэль mHerbs (или Популин)", "2,5 мл = ½ мерной ложки 5 мл. Запить стаканом воды."),
  ("Через 5 минут", "Коллоидное серебро, 10 ppm", "Sovereign Silver спрей: 2 пшика под язык, держать 30-60 сек, проглотить."),
 ]),
 ("ЗАВТРАК - ЧЕРЕЗ 30-40 МИНУТ, ВО ВРЕМЯ ЕДЫ", "#f4e5e9", [
  ("С завтраком", "Лецитин - одна форма", "NOW 1200 мг: 2 капсулы ИЛИ NOW Powder: 1 чайная ложка с горкой."),
  ("С завтраком", "Хлорелла - 3000 мг", "NOW 1000 мг: 3 табл. · 500 мг: 6 табл. · Sun Chlorella 200 мг: 15 табл."),
  ("С завтраком", "Урсофальк / Урсосан", "250 мг: 2 капсулы ИЛИ 500 мг: 1 капсула."),
  ("С завтраком", "Артишок - 1-й приём", "Solgar / Nature’s Way: 2 капсулы. Выберите один бренд."),
  ("С завтраком / натощак", "Ашваганда - 1-й приём", "NOW / Swanson 450 мг: 1 капсула с едой ИЛИ<br>Life Extension 125 мг: 1 капсула натощак."),
  ("С завтраком", "TUDCA - одна форма", "ALLMAX / Nutricost 250 мг: 1 капсула ИЛИ<br>Nutricost 500 мг: 1 капсула (тогда без вечерней)."),
  ("С завтраком", "Масло чёрного тмина - 1-й приём", "Life Extension 500 мг: 1 капсула."),
 ]),
 ("ОБЕД - ВО ВРЕМЯ ЕДЫ", "#e5f0f3", [
  ("С обедом", "Артишок - 2-й приём", "Ещё 1 капсула. Всего 2 + 1 = 3 капсулы в сутки."),
 ]),
 ("ВЫБЕРИТЕ ОДИН ВАРИАНТ: А - ПОЛЫНЬ + ОДИН ОРЕХ; Б - BIORAY; В - NOW COMPLEX", "#ede8f2", [
  ("А: с завтраком", "Полынь «Отварчик пей» - 1-й приём", "200 мг: 1 капсула."),
  ("А: с обедом", "Полынь - 2-й приём", "200 мг: ещё 1 капсула. Всего 400 мг/сут."),
  ("А: с завтраком", "NOW Black Walnut Hulls - 1-й приём", "500 мг: 1 капсула. Или вместо него жидкий орех ниже."),
  ("А: с обедом", "NOW Black Walnut - 2-й приём", "500 мг: ещё 1 капсула. Всего 1000 мг/сут."),
  ("А: время __________", "Nature’s Answer Black Walnut", "Без спирта: 2 мл в сутки. Вместо капсул NOW."),
  ("Б: утром, до обеда и ужина", "BIORAY Artemisia & Clove", "13 капель в воду, 3 раза в день (1,5 мл/сут).<br>Орех уже внутри, отдельно не берут."),
  ("В: за 20-30 мин до обеда", "NOW Green Black Walnut Wormwood", "2 пипетки (1,6 мл) в стакан воды. Вместо отдельных полыни и ореха."),
 ]),
 ("СОРБЕНТ - ОТДЕЛЬНО ОТ ВСЕГО", "#f5ecdb", [
  ("1,5-2 ч от еды и средств", "Один сорбент: Энтеросгель / Полисорб", "Энтеросгель: ½ ст. л., размешать в воде или запить ИЛИ<br>Полисорб: свежая суспензия, порция по массе тела и инструкции."),
 ]),
 ("УЖИН И ВЕЧЕР", "#e4f0e9", [
  ("С ужином / натощак", "Ашваганда - 2-й приём", "Ещё 1 капсула. Всего 2 капсулы в сутки.<br>Life Extension - натощак, остальные - с едой."),
  ("С ужином", "TUDCA - вечерний приём", "Форма 250 мг: 1 капсула. При форме 500 мг эту строку зачеркните."),
  ("Через 30-60 мин после ужина", "Масло чёрного тмина - 2-й приём", "Life Extension 500 мг: ещё 1 капсула. Всего 1000 мг/сут."),
  ("Через 30-60 мин после ужина", "Эспенэль mHerbs - 2-й приём", "2,5 мл. Запить стаканом воды."),
  ("Через 2 часа после ужина", "Сбор №68-а - 2-й приём", "1 ч. л., запить 200-250 мл тёплой воды 40-50 °C.<br>После сбора больше не едим, только вода."),
 ]),
 ("ПОЗДНИЙ ВЕЧЕР - ФЕРМЕНТЫ ЧЕРЕЗ 2 ЧАСА ПОСЛЕ СБОРА (3-4 ЧАСА ПОСЛЕ УЖИНА)", "#f5ecdb", [
  ("Натощак", "Enzymedica Immune Defense", "Extra Strength: 1 капсула (Regular - 2). Вода комнатной t°."),
  ("В то же время", "Enzymedica Candidase", "1 капсула."),
  ("В то же время", "Enzymedica Repair Gold", "1 капсула. После ферментов не едим."),
  ("По желанию, тогда же", "Enzymedica MucoStop", "1 капсула, если есть в вашей схеме."),
  ("За 30-60 мин до сна", "Мелатонин ProBioLab", "0,5 мл (1 мг) под язык. По инструкции не более<br>8 недель подряд, считая подготовку."),
 ]),
 ("ПО ЖЕЛАНИЮ", "#ede8f2", [
  ("С 25-го дня, по желанию", "BIOMEDIS TRINITY", "40 минут в день в удобное время."),
 ]),
 ("ЕЖЕДНЕВНАЯ ОСНОВА", "#e5f0f3", [
  ("В течение дня", "Вода, питание и сон", "Вода не менее 1700 мл небольшими порциями; питание по программе; регулярный сон."),
 ]),
]
triple = {"BIORAY Artemisia & Clove"}
days = "".join(f'<th class="d">ДЕНЬ {i}<div class="dt">дата: __.__</div></th>' for i in range(1,8))
rows = []
for title, color, items in sections:
    rows.append(f'<tr class="sec" style="background:{color}"><td colspan="10">{title}</td></tr>')
    for i,(when, what, how) in enumerate(items):
        cb = '<span class="cb"></span>'*(3 if what in triple else 1)
        cells = "".join(f'<td class="c">{cb}</td>' for _ in range(7))
        rows.append(f'<tr class="r"><td class="w">{when}</td><td class="p">{what}</td><td class="h">{how}</td>{cells}</tr>')
body = "\n".join(rows)
doc = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Активный этап - 51 день. Одностраничный недельный трекер</title>
<style>
@page {{ size: A4 landscape; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; background:#f7f4ef; font-family:"DejaVu Sans", sans-serif; color:#1f2a26; }}
.page {{ width:297mm; height:210mm; padding:3.4mm 4.6mm 1.4mm; display:flex; flex-direction:column; }}
.head {{ background:#214f40; color:#fff; border-radius:3mm; padding:2mm 4mm 1.8mm; display:flex; justify-content:space-between; align-items:center; }}
.head h1 {{ margin:0; font-size:16.5pt; letter-spacing:.3pt; font-weight:bold; }}
.head .sub {{ font-size:7.6pt; color:#d8e6df; margin-top:1.4mm; }}
.wk {{ background:#fff; color:#214f40; border-radius:2mm; padding:2mm 3mm; font-size:8pt; font-weight:bold; line-height:1.6; width:62mm; }}
.note {{ font-size:6.4pt; color:#3d4a45; margin:1.5mm 0 1.2mm; }}
table {{ width:100%; border-collapse:collapse; table-layout:fixed; background:#fff; }}
thead th {{ background:#356b59; color:#fff; font-size:6.6pt; text-align:left; padding:1mm 1.2mm; font-weight:bold; }}
th.d {{ text-align:center; }}
.dt {{ font-size:5pt; font-weight:normal; color:#d8e6df; margin-top:.6mm; }}
tr.sec td {{ font-size:6.5pt; font-weight:bold; color:#214f40; padding:.3mm 1.2mm; letter-spacing:.2pt; }}
tr.r td {{ border-bottom:.25mm solid #e0e8e3; padding:.28mm 1.2mm; vertical-align:top; font-size:5.4pt; line-height:1.17; }}
td.w {{ color:#214f40; font-weight:bold; border-right:.25mm solid #c4d4cb; }}
td.p {{ font-weight:bold; border-right:.25mm solid #c4d4cb; }}
td.h {{ font-weight:bold; color:#2b3531; }}
td.c {{ text-align:center; vertical-align:middle !important; border-left:.25mm solid #c4d4cb; white-space:nowrap; }}
.cb {{ display:inline-block; width:2.5mm; height:2.5mm; border:.3mm solid #214f40; border-radius:.6mm; margin:.25mm .5mm; vertical-align:middle; }}
.foot {{ font-size:5.6pt; color:#3d4a45; margin-top:1.2mm; line-height:1.45; }}
.foot b {{ color:#214f40; }}
.brand {{ font-size:5.8pt; color:#3d4a45; margin-top:.8mm; }}
</style></head><body><div class="page">
<div class="head"><div><h1>АКТИВНЫЙ ЭТАП - ТРЕКЕР НА 51 ДЕНЬ</h1><div class="sub">Недельный лист: 51 день = 7 полных недель + 2 дня. Порции и время приёма - по протоколу программы от 20.11.2026.</div></div>
<div class="wk">Неделя № ______ | Дни ____ - ____<br>Даты: __________ - __________</div></div>
<div class="note">Выберите одну форму в каждой группе, ненужные строки зачеркните. Галочка - приём выполнен. Точное время выбирайте под свой режим, главное - порядок и интервалы.</div>
<table><colgroup><col style="width:12.5%"><col style="width:17%"><col style="width:28.5%">{''.join('<col style="width:6%">' for _ in range(7))}</colgroup>
<thead><tr><th>КОГДА</th><th>ПРЕПАРАТ И ДОЗИРОВКА</th><th>КАК ПРИНИМАТЬ</th>{days}</tr></thead>
<tbody>{body}</tbody></table>
<div class="foot">Распечатайте 8 экземпляров: семь полных недель, на восьмом листе заполните только первые два дня.<br>
<b>Сверено с протоколом 20.11:</b> артишок 2 + 1 капсулы (на этикетке Nature’s Way другая схема); лецитин-порошок - чайная ложка с горкой; масло тмина и Эспенэль вечером - через 30-60 минут после ужина; TUDCA, Урсофальк и артишок можно принимать вместе за завтраком.</div>
<div class="brand">Программа Эсмер | Редакция 09.12.2026 | Актуальная версия протокола 20.11</div>
</div></body></html>'''
open('/tmp/trk/tracker.html','w').write(doc)
