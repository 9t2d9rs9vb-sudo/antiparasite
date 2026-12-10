"""Restyle the published cohort tracker; preserve provenance and unresolved individual choices."""
from pathlib import Path
from html import escape
import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle

ROOT = Path('/Users/gr_jspv/Documents/Антипаразитарная чистка')
OUT = ROOT / 'output/pdf/Восстановление - рабочий трекер после сверки 15.11.2026.pdf'
AUDIT = ROOT / 'audit/recovery-check-2026-11-15'
W, H = landscape(A4)
M = 22
CW = W - 2 * M
FOREST = '#214f40'
MID = '#386b59'
INK = '#293f36'
LINE = '#c9d8d0'
PAPER = '#faf7f2'
TINTS = ['#e4efe8', '#e4edf1', '#ece7f0', '#f2eadb']

for name, file in [('Text', 'Arial.ttf'), ('Bold', 'Arial Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, '/System/Library/Fonts/Supplemental/' + file))
pdfmetrics.registerFontFamily('Text', normal='Text', bold='Bold', italic='Text', boldItalic='Bold')

STYLES = {
    'body': ParagraphStyle('body', fontName='Text', fontSize=9.1, leading=12.0, textColor=HexColor(INK)),
    'small': ParagraphStyle('small', fontName='Text', fontSize=8.0, leading=10.0, textColor=HexColor(INK)),
    'tiny': ParagraphStyle('tiny', fontName='Text', fontSize=7.1, leading=9.0, textColor=HexColor(INK)),
    'row': ParagraphStyle('row', fontName='Text', fontSize=8.15, leading=10.1, textColor=HexColor(INK)),
    'bold': ParagraphStyle('bold', fontName='Bold', fontSize=8.4, leading=10.3, textColor=HexColor(INK)),
    'label': ParagraphStyle('label', fontName='Bold', fontSize=10.2, leading=12.5, textColor=HexColor(FOREST)),
    'head': ParagraphStyle('head', fontName='Bold', fontSize=8.0, leading=10.2, textColor=white),
    'day': ParagraphStyle('day', fontName='Bold', fontSize=7.4, leading=10.7, textColor=white, alignment=1),
}

LAYOUT = []
CHECKS = []
c = canvas.Canvas(str(OUT), pagesize=(W, H))
c.setTitle('Восстановление - трекер и памятка для второго потока')
c.setAuthor('Материалы второго потока - сводная памятка')
c.setSubject('Опубликованный трекер от 04.11.2026 и уточнения чата по 13.11.2026')


def p(text, style='body', rich=False):
    content = text if rich else escape(text).replace('\n', '<br/>')
    return Paragraph(content, STYLES[style])


def para(text, x, top, width, style='body', rich=False):
    q = p(text, style, rich)
    _, height = q.wrap(width, 1000)
    q.drawOn(c, x, top - height)
    LAYOUT.append(dict(page=c.getPageNumber(), kind='paragraph', top=round(top, 2), bottom=round(top-height, 2)))
    assert top - height >= 18, (c.getPageNumber(), text[:70], top - height)
    return top - height


def header(title, subtitle, page, tracking=False):
    c.setFillColor(HexColor(PAPER))
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(HexColor(FOREST))
    c.roundRect(M, H-88, CW, 66, 12, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont('Bold', 19 if tracking else 20)
    c.drawString(M+15, H-50, title)
    c.setFont('Text', 9.1)
    c.drawString(M+15, H-71, subtitle)
    if tracking:
        x = W-M-202
        c.setFillColor(white)
        c.roundRect(x, H-77, 188, 44, 7, stroke=0, fill=1)
        c.setFillColor(HexColor(FOREST))
        c.setFont('Bold', 8.3)
        c.drawString(x+10, H-50, 'Неделя № ______')
        c.drawString(x+10, H-66, 'Дни восстановления: ____ - ____')
    c.setFillColor(HexColor(INK))
    c.setFont('Text', 7)
    c.drawString(M, 14, 'Второй поток | Рабочая редакция 15.11.2026 | Отмечайте только согласованные для вас позиции')
    c.drawRightString(W-M, 14, f'{page} / 4')


def table(data, widths, top, heights=None, extra=None, min_bottom=26):
    t = Table(data, colWidths=widths, rowHeights=heights)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), white),
        ('GRID', (0, 0), (-1, -1), .4, HexColor(LINE)),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ] + (extra or [])))
    _, height = t.wrap(CW, 1000)
    bottom = top-height
    assert bottom >= min_bottom, (c.getPageNumber(), 'table overflow', bottom)
    t.drawOn(c, M, bottom)
    LAYOUT.append(dict(page=c.getPageNumber(), kind='table', top=round(top,2), bottom=round(bottom,2), rows=len(data)))
    return bottom


def note(title, text, x, top, width, fill=TINTS[0], style='small'):
    title_p = p(title, 'label')
    text_p = p(text, style)
    _, th = title_p.wrap(width-24, 1000)
    _, bh = text_p.wrap(width-24, 1000)
    height = th+bh+29
    c.setFillColor(HexColor(fill))
    c.roundRect(x, top-height, width, height, 8, fill=1, stroke=0)
    title_p.drawOn(c, x+12, top-11-th)
    text_p.drawOn(c, x+12, top-17-th-bh)
    assert top-height >= 25, (c.getPageNumber(), title, top-height)
    return top-height


def ref(message_id, label):
    return f'<link href="https://t.me/c/3932056904/{message_id}" color="{MID}"><u>{escape(label)}</u></link>'


def weekly_table(groups, top):
    widths = [106, 160, CW-106-160-7*36] + [36]*7
    data = [[p('КОГДА / УСЛОВИЕ', 'head'), p('ПРЕПАРАТ', 'head'), p('ОДИН ПРИЁМ', 'head')]
            + [p('ДЕНЬ __\n__.__', 'day') for _ in range(7)]]
    heights = [31]
    section_rows = []
    check_rows = []
    for gi, (title, entries) in enumerate(groups):
        section_rows.append((len(data), gi))
        data.append([p(title, 'bold')]+['']*9)
        heights.append(17)
        for key, when, name, dose in entries:
            cells = [p(when, 'row'), p(name, 'bold'), p(dose, 'row')]+['']*7
            height = max(20, max(cells[i].wrap(widths[i]-14, 1000)[1] for i in range(3))+7)
            check_rows.append((len(data), key))
            data.append(cells)
            heights.append(height)
    extra = [('BACKGROUND', (0, 0), (-1, 0), HexColor(MID)),
             ('TOPPADDING', (0, 0), (-1, -1), 3),
             ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
             ('LEFTPADDING', (3, 0), (-1, 0), 1),
             ('RIGHTPADDING', (3, 0), (-1, 0), 1)]
    for row, group in section_rows:
        extra.extend([('SPAN', (0, row), (-1, row)),
                      ('BACKGROUND', (0, row), (-1, row), HexColor(TINTS[group % len(TINTS)]))])
    bottom = table(data, widths, top, heights, extra)
    c.setStrokeColor(HexColor('#477a63'))
    c.setLineWidth(.8)
    for row, key in check_rows:
        cy = top - sum(heights[:row]) - heights[row]/2
        for day in range(7):
            x = M+sum(widths[:3])+36*(day+.5)
            c.roundRect(x-4, cy-4, 8, 8, 1.0, fill=0, stroke=1)
            CHECKS.append(dict(page=c.getPageNumber(), row=key, day_column=day+1))
    return bottom


base_groups = [
    ('УТРО - НАТОЩАК: СТРОКА ТОЛЬКО ДЛЯ LIFE EXTENSION 125 МГ', [
        ('ashwagandha-am', 'До завтрака', 'Ашваганда Life Extension 125 мг', '1 капсула. Для других форм режим отдельно - см. лист 3.'),
    ]),
    ('ЗАВТРАК - ВО ВРЕМЯ ЕДЫ', [
        ('probielle', 'Дни 1-30', 'Probielle Bio', '1 капсула. Если начали раньше, общий срок согласуйте отдельно.'),
        ('daigo', 'Курс 3 месяца', 'DAIGO', '10 мл: 1 саше по 10 мл ИЛИ 2 саше по 5 мл.'),
        ('lecithin', 'Один вариант', 'Лецитин', 'Только капсулы NOW 1200 мг: 2 капсулы. Порошок отдельно пересчитывают по его этикетке.'),
        ('artichoke-am', 'Согласованный курс', 'Артишок', 'По этикетке: Solgar RU - 3 капсулы; ИЛИ Nature’s Way - 2 капсулы.'),
        ('tudca-am', 'Согласованный курс', 'TUDCA', 'ALLMAX 250 мг - 1 капсула; ИЛИ Nutricost 500 мг - 1 капсула.'),
        ('chlorella', 'Согласованный курс', 'Хлорелла', '3 г, если уже переносите: NOW 1000 мг - 3 табл.; NOW/Sun 500 мг - 6; Sun A 200 мг - 15.'),
    ]),
    ('ОБЕД - ВО ВРЕМЯ ЕДЫ', [
        ('artichoke-lunch', 'Только этот бренд', 'Артишок Nature’s Way', '2 капсулы. Для Solgar в этой версии обеденного приёма нет.'),
    ]),
    ('ПЕРЕД УЖИНОМ / С УЖИНОМ - СМОТРИТЕ УСЛОВИЕ В СТРОКЕ', [
        ('ashwagandha-pm', 'Натощак\nПеред ужином', 'Ашваганда Life Extension 125 мг', '1 капсула. Это строка только для указанной формы.'),
        ('tudca-pm', 'С едой\n250 мг', 'TUDCA 250 мг', '1 капсула. При форме 500 мг вечернего приёма в трекере нет.'),
    ]),
    ('ВЕЧЕР - НАТОЩАК, ЧЕРЕЗ 3-4 ЧАСА ПОСЛЕ ПОСЛЕДНЕЙ ЕДЫ', [
        ('immune', 'Ваша схема', 'Enzymedica Immune Defense', '1 капсула.'),
        ('candidase', 'Ваша схема', 'Enzymedica Candidase', '1 капсула.'),
        ('repair', 'Ваша схема', 'Enzymedica Repair Gold', '1 капсула.'),
        ('mucostop', 'Если уже включён', 'Enzymedica MucoStop', '1 капсула. Необязательное дополнение.'),
    ]),
]

header('ВОССТАНОВЛЕНИЕ - ТРЕКЕР', 'Основной лист | Одна клетка - один приём', 1, True)
y = para('Рабочая форма к согласованной личной схеме. Срок базы и необходимость докупки нужно определить отдельно. '
         'Здесь нет автоматической отмены при окончании банки. Коллаген и грибы - на листе 2.',
         M, H-99, CW, 'small')-8
y = weekly_table(base_groups, y)
y = para('На первые 30 дней: 5 копий листа (1-7, 8-14, 15-21, 22-28 и 29-30). На последней копии зачеркните 5 лишних столбцов.',
         M, y-7, CW, 'tiny')-3
y = para('Дозы зависят от формы. Ашваганда здесь только Life Extension 125 мг; другие формы - по своему режиму. Это не назначение всем участницам.', M, y, CW, 'tiny')
c.showPage()


extra_groups = [
    ('УТРО - НАТОЩАК, С ВОДОЙ', [
        ('collagen', 'С дня 15', 'Коллаген - один вариант', 'Meiji Premium: 7 г порошка = 5 г коллагена; ИЛИ Shiseido: 6 г = 5 г; ИЛИ DHC: 6 табл. = 2,05 г. Порции не равны.'),
        ('ahcc', 'Если выбран', 'AHCC Kinoko Gold 500 мг', '2 капсулы по 500 мг до завтрака.'),
    ]),
    ('ГРИБНОЙ БЛОК - ОТМЕЧАЙТЕ ТОЛЬКО СОГЛАСОВАННЫЕ ПОЗИЦИИ', [
        ('chaga', 'Завтрак\nС едой', 'Chaga - Host Defense', '2 капсулы по 500 мг.'),
        ('reishi-am', 'Между завтраком\nи обедом', 'Reishi - Nature’s Answer', '1 мл с водой, отдельно от еды.'),
        ('turkey', 'Обед\nС едой', 'Turkey Tail - Host Defense', '2 капсулы по 500 мг.'),
        ('reishi-day', 'Между обедом\nи ужином', 'Reishi - Nature’s Answer', '1 мл с водой, отдельно от еды.'),
        ('reishi-pm', 'Вечер\nОтдельно от еды', 'Reishi - Nature’s Answer', '1 мл с водой.'),
    ]),
]

header('С 15-ГО ДНЯ ВОССТАНОВЛЕНИЯ', 'Дополнительный лист | Коллаген и выбранный грибной блок', 2)
y = para('Впишите дни восстановления и даты над клетками. Незадействованные строки зачеркните. '
         'Все четыре грибные позиции покупать и принимать одновременно не требуется; состав блока выбирается индивидуально.',
         M, H-101, CW, 'body')-10
y = weekly_table(extra_groups, y)
y -= 12
half = (CW-12)/2
left_bottom = note('РЕЙШИ: ВАЖНА ИМЕННО ФОРМА',
    'Три приёма по 1 мл взяты из инструкции Nature’s Answer и трекера потока. PDF, стр. 34, указывает только вечер. '
    'В рабочем листе сохранён режим конкретной формы; его применимость подтверждается отдельно. '
    'Отмеряйте миллилитры; 1 мл не равен полной пипетке. Для капсул KIKI этот режим не подходит.', M, y, half, TINTS[0])
right_bottom = note('СРОК СЧИТАЕМ ОТ СВОЕГО СТАРТА',
    'Старт с дня 15 - из поста потока 04.11, не из нового PDF. Коллаген - 3 месяца от старта по потоку. Грибной курс: 1,5 или 3 месяца; '
    'для AHCC - 8-12 недель. Начало с 15-го дня не означает завершение всего курса на 30-й день восстановления.',
    M+half+12, y, half, TINTS[3])
y = min(left_bottom, right_bottom)-10
y = para('Для дней 15-30 понадобятся 3 копии этого листа: 15-21, 22-28 и 29-30. '
         'Для более длинного согласованного курса используйте следующие копии с новыми датами.', M, y, CW, 'small')-5
y = para('При онкологическом анамнезе грибные добавки и другие новые средства согласовываются с лечащим онкологом. '
         'Ответ, данный одной участнице, не устанавливает безопасность любого гриба для всех.', M, y, CW, 'small')
c.showPage()


header('КАК ПРОХОДИТЬ ВОССТАНОВЛЕНИЕ', 'Понятная памятка к трекеру | У каждой участницы своя дата старта', 3)
third = (CW-20)/3
y = H-101
bottoms = []
for idx, (title, text, tint) in enumerate([
    ('ДЕНЬ 1', 'После завершения своей активной фазы. Если врач назначил отдельный блок ивермектина, '
     'в опубликованной схеме восстановление отсчитывается после него.', TINTS[0]),
    ('ДЕНЬ 15', 'В опубликованном трекере с этого дня подключаются коллаген и выбранный грибной блок. '
     'Первые 14 дней эти строки не отмечаем.', TINTS[1]),
    ('ПОСЛЕ ДНЯ 30', 'Месячная таблица заканчивается, но более длинные курсы продолжаются по своему сроку. '
     'Упаковка и страница трекера не определяют дату отмены.', TINTS[3]),
]):
    bottoms.append(note(title, text, M+idx*(third+10), y, third, tint))
y = min(bottoms)-13
y = para('ПРОДОЛЖИТЕЛЬНОСТЬ ПО ОПУБЛИКОВАННОЙ СХЕМЕ', M, y, CW, 'label')-6
course_rows = [
    ('Probielle Bio', 'Первый месяц восстановления, дни 1-30. При более раннем старте не начинайте новый месяц автоматически.'),
    ('DAIGO', '3 месяца. В трекере потока - 10 мл в сутки. Для замены требуется её собственная дозировка.'),
    ('Коллаген / грибы', 'Коллаген - 3 месяца; грибы - 1,5 или 3 месяца от их старта; AHCC - 8-12 недель.'),
    ('Ночные Enzymedica', 'В потоке подтверждено продолжение по 1 капсуле каждого выбранного средства вечером натощак, весь грибной курс. '
     'Правило «без докупки» к ним не относится: запас считают до конца согласованного курса. '
     'Если грибного блока нет, срок согласуют отдельно.'),
    ('База и ашваганда', 'PDF сохраняет базу на восстановлении; поток 04.11 ограничивал четыре позиции остатком. '
     'Срок и закупку не выводим из банки. Life Extension 125 мг: по 1 капсуле дважды натощак; NOW/Swanson - отдельные инструкции.'),
]
data = [[p('ПОЗИЦИЯ', 'head'), p('КАК СЧИТАТЬ', 'head')]]+[[p(a, 'bold'), p(b, 'small')] for a,b in course_rows]
y = table(data, [170, CW-170], y, extra=[('BACKGROUND',(0,0),(-1,0),HexColor(MID))])-12
half = (CW-12)/2
bl = note('ПИТАНИЕ И ВАШ РЕЖИМ',
    'Рацион расширяем постепенно: привычные источники белка, овощи, зелень, крупы. Животные продукты возвращаются, '
    'если вы их ели раньше; веганский рацион тоже возможен, с вниманием к белку и B12. Фрукты и ферментированные овощи '
    'вводят небольшими порциями по переносимости.\n'
    'Не нужно голодать или вводить третий приём пищи только ради таблицы. При двух приёмах пищи в чате разрешали '
    'перенести обеденный артишок к ужину; остальное расписание согласуйте под свой режим.\n'
    'Правила потока сохраняют отказ от алкоголя и акцент на простой полноценной еде.', M, y, half, TINTS[0], 'small')
br = note('ЧТО РЕШАЕТСЯ ИНДИВИДУАЛЬНО',
    'Урсосан, Урсофальк, Урдокса (УДХК) - по назначению врача. В чате и эфире есть разночтения; общей отмены или '
    'продления из них не выводим. УДХК и TUDCA - разные позиции.\n'
    'Мелатонин есть в базе PDF; общий срок в чате неоднозначен. Папаин на стр. 31 - дополнительная опция без дозы. '
    'Магний, калий, электролиты, железо и B12 - индивидуально; железо только при подтверждённом дефиците.\n'
    'Капельницы, пептиды и гормональные препараты - отдельный медицинский вопрос. Составы, дозы и домашние инъекции '
    'эта памятка не назначает.', M+half+12, y, half, TINTS[3], 'small')
y = min(bl,br)-8
y = para('Покажите врачу весь список средств, особенно при беременности, болезнях печени, желчного пузыря, щитовидной железы, '
         'онкоанамнезе или постоянном приёме лекарств. Обсуждения чата не заменяют проверку противопоказаний и взаимодействий.',
         M, y, CW, 'tiny')
c.showPage()


header('ЗАМЕНЫ И УТОЧНЕНИЯ ПОТОКА', 'Что нашлось в ранних обсуждениях и последующих исправлениях', 4)
y = H-101
replacement_rows = [
    ('DAIGO / LACTIS', 'LACTIS B&S обсуждали как близкую по типу альтернативу. Это не основание переносить на него '
     '10 мл DAIGO или считать эффект одинаковым.', ref(635,'05.09')+'; '+ref(2299,'09.11')),
    ('Другие пробиотики', 'LactoBif 65, Seed и Probulin обсуждались отдельно. Живые бактерии и метабиотик - разные категории. '
     'Не заменяйте сразу оба блока одним средством и не складывайте все варианты.',
     ref(1252,'17.09')+'; '+ref(2302,'09.11')+'; '+ref(2352,'11.11')),
    ('Коллаген', 'Кроме японских вариантов, рассматривали CollagenUP и Needed. Порции у них разные. На присланной '
     'банке Needed указано 15 г на мерную ложку; цифры Meiji или Shiseido на неё не переносятся.',
     ref(1251,'17.09')+'; '+ref(2339,'фото')+'; '+ref(2354,'11.11')),
    ('Рейши / чага', 'В чате были KIKI Health Reishi в капсулах, Vegavero Chaga и жидкая чага. '
     'Для них не подходят автоматически ни 1 мл Nature’s Answer, ни 2 капсулы Host Defense. '
     'Порошок гриба и экстракт не считаем равными.', ref(1498,'23.09')+'; '+ref(1809,'04.10')+'; '+ref(1829,'05.10')),
    ('AHCC', 'Kinoko Gold 500 мг, Platinum 750 мг и Papion 500 мг - разные формы. '
     'Обычный экстракт шиитаке не является AHCC. Пересчёт выполняется для конкретной упаковки.',
     ref(1608,'25.09')+'; '+ref(1810,'04.10')),
    ('Ферменты с едой', 'Digestive Enzymes / Nutricost и похожие пищеварительные смеси обсуждались отдельно. '
     'Они не являются автоматической заменой ночного блока Enzymedica и не требуют обязательной докупки всем.',
     ref(2299,'09.11')+'; '+ref(2319,'10.11')),
]
data = [[p('ВОПРОС', 'head'), p('КАК НЕ ПЕРЕПУТАТЬ', 'head'), p('СООБЩЕНИЯ ЧАТА', 'head')]]
for a,b,d in replacement_rows:
    data.append([p(a,'bold'),p(b,'small'),p(d,'small',True)])
y = table(data, [116, CW-116-119, 119], y,
          extra=[('BACKGROUND',(0,0),(-1,0),HexColor(MID))])-12
half=(CW-12)/2
bl = note('ФЕРМЕНТЫ: ОТМЕНУ ИСПРАВИЛИ',
    '13 ноября сначала прозвучала отмена ферментов после активной фазы. Затем куратор исправила ответ: '
    'Enzymedica на восстановлении продолжаются, по 1 капсуле вечером натощак; отмена относилась к переходу на ивермектин. '
    'Сопутствующие средства при назначенном ивермектине определяет врач.', M,y,half,TINTS[0])
br = note('БАЗА: НЕТ ЕДИНОГО ПРАВИЛА ОТМЕНЫ',
    'В чате 04.11 и 11.11 четыре позиции базы оставляли из остатка, без обязательной докупки. Новый PDF, стр. 5, 7 и 30-31, '
    'описывает длительное продолжение. Нужно подтвердить срок для редакции потока. Серебро в PDF присутствует, '
    'но в общий лист приёма внутрь не добавлено: подтверждения безопасности и эффективности нет (NCCIH).',
    M+half+12,y,half,TINTS[3])
y = min(bl,br)-9
source_text = ('Основа: '+ref(2234,'опубликованный трекер 04.11')+'. Исправления: '+ref(2338,'остатки базы 11.11')+', '
               +ref(2415,'ферменты 13.11')+'. Новые добавки: '+ref(2407,'ответ 13.11')+'. '
               'Питание / режим: '+ref(2282,'09.11')+', '+ref(2065,'два приёма пищи')+'.')
y = para(source_text, M,y,CW,'tiny',True)-4
y = para('Повторно прочитана история чата: 2194 сообщения; новых сообщений и изменений текста к 15.11 не найдено. '
         'Дополнительно изучены все 48 страниц Antiage протокол-3.pdf и инструкции указанных форм. '
         'Индивидуальные ответы не считаются общими назначениями.',M,y,CW,'tiny')-4
y = para('Сверка форм: <link href="https://solgarvitamin.ru/product/ekstrakt-iz-listev-artishoka/" color="'+MID+'"><u>Solgar</u></link>, '
         '<link href="https://naturesway.com/products/artichoke" color="'+MID+'"><u>Nature’s Way</u></link>, '
         '<link href="https://retail.qualityoflife.net/products/ahcc-kinoko-gold-500-mg" color="'+MID+'"><u>AHCC Gold</u></link>. '
         'В этой версии Solgar указан по этикетке: 3 капсулы за один приём; прежние 2+1 - вариант потока, не текст инструкции. '
         '<link href="https://www.nccih.nih.gov/health/using-dietary-supplements-wisely" color="'+MID+'"><u>О взаимодействиях БАДов</u></link>; <link href="https://www.nccih.nih.gov/health/colloidal-silver-what-you-need-to-know" color="'+MID+'"><u>NCCIH о серебре</u></link>.',
         M,y,CW,'tiny',True)
y = para('Перед косметологическими и стоматологическими процедурами сообщайте обо всех принимаемых средствах: '
         'переход к восстановлению сам по себе не означает отмену Enzymedica. В чате это обсуждали '
         +ref(1969,'19 октября')+'.', M,y-7,CW,'tiny',True)
c.showPage()
c.save()

(AUDIT/'layout.json').write_text(json.dumps(dict(pages=4, layout=LAYOUT,
    checkboxes=len(CHECKS), checkboxes_by_page={str(page):sum(x['page']==page for x in CHECKS) for page in (1,2)}),
    ensure_ascii=False,indent=2))
print(OUT)
print(json.dumps(dict(pages=4, checkboxes=len(CHECKS), min_bottom=min(x['bottom'] for x in LAYOUT)),ensure_ascii=False))
