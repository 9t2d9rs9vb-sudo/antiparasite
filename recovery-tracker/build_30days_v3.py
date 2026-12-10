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

ROOT=Path('/Users/gr_jspv/Documents/Антипаразитарная чистка')
OUT=ROOT/'output/pdf/recovery-tracker-30-days-v3.pdf'
HTML=ROOT/'recovery-tracker/recovery-tracker-30-days-v3.html'
for font,file in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(font,'/System/Library/Fonts/Supplemental/'+file))
W,H=landscape(A4);M=24;CW=W-2*M
forest='#244d3e';ink='#293e35';line='#cbd8d0';paper='#faf7f2'
styles={
 'body':ParagraphStyle('body',fontName='Body',fontSize=10,leading=13,textColor=HexColor(ink)),
 'small':ParagraphStyle('small',fontName='Body',fontSize=8.3,leading=10.3,textColor=HexColor(ink)),
 'bold':ParagraphStyle('bold',fontName='Bold',fontSize=9,leading=11,textColor=HexColor(ink)),
 'head':ParagraphStyle('head',fontName='Bold',fontSize=9,leading=11,textColor=white),
 'day':ParagraphStyle('day',fontName='Bold',fontSize=8,leading=10,textColor=white,alignment=1),
}
def p(t,sty='body'):return Paragraph(escape(t).replace('\n','<br/>'),styles[sty])
def rich(t,sty='body'):return Paragraph(t,styles[sty])

guide=[
('Начало восстановления','День 1 - после активной фазы; если предусмотрен отдельный блок ивермектина - после его завершения. Впишите дату начала. Этот трекер рассчитан на первые 30 дней восстановления.'),
('Отметки и выбор','Одна галочка = все указанные приёмы этого препарата за день выполнены. Выберите одну форму каждого средства. Необязательные позиции, которые не продолжаете, зачеркните. Коллаген и выбранные 2-3 позиции грибного блока начинаются с дня 15.'),
('Сроки ферментов','По 1 капсуле каждого включённого ферментного препарата вечером натощак, через 3-4 часа после еды. Продолжаем весь курс фунготерапии. Не прекращаем автоматически на 30-м дне или после окончания упаковки. MucoStop - необязательное дополнение.'),
('Запас и продолжение','Для первых 30 дней восстановления первоначального запаса ферментов достаточно при приёме по 1 капсуле каждого в сутки на активной фазе. Более длительный курс требует отдельного расчёта. На странице 2 показаны остатки; окончание листа не означает окончание всех курсов.'),
]
core=[
('Probielle Bio','1 капсула утром с завтраком. Курс - 30 дней от первого приёма. Если начали во время блока ивермектина, учитывайте уже пройденные дни; второй курс автоматически не начинайте.'),
('DAIGO','С завтраком: всего 10 мл в сутки. Выберите 1 саше по 10 мл ИЛИ 2 саше по 5 мл. Курс программы - 3 месяца; этот лист охватывает первые 30 дней, на которые рассчитана первоначальная закупка.'),
('Лецитин · из базы','С завтраком: 1 чайная ложка порошка с горкой ИЛИ 2 капсулы NOW по 1200 мг. Выберите одну форму; вместе их не принимайте.'),
('Коллаген · с дня 15','Утром натощак, с водой. Одна выбранная форма: Meiji Premium - 7 г порошка; Shiseido - 6 г порошка; DHC - 6 таблеток в сутки. Курс - 3 месяца от начала приёма, не только до дня 30.'),
]
optional=[
('Необязательное продолжение базы','TUDCA, артишок, ашваганда и хлорелла: продолжайте уже используемые позиции, если решили их оставить и они есть в запасе. Этот блок не требует добавлять все средства или покупать новые упаковки для заполнения трекера.'),
('TUDCA · один вариант','ALLMAX 250 мг: 1 капсула с завтраком + 1 капсула с ужином. ИЛИ Nutricost 500 мг: 1 капсула только с завтраком. Не складывайте варианты.'),
('Ашваганда','По 1 капсуле утром до завтрака и вечером до ужина, натощак. Используйте уже выбранный препарат; не заменяйте его другим брендом с иной концентрацией.'),
('Артишок','Nature’s Way: по 2 капсулы с завтраком и обедом. Для Solgar единая доза пока не подтверждена; эту строку нельзя использовать как новую схему для Solgar.'),
('Хлорелла','С завтраком, в переносимой поддерживающей дозе, на которой завершили активную фазу. Не повышайте её ради трекера. Общая фиксированная доза для всех пока не подтверждена.'),
]
stock=[('Immune Defense','90 капсул','39','30','9'),('Candidase','2 × 42 = 84','33','30','3'),('Repair Gold','120 капсул','69','30','39'),('MucoStop, если включён','2 × 48 = 96','45','30','15')]
# A daily check records all agreed intakes, not an extra dose.
rows=[
('section','ОСНОВНОЙ БЛОК ПРОГРАММЫ',None,None),
('prob','Probielle Bio','С завтраком: 1 капсула. Всего 30 дней от первого приёма.',None),
('daigo','DAIGO','С завтраком: 1 саше 10 мл ИЛИ 2 саше по 5 мл.',None),
('lec','Лецитин · из базы','С завтраком: 1 ч. л. порошка с горкой ИЛИ 2 капсулы NOW 1200 мг.',None),
('collagen','Коллаген · с дня 15','Утром натощак: Meiji 7 г ИЛИ Shiseido 6 г ИЛИ DHC 6 таблеток.',15),
('section','НЕОБЯЗАТЕЛЬНОЕ ПРОДОЛЖЕНИЕ БАЗЫ · ТОЛЬКО ОСТАВЛЕННЫЕ ПОЗИЦИИ',None,None),
('art','Артишок','Nature’s Way: 2 капсулы с завтраком + 2 с обедом. Для Solgar см. стр. 2.',None),
('tudca','TUDCA','С едой: 250 мг - 1 с завтраком + 1 с ужином; 500 мг - 1 с завтраком.',None),
('ash','Ашваганда','1 капсула до завтрака + 1 до ужина, натощак.',None),
('chl','Хлорелла','С завтраком: поддерживающая доза с активной фазы, без повышения.',None),
('section','ФЕРМЕНТЫ ВЕЧЕРОМ · ПРОДОЛЖАЕМ ВЕСЬ КУРС ФУНГОТЕРАПИИ',None,None),
('immune','Immune Defense','1 капсула вечером натощак, через 3-4 часа после еды.',None),
('cand','Candidase','1 капсула вечером, вместе с остальными ферментами.',None),
('repair','Repair Gold','1 капсула вечером, вместе с остальными ферментами.',None),
('muco','MucoStop · необязательно','Если включён: 1 капсула вечером, вместе с остальными ферментами.',None),
('section','ФУНГОТЕРАПИЯ · БЛОК ПРОГРАММЫ С ДНЯ 15',None,None),
('fungi','Выбранные 2-3 позиции','Выполнено расписание грибного блока. Отдельные отметки - стр. 8.',15),
]


fungi=[
('Chaga · Host Defense','Утром, с завтраком.','2 капсулы по 500 мг 1 раз в день.'),
('Turkey Tail · Host Defense','Днём, с обедом.','2 капсулы по 500 мг 1 раз в день.'),
('AHCC · Kinoko Gold 500 мг','Утром натощак, до завтрака.','2 капсулы по 500 мг 1 раз в день. Курс 8-12 недель.'),
]
reishi_note='Рейши Nature’s Answer пока не включён в отметки: не согласована кратность между приёмами пищи с вечерним приёмом в программе. Если вы выбрали рейши, получите уточнение у куратора до начала этой позиции. Не объединяйте суточные 3 мл в один приём.'


c=canvas.Canvas(str(OUT),pagesize=(W,H));c.setTitle('Восстановление - первые 30 дней');c.setAuthor('Трекер программы')
TOTAL=8

def header(title,sub,num):
 c.setFillColor(HexColor(paper));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(HexColor(forest));c.roundRect(M,H-90,CW,66,12,fill=1,stroke=0)
 c.setFillColor(white);c.setFont('Bold',21);c.drawString(M+18,H-53,title)
 c.setFont('Body',10);c.drawString(M+18,H-74,sub)
 c.setFillColor(HexColor('#66756b'));c.setFont('Body',8)
 c.drawString(M,16,'Восстановление · 04.11.2026 v3 · первые 30 дней · дозировки относятся к указанным формам')
 c.drawRightString(W-M,16,f'{num} / {TOTAL}')
def para(t,x,y,width,sty='body'):
 q=p(t,sty);_,h=q.wrap(width,1000);q.drawOn(c,x,y-h);return y-h

def drawtable(data,widths,y,heights=None,extra=None):
 st=[('GRID',(0,0),(-1,-1),.4,HexColor(line)),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BACKGROUND',(0,0),(-1,-1),white),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]
 t=Table(data,colWidths=widths,rowHeights=heights);t.setStyle(TableStyle(st+(extra or [])));_,h=t.wrap(CW,1000);t.drawOn(c,M,y-h);return y-h

header('ВОССТАНОВЛЕНИЕ · ПЕРВЫЕ 30 ДНЕЙ','Расписание программы: основной блок, продолжение базы и выбранные грибы.',1)
y=H-105
for title,body in guide:
 y=para(title,M,y,CW,'bold')-3;y=para(body,M,y,CW,'small')-9
c.setFont('Bold',12);c.setFillColor(HexColor(forest));c.drawString(M,y-10,'ОСНОВНОЙ БЛОК: КАК ОТМЕЧАТЬ');y-=22
y=drawtable([[p(a,'bold'),p(b,'small')] for a,b in core],[175,CW-175],y,extra=[('BACKGROUND',(0,0),(0,-1),HexColor('#e5efe7'))])
y-=12
y=para('Имя: __________________________   Дата начала восстановления: ______________   Окончание дня 30: ______________',M,y,CW,'small')
y=para('Трекер организует приём по программе и не заменяет медицинского назначения. Лекарства и инфузии в универсальное расписание не включены.',M,y-8,CW,'small')
assert y>30,y;c.showPage()

header('ПРОДОЛЖЕНИЕ БАЗЫ · ЗАПАС ФЕРМЕНТОВ','Необязательные позиции отмечайте только при их продолжении.',2)
y=H-103
y=drawtable([[p(a,'bold'),p(b,'small')]for a,b in optional],[185,CW-185],y,extra=[('BACKGROUND',(0,0),(0,-1),HexColor('#edf0e3'))])
y=para('ФЕРМЕНТЫ: ХВАТАЕТ НА ПЕРВЫЕ 30 ДНЕЙ ВОССТАНОВЛЕНИЯ',M,y-12,CW,'bold')-5
heads=['Препарат','Куплено','После 51 дня','На 30 дней','После дня 30']
y=drawtable([[p(x,'head')for x in heads]]+[[p(x,'small')for x in r]for r in stock],[195,170,110,100,CW-575],y,extra=[('BACKGROUND',(0,0),(-1,0),HexColor(forest))])
y=para('Расчёт: 51 день активной фазы + 30 дней восстановления, по 1 капсуле каждого препарата в сутки. Если раньше принимали больше, проверьте фактический остаток. Паузы не расходуют капсулы.',M,y-8,CW,'small')
y=para('ПОСЛЕ ДНЯ 30',M,y-10,CW,'bold')-4
y=para('Ферменты продолжаются вместе с грибным курсом. Пример: при старте грибов в день 15 и курсе 45 дней потребуется по 110 капсул каждого фермента за активную фазу и восстановление. Для этого не хватает 1 упаковки Immune Defense и 1 Candidase; MucoStop - ещё 1, если он включён. Repair Gold хватает. При более длинном курсе расчёт другой.',M,y,CW,'small')
assert y>28,y;c.showPage()

weeks=[list(range(1,8)),list(range(8,15)),list(range(15,22)),list(range(22,29)),[29,30]]
for idx,days in enumerate(weeks):
 number=idx+3; first,last=days[0],days[-1]
 header(f'ВОССТАНОВЛЕНИЕ · ДНИ {first}-{last}', 'Отметка = выполнена вся суточная схема. Неприменимые строки зачеркните.',number)
 c.setFont('Body',9);c.setFillColor(HexColor(ink));c.drawString(M,H-106,'Имя: _________________________      Даты: _________________________      Неделя '+str(idx+1))
 widths=[154,CW-154-210]+[30]*7
 hd=[p('ПРЕПАРАТ / БЛОК','head'),p('КАК ОТМЕЧАТЬ','head')]+[p((f'{d}\n__.__' if d else '-'),'day')for d in days+[None]*(7-len(days))]
 data=[hd];heights=[28];sections=[]
 for ri,(key,title,desc,start) in enumerate(rows,1):
  if key=='section':
   data.append([p(title,'bold')]+['']*8);heights.append(17);sections.append(ri)
  else:
   data.append([p(title,'bold'),p(desc,'small')]+['']*7)
   heights.append(max(22,max(data[-1][j].wrap(widths[j]-16,1000)[1] for j in [0,1])+6))
 extra=[('BACKGROUND',(0,0),(-1,0),HexColor(forest)),('LEFTPADDING',(2,0),(-1,0),2),('RIGHTPADDING',(2,0),(-1,0),2),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]
 for ri in sections:extra.extend([('SPAN',(0,ri),(-1,ri)),('BACKGROUND',(0,ri),(-1,ri),HexColor('#e3eee7' if ri<10 else '#eee9de'))])
 for ri,(key,title,desc,start) in enumerate(rows,1):
  if key=='section':continue
  for j,d in enumerate(days+[None]*(7-len(days))):
   if d is None or (start and d<start):extra.append(('BACKGROUND',(2+j,ri),(2+j,ri),HexColor('#eeefec')))
 top=H-118;bottom=drawtable(data,widths,top,heights,extra)
 assert bottom>48,(number,bottom)
 y=top-heights[0]
 for ri,(key,title,desc,start) in enumerate(rows,1):
  h=heights[ri]
  if key!='section':
   for j,d in enumerate(days+[None]*(7-len(days))):
    x=M+sum(widths[:2])+30*j+15;cy=y-h/2
    if d is not None and (not start or d>=start):
     c.setStrokeColor(HexColor('#47705b'));c.roundRect(x-4.5,cy-4.5,9,9,1.2,stroke=1,fill=0)
    else:
     c.setStrokeColor(HexColor('#aeb8b0'));c.line(x-3,cy,x+3,cy)
  y-=h
 para('Заметки / вопрос куратору: ____________________________________________________________________________________',M,bottom-7,CW,'small')
 if idx==4:para('День 30 - конец этого листа. Ферменты продолжаем весь грибной курс. Проверьте запас перед следующим месяцем.',M,bottom-22,CW,'small')
 c.showPage()

header('ФУНГОТЕРАПИЯ · С ТРЕТЬЕЙ НЕДЕЛИ','Блок программы с дня 15. Отмечайте только выбранные 2-3 позиции.',8)
y=H-104
y=para('Выберите 2-3 позиции из грибного блока программы. Все перечисленные средства одновременно принимать не требуется. Дозы ниже относятся только к указанным продуктам.',M,y,CW,'small')-10
y=drawtable([[p('ПОЗИЦИЯ','head'),p('КОГДА ПРИНИМАТЬ','head'),p('СУТОЧНАЯ СХЕМА','head')]]+[[p(a,'bold'),p(b,'small'),p(d,'small')]for a,b,d in fungi],[200,230,CW-430],y,extra=[('BACKGROUND',(0,0),(-1,0),HexColor(forest))])
y=para(reishi_note,M,y-12,CW,'small')-13
y=para('ОТМЕТКИ ГРИБНОГО БЛОКА · ДНИ 15-30',M,y,CW,'bold')-5
widths=[190]+[(CW-190)/16]*16
matrix=[[p('ДЕНЬ ВОССТАНОВЛЕНИЯ','head')]+[p(str(d),'day')for d in range(15,31)]]
for name,_,_ in fungi:matrix.append([p(name,'small')]+['']*16)
top=y;hsx=[28]+[30]*len(fungi)
y=drawtable(matrix,widths,top,hsx,[('BACKGROUND',(0,0),(-1,0),HexColor(forest)),('LEFTPADDING',(1,0),(-1,0),2),('RIGHTPADDING',(1,0),(-1,0),2)])
for ri in range(len(fungi)):
 for j in range(16):
  x=M+190+(j+.5)*widths[1];cy=top-28-ri*30-15
  c.setStrokeColor(HexColor('#47705b'));c.roundRect(x-4.5,cy-4.5,9,9,1.2,stroke=1,fill=0)
y=para('Одна отметка = суточная схема выбранной позиции выполнена. Общая строка на недельном листе - итог, не дополнительный приём.',M,y-9,CW,'small')
y=para('ПРОДОЛЖЕНИЕ ПОСЛЕ ДНЯ 30',M,y-14,CW,'bold')-5
y=para('Базовый курс фунготерапии - 1,5 месяца; расширенный - 3 месяца. AHCC - 8-12 недель. Вместе с грибным курсом продолжаются вечерние ферменты по 1 капсуле каждого включённого препарата. Конец упаковки или трекера сам по себе не завершает курс.',M,y,CW,'small')
assert y>30,y;c.showPage()

c.save()

# HTML uses the same rows; dates and marks stay locally in this browser.
css='''*{box-sizing:border-box}body{font:15px/1.45 Arial,sans-serif;margin:0;background:#faf7f2;color:#293e35}.toolbar{position:sticky;top:0;background:#fff;padding:12px 24px;box-shadow:0 2px 8px #0001;z-index:4;display:flex;gap:14px;align-items:center;flex-wrap:wrap}button{background:#244d3e;color:#fff;border:0;border-radius:8px;padding:10px 18px;cursor:pointer}section{max-width:1250px;margin:28px auto;padding:24px;background:#fff;border:1px solid #d4ddd5;border-radius:14px}header{background:#244d3e;color:#fff;padding:22px;border-radius:12px;margin-bottom:18px}h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;color:#244d3e}p{margin:8px 0 14px}table{width:100%;border-collapse:collapse;margin:16px 0}th,td{border:1px solid #cbd8d0;padding:9px;vertical-align:middle}th{background:#244d3e;color:white;text-align:left}.ref td:first-child{width:25%;font-weight:bold;background:#e5efe7}.schedule td:first-child{width:20%;font-weight:bold}.schedule td:nth-child(2){width:42%}.schedule th:nth-child(n+3),.schedule td:nth-child(n+3){text-align:center;width:5.4%}.section td{background:#e3eee7;font-size:13px;font-weight:bold}.off{background:#eeefec;color:#9aa69d}.muted{color:#5f7065;font-size:13px}input[type=checkbox]{width:19px;height:19px;accent-color:#244d3e}input[type=date],input[type=text],textarea{font:inherit;padding:6px;border:1px solid #b8c8bd;border-radius:5px}textarea{width:100%;min-height:60px;resize:vertical}.tablewrap{overflow-x:auto}.schedule{min-width:800px}.meta{display:flex;gap:16px;flex-wrap:wrap}.daydate{font-weight:normal;font-size:12px;display:block}.notice{background:#f5eddc;border-left:4px solid #bb9c59;padding:12px 16px}@media print{@page{size:A4 landscape;margin:8mm}body{font-size:8.5pt;background:#fff}.toolbar{display:none}section{padding:0;border:0;margin:0;border-radius:0;break-after:page;max-width:none}section:last-child{break-after:auto}header{padding:10px 14px;margin-bottom:8px}h1{font-size:19pt}h2{font-size:10pt}p{margin:4px 0 8px}td,th{padding:4px 6px}.schedule{min-width:0}table{margin:8px 0}input[type=checkbox]{width:11px;height:11px}textarea{min-height:25px}.muted,.section td,.daydate{font-size:8pt}.tablewrap{overflow:visible}.notice{padding:6px 10px}input[type=date],input[type=text]{padding:2px}.toolbar+section{break-before:auto}tr{break-inside:avoid}}'''
def ht(heads,data,cl='ref'):
 return '<div class="tablewrap"><table class="'+cl+'">'+('<thead><tr>'+''.join('<th>'+escape(x)+'</th>'for x in heads)+'</tr></thead>' if heads else '')+'<tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>'for x in r)+'</tr>'for r in data)+'</tbody></table></div>'
def hs(title,sub):return '<section><header><h1>'+escape(title)+'</h1>'+escape(sub)+'</header>'
s='<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Восстановление - первые 30 дней</title><style>'+css+'</style><div class="toolbar"><button onclick="window.print()">Печать</button><span>Версия 04.11.2026 v3. Отметки сохраняются только в этом браузере.</span><a href="../output/pdf/recovery-tracker-30-days-v3.pdf">PDF для печати</a></div>'
s+=hs('Восстановление · первые 30 дней','Основной блок программы, необязательное продолжение базы и выбранные грибы.')
s+='<div class="meta"><label>Имя <input type="text" data-save="name" aria-label="Имя"></label><label>Дата начала <input type="date" id="start" data-save="start" aria-label="Дата начала восстановления"></label></div>'
for title,body in guide:s+='<h2>'+escape(title)+'</h2><p>'+escape(body)+'</p>'
s+=ht([],core)+'<p class="muted">Строка в трекере не является новым назначением. При нежелательных реакциях или расхождении с врачебной схемой обратитесь к врачу.</p></section>'
s+=hs('Продолжение базы · запас ферментов','Необязательные позиции отмечайте только при их продолжении.')+ht([],optional)
s+='<h2>Ферменты: запас на 51 + 30 дней при 1 капсуле в сутки</h2>'+ht(heads,stock)
s+='<p>Если раньше принимали больше, проверьте фактический остаток. Паузы не расходуют капсулы.</p><p class="notice">После дня 30 ферменты продолжаем весь грибной курс. Пример: 51 день активной фазы + 14 дней до грибов + 45 дней грибного курса = 110 капсул каждого фермента. Не хватает 1 упаковки Immune Defense и 1 Candidase; MucoStop - ещё 1, если он включён. Repair Gold хватает. При более длинном курсе расчёт другой.</p></section>'

checks=0
for idx,days in enumerate(weeks):
 s+=hs(f'Восстановление · дни {days[0]}-{days[-1]}','Отметка означает выполнение всей суточной схемы; неприменимые позиции не отмечайте.')
 s+='<div class="tablewrap"><table class="schedule"><thead><tr><th>Препарат / блок</th><th>Как отмечать</th>'
 for d in days+[None]*(7-len(days)):s+=('<th>'+str(d)+'<span class="daydate" data-day="'+str(d)+'">__.__</span></th>')if d else '<th>-</th>'
 s+='</tr></thead><tbody>'
 for key,title,desc,start in rows:
  if key=='section':s+='<tr class="section"><td colspan="9">'+escape(title)+'</td></tr>';continue
  s+='<tr><td>'+escape(title)+'</td><td>'+escape(desc)+'</td>'
  for d in days+[None]*(7-len(days)):
   if d is not None and (not start or d>=start):s+=f'<td><input type="checkbox" data-save="{key}-{d}" aria-label="{escape(title)}: день {d}"></td>';checks+=1
   else:s+='<td class="off">-</td>'
  s+='</tr>'
 s+='</tbody></table></div><label>Заметки / вопрос куратору<textarea data-save="notes-'+str(idx)+'" aria-label="Заметки за неделю '+str(idx+1)+'"></textarea></label>'
 if idx==4:s+='<p class="notice">День 30 - конец этого листа. Ферменты продолжаем весь грибной курс. Проверьте запас перед следующим месяцем.</p>'
 s+='</section>'

s+=hs('Фунготерапия · с третьей недели','Блок программы с дня 15. Отмечайте выбранные 2-3 позиции.')+ht(['Препарат','Когда принимать','Суточная схема'],fungi)
s+='<p>Дозы относятся только к указанным продуктам. Все позиции одновременно принимать не требуется.</p><p class="notice">'+escape(reishi_note)+'</p><div class="tablewrap"><table><tr><th>Препарат</th>'+''.join('<th>'+str(d)+'</th>'for d in range(15,31))+'</tr>'
for i,(name,_,_) in enumerate(fungi):
 s+='<tr><td>'+escape(name)+'</td>'+''.join(f'<td><input type="checkbox" data-save="mushroom{i}-{d}" aria-label="{escape(name)}: день {d}"></td>'for d in range(15,31))+'</tr>'
s+='</table></div><p>Базовый грибной курс - 1,5 месяца; расширенный - 3 месяца. AHCC - 8-12 недель. Вечерние ферменты продолжаем весь грибной курс. Конец упаковки или дня 30 не означает завершение курса.</p></section>'

s+='''<script>
const prefix='recovery30-20261104-v3-';
function dates(){const v=document.getElementById('start').value;document.querySelectorAll('[data-day]').forEach(el=>{if(!v){el.textContent='__.__';return}const a=v.split('-').map(Number);const d=new Date(a[0],a[1]-1,a[2]+Number(el.dataset.day)-1);el.textContent=String(d.getDate()).padStart(2,'0')+'.'+String(d.getMonth()+1).padStart(2,'0')})}
document.querySelectorAll('[data-save]').forEach(el=>{try{const v=localStorage.getItem(prefix+el.dataset.save);if(v!==null){if(el.type==='checkbox')el.checked=v==='1';else el.value=v}}catch(e){}el.addEventListener(el.type==='checkbox'?'change':'input',()=>{try{localStorage.setItem(prefix+el.dataset.save,el.type==='checkbox'?(el.checked?'1':'0'):el.value)}catch(e){}if(el.id==='start')dates()})});dates();
</script></html>'''
HTML.write_text(s)
# Machine-readable record of the user's correction and exact arithmetic.
audit={'version':'2026-11-04','source':'Уточнение пользователя: каждый фермент по 1 капсуле вечером','active_days':51,'recovery_days':30,'capsules_per_drug_per_day':1,'additional_required_packs_for_81_days':0,'rows':[dict(zip(['drug','purchased','remaining_after51','recovery_use','remaining_after81'],r)) for r in stock],'conditions':['Нет дополнительного расхода вне 81 дня','MucoStop только если включён','Ферменты продолжаются весь грибной курс; конец дня 30 и упаковки не является окончанием курса','Если прежде принимали по 2 капсулы: считать фактические остатки']}
audit['example_45_day_fungi_course']={'fungi_start_recovery_day':15,'fungi_days':45,'recovery_days':59,'total_days_including_active':110,'capsules_each':110,'additional_packs':{'Immune Defense':1,'Candidase':1,'Repair Gold':0,'MucoStop_if_included':1},'note':'Условный пример для 45 дней грибного курса; AHCC 8-12 недель и расширенный курс требуют более длинного расчёта'}
(ROOT/'audit/telegram-nov03/enzyme-correction-2026-11-04-v3.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print(OUT);print(HTML);print('Pages',TOTAL,'checkboxes',checks)
