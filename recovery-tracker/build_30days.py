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
OUT=ROOT/'output/pdf/recovery-tracker-30-days.pdf'
HTML=ROOT/'recovery-tracker/recovery-tracker-30-days.html'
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
('Как отсчитывать дни','День 1 - первый день восстановления после завершения активной фазы; если назначен отдельный блок ивермектина - после его завершения. Впишите дату начала. Этот документ не задаёт схему ивермектина.'),
('Как отмечать','Галочка означает, что за день выполнена вся указанная суточная схема. Зачеркните неприменимые позиции. В дни 1-14 коллаген и грибной блок закрыты для отметок; с дня 15 отмечайте их только при включении в вашу схему.'),
('Без новых обязательных покупок','Используйте выбранные препараты из первоначального списка. Альтернативы не складываются. Если запас заканчивается раньше согласованного срока, сообщите куратору-врачу; не растягивайте остаток уменьшением дозы и не считайте курс завершённым автоматически.'),
('Граница этого листа','Трекер охватывает 30 дней, а не весь срок каждого курса. В октябрьском эфире DAIGO рекомендован на 3 месяца; первоначальная закупка покрывает 30 дней. Продолжение после дня 30 согласуется отдельно и не включено в обязательную закупку этого листа.'),
]
core=[
('Probielle Bio','1 капсула утром. Один месячный курс. Если начали раньше, в том числе во время блока ивермектина, не начинайте новый месяц автоматически: сохраняйте согласованную дату окончания.'),
('DAIGO','Всего 10 мл в сутки: 1 саше по 10 мл ИЛИ 2 саше по 5 мл. Не складывайте оба варианта. Время приёма - по согласованной схеме и инструкции своей упаковки.'),
('Лецитин - продолжаем из базы','Во время еды: 1 чайная ложка порошка с горкой ИЛИ 2 капсулы NOW 1200 мг в сутки. Выберите одну форму. Порошок и капсулы не объявляются эквивалентными по массе.'),
('Коллаген - с дня 15, если включён','Утром натощак, с водой. Одна форма: Meiji Premium - 7 г порошка; Shiseido - 6 г порошка; DHC - 6 таблеток в сутки. Сверьте порцию своей упаковки. Это разные продукты, а не равные дозы коллагена. День 30 не является автоматическим окончанием курса.'),
]
optional=[
('Продолжение базы по выбору согласованной схемы','Артишок, TUDCA, ашваганда, хлорелла. Не вводите препарат только потому, что он есть в таблице, и не повышайте прежнюю дозу. Это не требование бессрочного приёма или покупки новых упаковок.'),
('Артишок и хлорелла: сохранить свою форму','Артишок: Solgar ИЛИ Nature’s Way; режим одного бренда не переносится на другой. Хлорелла в закупке: NOW 1000 мг ИЛИ Sun Chlorella 500 мг. Продолжайте ранее согласованную дозу, без нового повышения по этому трекеру.'),
('TUDCA и ашваганда: без удвоения вариантов','Если продолжение согласовано: TUDCA ALLMAX 250 мг - 1 капсула утром и 1 вечером ИЛИ Nutricost 500 мг - 1 капсула утром, без вечернего приёма. Ашваганда - по ранее согласованной схеме; этот лист не меняет бренд, дозу и кратность.'),
('Ферменты - продолжение включённого курса','Immune Defense, Candidase, Repair Gold: по 1 капсуле каждого вечером, натощак, через 3-4 часа после еды, по схеме программы. MucoStop - также 1 капсула, только если он включён; это необязательное дополнение. Новые пищеварительные ферменты покупать по этому листу не требуется.'),
('Грибы - только выбранный курс','Если курс согласован, с третьей недели отмечайте выбранные 2-3 позиции: Chaga, Turkey Tail, Reishi, AHCC. Не принимайте все четыре автоматически. Конкретные дозы, даты и длительность берите из своего согласованного плана; этот лист их не заменяет и не назначает расширенный курс.'),
('Только по индивидуальному назначению','Урсофальк / Урсосан и другие лекарства; магний, калий, железо и другие средства при необходимости; инфузии. Не добавляйте их всем автоматически. Дозы лекарств и составы капельниц в этом трекере не назначаются. Пептиды и новые обязательные покупки не включены.'),
]
stock=[('Immune Defense','90 капсул','39','30','9'),('Candidase','2 × 42 = 84','33','30','3'),('Repair Gold','120 капсул','69','30','39'),('MucoStop, если включён','2 × 48 = 96','45','30','15')]
# A daily check records all agreed intakes, not an extra dose.
rows=[
('section','ОСНОВНОЙ БЛОК ПРОГРАММЫ',None,None),
('prob','Probielle Bio','Утром: 1 капсула. Только до окончания своего месячного курса.',None),
('daigo','DAIGO','Всего за день: 1 саше 10 мл ИЛИ 2 саше по 5 мл.',None),
('lec','Лецитин · из базы','С едой: 1 ч. л. порошка с горкой ИЛИ 2 капсулы NOW 1200 мг.',None),
('collagen','Коллаген · с дня 15','Утром натощак, с водой. Одна порция выбранной формы, см. стр. 1.',15),
('section','ПРОДОЛЖЕНИЕ БАЗЫ · ЕСЛИ ОСТАВЛЕНО В ВАШЕЙ СХЕМЕ',None,None),
('art','Артишок','Ранее согласованные доза и время. Solgar ИЛИ Nature’s Way.',None),
('tudca','TUDCA','250 мг: 1 капс. утром + 1 вечером ИЛИ 500 мг: 1 капс. утром.',None),
('ash','Ашваганда','Ранее согласованные доза и время; отметить все приёмы за день.',None),
('chl','Хлорелла','Согласованная доза без повышения. NOW 1000 мг / Sun 500 мг.',None),
('section','ФЕРМЕНТЫ · ПРОДОЛЖЕНИЕ ВКЛЮЧЁННОГО КУРСА',None,None),
('immune','Immune Defense','1 капсула вечером натощак, через 3-4 часа после еды.',None),
('cand','Candidase','1 капсула вечером, вместе с остальными включёнными ферментами.',None),
('repair','Repair Gold','1 капсула вечером, вместе с остальными включёнными ферментами.',None),
('muco','MucoStop · необязательно','1 капсула вечером, только если включён в вашу схему.',None),
('section','ПО ВЫБРАННОМУ КУРСУ / ИНДИВИДУАЛЬНОМУ НАЗНАЧЕНИЮ',None,None),
('fungi','Выбранные грибы','С дня 15, если согласован старт. Только свой набор, дозы и время.',15),
('individual','Индивидуальная схема','Выполнены назначенные на этот день приёмы / процедуры.',None),
]

c=canvas.Canvas(str(OUT),pagesize=(W,H));c.setTitle('Восстановление - первые 30 дней');c.setAuthor('Трекер программы')
TOTAL=7

def header(title,sub,num):
 c.setFillColor(HexColor(paper));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(HexColor(forest));c.roundRect(M,H-90,CW,66,12,fill=1,stroke=0)
 c.setFillColor(white);c.setFont('Bold',21);c.drawString(M+18,H-53,title)
 c.setFont('Body',10);c.drawString(M+18,H-74,sub)
 c.setFillColor(HexColor('#66756b'));c.setFont('Body',8)
 c.drawString(M,16,'Восстановление · версия 04.11.2026 · ферменты по 1 капсуле · только включённые в вашу схему позиции')
 c.drawRightString(W-M,16,f'{num} / {TOTAL}')
def para(t,x,y,width,sty='body'):
 q=p(t,sty);_,h=q.wrap(width,1000);q.drawOn(c,x,y-h);return y-h

def drawtable(data,widths,y,heights=None,extra=None):
 st=[('GRID',(0,0),(-1,-1),.4,HexColor(line)),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BACKGROUND',(0,0),(-1,-1),white),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]
 t=Table(data,colWidths=widths,rowHeights=heights);t.setStyle(TableStyle(st+(extra or [])));_,h=t.wrap(CW,1000);t.drawOn(c,M,y-h);return y-h

header('ВОССТАНОВЛЕНИЕ · ПЕРВЫЕ 30 ДНЕЙ','Памятка к трекеру. Основной блок и продолжение уже выбранной схемы.',1)
y=H-105
for title,body in guide:
 y=para(title,M,y,CW,'bold')-3;y=para(body,M,y,CW,'small')-9
c.setFont('Bold',12);c.setFillColor(HexColor(forest));c.drawString(M,y-10,'ОСНОВНОЙ БЛОК: КАК ОТМЕЧАТЬ');y-=22
y=drawtable([[p(a,'bold'),p(b,'small')] for a,b in core],[175,CW-175],y,extra=[('BACKGROUND',(0,0),(0,-1),HexColor('#e5efe7'))])
y-=12
y=para('Имя: __________________________   Дата начала восстановления: ______________   Окончание дня 30: ______________',M,y,CW,'small')
y=para('Строка в трекере не является новым назначением. Если есть противопоказания, нежелательная реакция или несоответствие вашей врачебной схеме, обсудите это с врачом.',M,y-8,CW,'small')
assert y>30,y;c.showPage()

header('ЧТО ПРОДОЛЖАЕМ · ЧТО ИНДИВИДУАЛЬНО','Один вариант препарата вместо нескольких альтернатив. Новых обязательных покупок нет.',2)
y=H-103
y=drawtable([[p(a,'bold'),p(b,'small')]for a,b in optional],[185,CW-185],y,extra=[('BACKGROUND',(0,0),(0,-1),HexColor('#edf0e3'))])
y-=12
# Practical stock confirmation following corrected capsule count.
y=para('ФЕРМЕНТЫ: ЗАКУПКА ПОКРЫВАЕТ 51 + 30 ДНЕЙ ПРИ 1 КАПСУЛЕ В СУТКИ',M,y,CW,'bold')-5
heads=['Препарат','Куплено','После 51 дня','На 30 дней','Остаток']
y=drawtable([[p(x,'head')for x in heads]]+[[p(x,'small')for x in r]for r in stock],[210,180,105,105,CW-600],y,extra=[('BACKGROUND',(0,0),(-1,0),HexColor(forest))])
y=para('Расчёт верен, если каждый препарат принимался по 1 капсуле 51 день, без дополнительного расхода. Если принимали по 2, сначала сообщите куратору фактический остаток. Паузы не считаются днями расхода.',M,y-7,CW,'small')
y=para('Мелатонин и средства активной чистки автоматически не продолжаются. Коллоидное серебро для приёма внутрь не включено: NCCIH/FDA предупреждают об отсутствии доказанной пользы и риске серьёзных побочных эффектов.',M,y-7,CW,'small')
y=para('Источник по серебру: nccih.nih.gov/health/colloidal-silver-what-you-need-to-know',M,y-3,CW,'small')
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
 if idx==4:para('День 30 завершён: дальнейшие сроки согласуйте отдельно. Конец листа не означает автоматическую отмену всех назначений.',M,bottom-22,CW,'small')
 c.showPage()
c.save()

# HTML uses the same rows; dates and marks stay locally in this browser.
css='''*{box-sizing:border-box}body{font:15px/1.45 Arial,sans-serif;margin:0;background:#faf7f2;color:#293e35}.toolbar{position:sticky;top:0;background:#fff;padding:12px 24px;box-shadow:0 2px 8px #0001;z-index:4;display:flex;gap:14px;align-items:center;flex-wrap:wrap}button{background:#244d3e;color:#fff;border:0;border-radius:8px;padding:10px 18px;cursor:pointer}section{max-width:1250px;margin:28px auto;padding:24px;background:#fff;border:1px solid #d4ddd5;border-radius:14px}header{background:#244d3e;color:#fff;padding:22px;border-radius:12px;margin-bottom:18px}h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;color:#244d3e}p{margin:8px 0 14px}table{width:100%;border-collapse:collapse;margin:16px 0}th,td{border:1px solid #cbd8d0;padding:9px;vertical-align:middle}th{background:#244d3e;color:white;text-align:left}.ref td:first-child{width:25%;font-weight:bold;background:#e5efe7}.schedule td:first-child{width:20%;font-weight:bold}.schedule td:nth-child(2){width:42%}.schedule th:nth-child(n+3),.schedule td:nth-child(n+3){text-align:center;width:5.4%}.section td{background:#e3eee7;font-size:13px;font-weight:bold}.off{background:#eeefec;color:#9aa69d}.muted{color:#5f7065;font-size:13px}input[type=checkbox]{width:19px;height:19px;accent-color:#244d3e}input[type=date],input[type=text],textarea{font:inherit;padding:6px;border:1px solid #b8c8bd;border-radius:5px}textarea{width:100%;min-height:60px;resize:vertical}.tablewrap{overflow-x:auto}.schedule{min-width:800px}.meta{display:flex;gap:16px;flex-wrap:wrap}.daydate{font-weight:normal;font-size:12px;display:block}.notice{background:#f5eddc;border-left:4px solid #bb9c59;padding:12px 16px}@media print{@page{size:A4 landscape;margin:8mm}body{font-size:8.5pt;background:#fff}.toolbar{display:none}section{padding:0;border:0;margin:0;border-radius:0;break-after:page;max-width:none}section:last-child{break-after:auto}header{padding:10px 14px;margin-bottom:8px}h1{font-size:19pt}h2{font-size:10pt}p{margin:4px 0 8px}td,th{padding:4px 6px}.schedule{min-width:0}table{margin:8px 0}input[type=checkbox]{width:11px;height:11px}textarea{min-height:25px}.muted,.section td,.daydate{font-size:8pt}.tablewrap{overflow:visible}.notice{padding:6px 10px}input[type=date],input[type=text]{padding:2px}.toolbar+section{break-before:auto}tr{break-inside:avoid}}'''
def ht(heads,data,cl='ref'):
 return '<div class="tablewrap"><table class="'+cl+'">'+('<thead><tr>'+''.join('<th>'+escape(x)+'</th>'for x in heads)+'</tr></thead>' if heads else '')+'<tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>'for x in r)+'</tr>'for r in data)+'</tbody></table></div>'
def hs(title,sub):return '<section><header><h1>'+escape(title)+'</h1>'+escape(sub)+'</header>'
s='<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Восстановление - первые 30 дней</title><style>'+css+'</style><div class="toolbar"><button onclick="window.print()">Печать</button><span>Версия 04.11.2026. Отметки сохраняются только в этом браузере.</span><a href="../output/pdf/recovery-tracker-30-days.pdf">PDF для печати</a></div>'
s+=hs('Восстановление · первые 30 дней','Основной блок и продолжение уже выбранной схемы. Новых обязательных покупок нет.')
s+='<div class="meta"><label>Имя <input type="text" data-save="name" aria-label="Имя"></label><label>Дата начала <input type="date" id="start" data-save="start" aria-label="Дата начала восстановления"></label></div>'
for title,body in guide:s+='<h2>'+escape(title)+'</h2><p>'+escape(body)+'</p>'
s+=ht([],core)+'<p class="muted">Строка в трекере не является новым назначением. При нежелательных реакциях или расхождении с врачебной схемой обратитесь к врачу.</p></section>'
s+=hs('Что продолжаем · что индивидуально','Выберите только позиции своей согласованной схемы.')+ht([],optional)
s+='<h2>Ферменты: запас на 51 + 30 дней при 1 капсуле в сутки</h2>'+ht(heads,stock)
s+='<p class="muted">Если принимали по 2 капсулы или были дополнительные дни приёма, сообщите куратору фактический остаток. Мелатонин и средства активной чистки автоматически не продолжаются.</p><p class="muted">Коллоидное серебро для приёма внутрь не включено: <a href="https://www.nccih.nih.gov/health/colloidal-silver-what-you-need-to-know">NCCIH/FDA предупреждают об отсутствии доказанной пользы и риске серьёзных побочных эффектов</a>.</p></section>'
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
 if idx==4:s+='<p class="notice">День 30 завершён: дальнейшие сроки согласуйте отдельно. Конец листа не означает автоматическую отмену всех назначений.</p>'
 s+='</section>'
s+='''<script>
const prefix='recovery30-20261104-';
function dates(){const v=document.getElementById('start').value;document.querySelectorAll('[data-day]').forEach(el=>{if(!v){el.textContent='__.__';return}const a=v.split('-').map(Number);const d=new Date(a[0],a[1]-1,a[2]+Number(el.dataset.day)-1);el.textContent=String(d.getDate()).padStart(2,'0')+'.'+String(d.getMonth()+1).padStart(2,'0')})}
document.querySelectorAll('[data-save]').forEach(el=>{try{const v=localStorage.getItem(prefix+el.dataset.save);if(v!==null){if(el.type==='checkbox')el.checked=v==='1';else el.value=v}}catch(e){}el.addEventListener(el.type==='checkbox'?'change':'input',()=>{try{localStorage.setItem(prefix+el.dataset.save,el.type==='checkbox'?(el.checked?'1':'0'):el.value)}catch(e){}if(el.id==='start')dates()})});dates();
</script></html>'''
HTML.write_text(s)
# Machine-readable record of the user's correction and exact arithmetic.
audit={'version':'2026-11-04','source':'Уточнение пользователя: каждый фермент по 1 капсуле вечером','active_days':51,'recovery_days':30,'capsules_per_drug_per_day':1,'additional_required_packs_for_81_days':0,'rows':[dict(zip(['drug','purchased','remaining_after51','recovery_use','remaining_after81'],r)) for r in stock],'conditions':['Нет дополнительного расхода вне 81 дня','MucoStop только если включён','Дольше 30 дней восстановления: новый расчёт','Если прежде принимали по 2 капсулы: считать фактические остатки']}
(ROOT/'audit/telegram-nov03/enzyme-correction-2026-11-04.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print(OUT);print(HTML);print('Pages',TOTAL,'checkboxes',checks)
