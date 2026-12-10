from pathlib import Path
from html import escape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
root=Path('/Users/gr_jspv/Documents/Антипаразитарная чистка')
for name,file in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+file))
W,H=landscape(A3); green=HexColor('#244d3e'); mid=HexColor('#3d6957'); ink=HexColor('#283f36'); line=HexColor('#c8d8ce')
style=ParagraphStyle('p',fontName='Body',fontSize=9,leading=11,textColor=ink)
bold=ParagraphStyle('b',parent=style,fontName='Bold')
small=ParagraphStyle('s',parent=style,fontSize=8,leading=10)
head=ParagraphStyle('h',parent=bold,textColor=white,fontSize=10)
def P(t,st=style):return Paragraph(escape(t).replace('\n','<br/>'),st)
base=[
('ЗАВТРАК / СОГЛАСОВАННОЕ ВРЕМЯ',None,None),
('С едой','Лецитин: выбрать одну форму','Порошок: 1 ч. л. с горкой ИЛИ NOW 1200 мг: 2 капсулы. Не складывать оба варианта.'),
('По схеме препарата','Артишок','Один вариант: Solgar - 3 капсулы 1 раз/день с едой; Nature’s Way - 2 капсулы 2 раза/день с едой. По инструкциям производителей.'),
('По схеме препарата','Хлорелла','По инструкции выбранной формы: NOW 500 мг - 6 табл./сут.; Sun Chlorella A 200 мг - 10–15 табл./сут. Не увеличивать резко уже переносимую дозу.'),
('По схеме препарата','Ашваганда: первый приём','1 капсула: Life Extension 125 мг ИЛИ NOW 450 мг ИЛИ Swanson 450 мг. Выбирается один согласованный препарат.'),
('Утром','TUDCA: выбрать одну форму','ALLMAX 250 мг: 1 капсула; ИЛИ Nutricost 500 мг: 1 капсула. Вечерний приём только для варианта 250 мг.'),
('В ТЕЧЕНИЕ ДНЯ',None,None),
('По согласованному времени','DAIGO: первое саше','Саше 5 мл. Всего 2 саше (10 мл) в день; курс 3 месяца от начала восстановления.'),
('По согласованному времени','DAIGO: второе саше','Саше 5 мл. Всего 10 мл/сутки; завершение через 3 календарных месяца от начала восстановления.'),
('Если предусмотрен инструкцией','Артишок: повторный приём','Только Nature’s Way: ещё 2 капсулы с едой. Для Solgar по инструкции 3 капсулы однократно - второй приём не нужен.'),
('УЖИН / ВЕЧЕР',None,None),
('По схеме препарата','Ашваганда: второй приём','1 капсула по принятой схеме программы. Пропустить строку, если индивидуальная схема иная.'),
('Вечером','TUDCA: только форма 250 мг','ALLMAX 250 мг: 1 капсула. При форме Nutricost 500 мг вечером не отмечать.'),
('ФЕРМЕНТЫ НА НОЧЬ',None,None),
('Натощак, через 3–4 часа после еды','Immune Defense + Candidase + Repair Gold','По 2 капсулы каждого, вместе: утверждённое уточнение программы. Отметка означает выполнение всех трёх приёмов.'),
('Вместе с остальными ферментами','MucoStop / Муколаза: если включён','2 капсулы. Необязательная позиция. На грибном курсе ферменты продолжаются на ночь весь курс.'),
('ЕЖЕДНЕВНЫЕ ОТМЕТКИ',None,None),
('В течение дня','Вода и самочувствие','Комфортно тёплая вода; объём по индивидуальной схеме. Новые нежелательные реакции записывайте отдельно.'),
('Вечером','Сон и отдых','Отметьте соблюдение своего режима сна и отдыха. Мелатонин в этот трекер не включён.'),
]
def rows(phase):
 r=[('УТРО',None,None)]
 if phase<3:r.append(('Утром','Probielle Bio','1 капсула утром в первый месяц восстановления. Если начали вместе с ивермектином, не прибавлять месяц автоматически: срок определяет назначивший специалист.'))
 if phase>1:r.append(('Утром натощак','Коллаген: с 15-го дня восстановления','С водой: Meiji Premium - 7 г; Shiseido - 6 г; DHC - 6 таблеток. Один вариант по этикетке. Срок курса в эфире отдельно не определён.'))
 r+=base
 if phase>1:
  idx=next(i for i,x in enumerate(r) if x[0]=='ЕЖЕДНЕВНЫЕ ОТМЕТКИ')
  r[idx:idx]=[('ГРИБЫ: ОТМЕЧАТЬ ТОЛЬКО ВЫБРАННЫЕ 2–3 ПОЗИЦИИ',None,None),('Утром или днём','Chaga · Host Defense 500 мг','По этикетке: 2 капсулы 1 раз в день (1000 мг). Базовый курс 1,5 месяца; расширенный - 3 месяца, если согласован.'),('Днём с едой','Turkey Tail · Host Defense 500 мг','По этикетке: 2 капсулы 1 раз в день (1000 мг). Базовый курс 1,5 месяца; расширенный - 3 месяца, если согласован.'),('Только после согласования схемы','Reishi / AHCC: см. памятку','Есть конкретные формы и дозы этикеток, но кратность не определена единообразно программой. Не отмечать до согласования.')]
 return r
pages=[]
for phase,title,sub in [(1,'ВОССТАНОВЛЕНИЕ · НЕДЕЛИ 1–2','Дни 1–14. Коллаген и грибы ещё не отмечаем.'),(2,'ВОССТАНОВЛЕНИЕ · С ТРЕТЬЕЙ НЕДЕЛИ','С дня 15 до окончания первого месяца. Подключаем коллаген и выбранные грибы.'),(3,'ВОССТАНОВЛЕНИЕ · ПРОДОЛЖЕНИЕ','После первого месяца. Probielle завершён, если не назначена иная длительность.')]:pages.append((title,sub,rows(phase)))
notes=[
('Этикетки: источник доз','Артишок: solgarvitamin.ru/product/ekstrakt-iz-listev-artishoka/ и naturesway.com/products/artichoke. Хлорелла: nowfoods.com (Organic Chlorella 500 mg), sunchlorellausa.com (таблетки 200 mg). Turkey Tail и Chaga: этикетки Host Defense по ссылкам каталога. Временной порядок - эфир, дозы этикеток не выдаются за слова эксперта.'),
('Как пользоваться','Впишите даты; отметьте выбранные формы и зачеркните неприменимые варианты. Лист 1 распечатайте дважды; лист 2 - на оставшиеся недели первого месяца; лист 3 - на последующие недели, пока продолжаются выбранные курсы. Зачёркивайте лишние дни и завершённые позиции. Календарный месяц не приравнивается автоматически к четырём неделям.'),
('Начало восстановления','После завершения блока ивермектина, если он включён в вашу схему; без него - после активной фазы. Все дни на этих листах отсчитываются от начала восстановления.'),
('Коллаген: выбрать один вариант','С третьей недели, утром натощак с водой. Meiji Amino Collagen Premium: 7 г порошка содержит 5000 мг коллагена. Shiseido The Collagen: 6 г порошка содержит 5000 мг. DHC Collagen: 6 таблеток содержит 2050 мг. Это порции по этикеткам, а не взаимозаменяемые количества; сверяйте версию упаковки. Не увеличивайте число таблеток для самостоятельного достижения другой дозы.'),
('Грибы: выбрать 2–3 позиции','Предпочтительный календарь октябрьского эфира - вместе с коллагеном после первых двух недель. Turkey Tail Host Defense: 500 мг/капс., днём с едой. Chaga Host Defense: 500 мг/капс., утром или днём. Reishi Nature’s Answer: 1000 мг на 1 мл по этикетке, вечерний вариант. AHCC Kinoko Gold: 500 мг/капс.; приём по инструкции. Turkey Tail и Chaga: на этикетках по 2 капсулы один раз в день. Для Reishi в карточке из каталога - 1 мл трижды в день, а программа относит его к вечеру: единый график не согласован. AHCC: этикетка допускает 2 капсулы до 3 раз в день; кратность для программы должен определить специалист. Не выбирать максимальную дозу самостоятельно.'),
('Длительность грибов и ферментов','В эфире названы базовый грибной курс 1,5 месяца и расширенный 3 месяца; для AHCC - 8–12 недель. Выбор длительности индивидуальный. Ферменты на ночь продолжаются весь грибной курс. Если грибов нет, дату завершения ферментов нужно указать отдельно.'),
('Лецитин и ашваганда','Обе формы лецитина допустимы: порошок или капсулы; выбирайте одну. Порошок и капсулы не объявляются эквивалентными по массе. Ашваганда из каталога: Life Extension 125 мг, NOW 450 мг или Swanson 450 мг в капсуле. У разных экстрактов различается состав; бренд фиксируется до заполнения трекера.'),
('Серебро Sovereign Silver: если включено','В октябрьском эфире допускается продолжение, но не устанавливается обязательность для всех. Используйте инструкцию именно своей формы: спрей или капли. «2 распыления» относится только к спрею; не заменяйте их двумя каплями. Для выбранной схемы есть строка на листе 5.'),
('Индивидуальные назначения','Урсофальк / Урсосан, железо и другие назначенные средства отмечайте на листе 5. Расторопша, калий, электролиты и магний из старого трекера не добавлены автоматически: конкретные продукты и схемы не установлены. Nature’s Way Artichoke уже содержит расторопшу.'),
('Где подтверждено продолжение','Эфир 29.10.2026: фрагмент 31 - «Артишок оставляем… оставляем на длительный прием»; 41 - перечислены артишок и TUDCA среди продолжаемой базы. Фрагменты 77–79 - «на период… 1,5 или 3 месяца грибы… продолжаем ночью употреблять все ферменты». Это подтверждает продолжение, но не универсальное пожизненное назначение.'),
('Основание трекера','Порядок этапов - эфир 29.10.2026; коллаген с третьей недели выбран внутри названного диапазона 3–4 недели. Дозы, не названные в эфире, - протокол, этикетки и утверждённые уточнения программы: ферменты по 2 капсулы; MucoStop необязателен; TUDCA разделена на 250 и 500 мг. Это инструмент отметок по согласованной схеме, не самостоятельное назначение лечения.'),
]
pdf=root/'output/pdf/recovery-tracker-filled.pdf';c=canvas.Canvas(str(pdf),pagesize=(W,H));c.setTitle('Восстановление - недельный трекер');c.setAuthor('Программа восстановления')
def header(title,sub,num):
 c.setFillColor(HexColor('#faf7f2'));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(green);c.roundRect(28,H-113,W-56,85,14,fill=1,stroke=0)
 c.setFillColor(white);c.setFont('Bold',22);c.drawString(48,H-64,title)
 c.setFont('Body',11);c.drawString(48,H-91,sub)
 c.setFillColor(ink);c.setFont('Body',10);c.drawString(30,24,'Восстановление · версия 03.11.2026 · для отметок по согласованной схеме')
 c.drawRightString(W-30,24,f'{num} / 5')
def drawtable(data,widths,top,styles,heights=None):
 t=Table(data,colWidths=widths,rowHeights=heights);t.setStyle(TableStyle(styles));_,h=t.wrap(W-56,H);t.drawOn(c,28,top-h);return top-h
for num,(title,sub,rs) in enumerate(pages,1):
 header(title,sub,num);c.setFont('Body',11);c.setFillColor(ink);c.drawString(30,H-139,'Неделя № ______     Дни восстановления: ______ – ______     Даты: __________________     Имя: __________________')
 widths=[140,236,W-56-140-236-7*62]+[62]*7
 data=[[P('КОГДА',head),P('ПРЕПАРАТ / ДЕЙСТВИЕ',head),P('КАК ОТМЕЧАТЬ',head)]+[P(f'ДЕНЬ {i}\n__.__',head) for i in range(1,8)]]
 heights=[32];sect=[]
 for row in rs:
  if row[1] is None:sect.append(len(data));data.append([P(row[0],bold)]+['']*9);heights.append(17)
  else:data.append([P(row[0],small),P(row[1],bold),P(row[2],small)]+['']*7);heights.append(28 if num==1 else 23)
 st=[('BACKGROUND',(0,0),(-1,0),mid),('BACKGROUND',(0,1),(-1,-1),white),('GRID',(0,0),(-1,-1),.45,line),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7)]
 for k in sect:st += [('SPAN',(0,k),(-1,k)),('BACKGROUND',(0,k),(-1,k),HexColor('#e3eee7'))]
 # Fit row heights to text, preserving comfortable checkboxes.
 for k,d in enumerate(data[1:],1):
  if k not in sect:heights[k]=max(heights[k],max(d[j].wrap(widths[j]-14,999)[1] for j in range(3))+5)
 top=H-154;bottom=drawtable(data,widths,top,st,heights)
 assert bottom>45,(num,bottom)
 y=top-heights[0]
 for k in range(1,len(data)):
  h=heights[k]
  if k not in sect:
   for j in range(7):
    x=28+sum(widths[:3])+62*j+25;c.setStrokeColor(mid);c.roundRect(x,y-h/2-6,12,12,2,fill=0,stroke=1)
  y-=h
 c.showPage()
header('ПАМЯТКА К ТРЕКЕРУ','Варианты препаратов, сроки и правила заполнения',4)
data=[]
for a,b in notes:data.append([P(a,bold),P(b)])
b=drawtable(data,[205,W-56-205],H-135,[('BACKGROUND',(0,0),(-1,-1),white),('BACKGROUND',(0,0),(0,-1),HexColor('#e3eee7')),('GRID',(0,0),(-1,-1),.5,line),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12)])
assert b>45,b;c.showPage()
header('ИНДИВИДУАЛЬНАЯ СХЕМА И ПРОЦЕДУРЫ','Заполняется по согласованным назначениям; не переносите сюда дозы другой участницы',5)
data=[[P(t,head) for t in ['Препарат / форма','Разовая доза и единицы','Время / кратность','Начало и окончание']]]
for vals in [('Sovereign Silver','2 распыления - только спрей','Утром, если включён','Для капель график не установлен'),('Урсофальк / Урсосан','Только по назначению врача','По назначению','Эфир требует индивидуальный подбор'),('Ферменты без грибов','По утверждённой схеме программы','На ночь','Срок без грибов не установлен'),('Reishi / AHCC','Этикетки: см. памятку','Не назначать кратность самостоятельно','До включения согласовать график')]:
 data.append([P(v) for v in vals])
b=drawtable(data,[300,260,260,W-56-820],H-140,[('BACKGROUND',(0,0),(-1,0),mid),('BACKGROUND',(0,1),(-1,-1),white),('GRID',(0,0),(-1,-1),.5,line),('VALIGN',(0,0),(-1,-1),'MIDDLE')],[32]+[35]*4)
c.setFont('Bold',16);c.setFillColor(green);c.drawString(30,b-35,'ЖУРНАЛ ИНФУЗИЙ')
p=P('В октябрьском эфире: базовый курс 10 процедур, расширенный 20. В нём названы разные варианты графика. Здесь отмечается только назначенный медицинским специалистом курс; состав смеси и интервалы не задаются этим трекером. Не проводить параллельно активной фазе чистки.',style);_,h=p.wrap(W-60,100);p.drawOn(c,30,b-52-h)
data=[[P(t,head) for t in ['№','Дата','Назначенная процедура','Выполнено / заметки']]]
for i in range(1,21):data.append([P(str(i)),P('________________'),P('__________________________________________________'),P('___________________________________')])
b=drawtable(data,[40,160,510,W-56-710],b-66-h,[('BACKGROUND',(0,0),(-1,0),mid),('BACKGROUND',(0,1),(-1,-1),white),('GRID',(0,0),(-1,-1),.5,line),('VALIGN',(0,0),(-1,-1),'MIDDLE')],[25]+[18]*20)
assert b>42,b;c.save()
# Standalone browser tracker with persistence, same rows and notes.
css='body{font:14px Arial;background:#faf7f2;color:#283f36;margin:24px}section{margin:0 auto 36px;max-width:1500px}header{background:#244d3e;color:white;padding:24px;border-radius:16px}h1{margin:0 0 10px;font-size:28px}table{border-collapse:collapse;width:100%;background:white;margin-top:18px}td,th{border:1px solid #cad9d0;padding:9px;line-height:1.4}th{background:#3d6957;color:white}td:nth-child(2){font-weight:bold}input[type=checkbox]{width:20px;height:20px;accent-color:#244d3e}.section{background:#e3eee7;font-weight:bold}.box{text-align:center}small{display:block;margin:14px 0}button{padding:10px;margin:8px;border:0;background:#244d3e;color:white;border-radius:5px}.notes{padding:15px;background:white;border-bottom:1px solid #cad9d0}[contenteditable]{min-width:60px}@media print{@page{size:A3 landscape;margin:10mm}body{margin:0;font-size:11px}section{break-after:page}.toolbar{display:none}td,th{padding:6px}h1{font-size:24px}}'
html='<!doctype html><html lang="ru"><meta charset="utf-8"><title>Трекер восстановления</title><style>'+css+'</style><div class="toolbar"><button onclick="print()">Печать</button><span>Отметки сохраняются в этом браузере. Для следующей недели используйте новую распечатку.</span></div>'
for num,(title,sub,rs) in enumerate(pages,1):
 html+='<section><header><h1>'+escape(title)+'</h1>'+escape(sub)+'</header><p contenteditable="true" data-save="meta'+str(num)+'">Неделя № ____ · Даты: __________ · Имя: __________</p><table><tr><th>Когда</th><th>Препарат / действие</th><th>Как отмечать</th>'+''.join('<th>День '+str(j)+'</th>' for j in range(1,8))+'</tr>'
 for k,r in enumerate(rs):
  if r[1] is None:html+='<tr class="section"><td colspan="10">'+escape(r[0])+'</td></tr>'
  else:html+='<tr>'+''.join('<td>'+escape(t)+'</td>' for t in r)+''.join(f'<td class="box"><input type="checkbox" data-save="p{num}r{k}d{j}" aria-label="День {j}: {escape(r[1])}"></td>' for j in range(1,8))+'</tr>'
 html+='</table><small>Отмечайте только включённые в вашу схему позиции. Дозы и даты завершения - по памятке и индивидуальной схеме.</small></section>'
html+='<section><header><h1>Памятка к трекеру</h1></header>'+''.join('<div class="notes"><b>'+escape(a)+'</b><p>'+escape(b)+'</p></div>' for a,b in notes)+'</section>'
html+='<section><header><h1>Индивидуальная схема и журнал процедур</h1></header><p contenteditable="true" data-save="individual">Индивидуальные назначения переносятся из врачебной схемы. Для серебра «2 распыления» применимо только к спрею. Для капель, Reishi и AHCC график требует согласования; самостоятельно дозы не дописывать.</p><table><tr><th>№</th><th>Дата</th><th>Назначенная процедура</th><th>Выполнено / заметки</th></tr>'+''.join(f'<tr><td>{i}</td>'+''.join(f'<td contenteditable="true" data-save="proc{i}-{j}">________________</td>' for j in range(3))+'</tr>' for i in range(1,21))+'</table></section>'
html+='''<script>document.querySelectorAll('[data-save]').forEach(el=>{let k='recovery20261103-'+el.dataset.save;try{let v=localStorage.getItem(k);if(v!==null){if(el.type==='checkbox')el.checked=v==='1';else el.textContent=v}}catch(e){}el.addEventListener(el.type==='checkbox'?'change':'input',()=>{try{localStorage.setItem(k,el.type==='checkbox'?(el.checked?'1':'0'):el.textContent)}catch(e){}})});</script></html>'''
(root/'recovery-tracker/recovery-tracker-filled.html').write_text(html)
print(pdf);print('PDF 5 pages; browser checkboxes',html.count('type="checkbox"'))
