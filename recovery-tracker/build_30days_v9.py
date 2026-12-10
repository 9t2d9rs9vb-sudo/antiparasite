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
OUT=ROOT/'output/pdf/recovery-tracker-30-days-v9.pdf'
HTML=ROOT/'recovery-tracker/recovery-tracker-30-days-v9.html'
for font,file in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(font,'/System/Library/Fonts/Supplemental/'+file))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')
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

intro='День 1 - после активной фазы; если предусмотрен блок ивермектина - после его завершения. Коллаген и фунготерапию подключаем с 15-го дня восстановления. Грибы подбираем под задачу: все позиции или 2-3 на выбор.'
base_rule='Продолжение базы. Если TUDCA, артишок, ашваганда и хлорелла остались с этапа базы, продолжаем их принимать. Докупать эти препараты не нужно. Когда запас закончится, следующие клетки этой позиции зачёркиваем.'
enzyme_note='Ферменты продолжаем весь курс фунготерапии, в том числе после 30-го дня восстановления. MucoStop - необязательное дополнение.'
courses='Probielle Bio - первый месяц восстановления (дни 1-30). DAIGO - 3 месяца. Коллаген - 3 месяца от начала приёма.'
# One row is one intake. Alternatives never add together.
groups=[
('УТРО · НАТОЩАК / ДО ЗАВТРАКА',[
 ('collagen','Коллаген · с дня 15','С водой: Meiji Premium 7 г ИЛИ Shiseido 6 г ИЛИ DHC 6 таблеток.',15),
 ('ash-am','Ашваганда','1 капсула до завтрака, натощак.',None),
]),
('ЗАВТРАК · ВО ВРЕМЯ ЕДЫ',[
 ('prob','Probielle Bio','1 капсула. Первый месяц восстановления (дни 1-30).',None),
 ('daigo','DAIGO','1 саше 10 мл ИЛИ 2 саше по 5 мл. Всего 10 мл в сутки.',None),
 ('lec','Лецитин','1 ч. л. порошка с горкой ИЛИ 2 капсулы NOW по 1200 мг.',None),
 ('art-am','Артишок','2 капсулы: Solgar 300 мг ИЛИ Nature’s Way.',None),
 ('tudca-am','TUDCA','1 капсула: ALLMAX 250 мг ИЛИ Nutricost 500 мг.',None),
 ('chl','Хлорелла','NOW 1000 мг - 3 табл.; NOW / Sun 500 мг - 6; Sun A 200 мг - 15. Один вариант.',None),
]),
('ОБЕД · ВО ВРЕМЯ ЕДЫ',[
 ('art-lunch','Артишок','Solgar 300 мг - 1 капсула ИЛИ Nature’s Way - 2 капсулы.',None),
]),
('ДО УЖИНА · НАТОЩАК',[
 ('ash-pm','Ашваганда','1 капсула до ужина, натощак.',None),
]),
('УЖИН · ВО ВРЕМЯ ЕДЫ',[
 ('tudca-pm','TUDCA 250 мг','1 капсула. Только для формы 250 мг; при 500 мг вечернего приёма нет.',None),
]),
('ВЕЧЕР · НАТОЩАК, ЧЕРЕЗ 3-4 ЧАСА ПОСЛЕ ПОСЛЕДНЕЙ ЕДЫ',[
 ('immune','Immune Defense','1 капсула.',None),
 ('cand','Candidase','1 капсула.',None),
 ('repair','Repair Gold','1 капсула.',None),
 ('muco','MucoStop','1 капсула, если включён в ваш курс.',None),
]),
]
rows=[]
for title,entries in groups:
 rows.append(('section',title,None,None));rows.extend(entries)
# The mushroom block is recorded separately, with the same chronological order.
fungi_schedule=[
 ('ahcc','Утро · натощак, до завтрака','AHCC · Kinoko Gold 500 мг','2 капсулы по 500 мг.'),
 ('chaga','Завтрак · с едой','Chaga · Host Defense','2 капсулы по 500 мг.'),
 ('reishi-am','Утро · между завтраком и обедом','Reishi · Nature’s Answer 30 мл','1 мл с водой, отдельно от еды.'),
 ('turkey','Обед · с едой','Turkey Tail · Host Defense','2 капсулы по 500 мг.'),
 ('reishi-day','День · между обедом и ужином','Reishi · Nature’s Answer 30 мл','1 мл с водой, отдельно от еды.'),
 ('reishi-pm','Вечер · отдельно от еды','Reishi · Nature’s Answer 30 мл','1 мл с водой.'),
]
fungi_checks=[('ahcc','AHCC · до завтрака'),('chaga','Chaga · с завтраком'),('reishi-am','Рейши · утром между едой'),('turkey','Turkey Tail · с обедом'),('reishi-day','Рейши · днём между едой'),('reishi-pm','Рейши · вечером без еды')]

fungi_guide_title='ПОД КАКУЮ ЗАДАЧУ · ПО ПОЯСНЕНИЯМ ЭСМЕР В ЭФИРЕ 29.10.2026'
fungi_guide=[
 ('Чага / Chaga','Антиоксидантная поддержка, печень и кожа. В эфире отдельно выделено фотостарение.'),
 ('Рейши / Reishi','Антистрессовая задача. Эсмер выделяла эту позицию как дополнение к ашваганде.'),
 ('Turkey Tail','Иммунная поддержка. В эфире - акцент на защитных функциях организма, вирусах и бактериях.'),
 ('AHCC / Kinoko','ВПЧ и хронические вирусные состояния - основной акцент Эсмер; она также говорила о контроле анализов.'),
]
fungi_guide_note='Это пересказ эфира, а не подтверждённые лечебные показания. При ВПЧ и других диагнозах выбор добавок согласуйте с врачом.'
medical_note_url='https://www.mskcc.org/cancer-care/integrative-medicine/herbs/ahcc'

reishi_note='Рейши: встряхните флакон, отмерьте 1 мл и разведите в небольшом количестве воды. Всего три приёма по 1 мл в день; 1000 мг экстракта в 1 мл.'

c=canvas.Canvas(str(OUT),pagesize=(W,H));c.setTitle('Восстановление - первые 30 дней');c.setAuthor('Трекер программы')
TOTAL=7

def header(title,sub,num):
 c.setFillColor(HexColor(paper));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(HexColor(forest));c.roundRect(M,H-90,CW,66,12,fill=1,stroke=0)
 c.setFillColor(white);c.setFont('Bold',21);c.drawString(M+18,H-53,title)
 c.setFont('Body',10);c.drawString(M+18,H-74,sub)

def para(t,x,y,width,sty='body'):
 q=p(t,sty);_,h=q.wrap(width,1000);q.drawOn(c,x,y-h);return y-h

def drawtable(data,widths,y,heights=None,extra=None):
 st=[('GRID',(0,0),(-1,-1),.4,HexColor(line)),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BACKGROUND',(0,0),(-1,-1),white),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]
 t=Table(data,colWidths=widths,rowHeights=heights);t.setStyle(TableStyle(st+(extra or [])));_,h=t.wrap(CW,1000);t.drawOn(c,M,y-h);return y-h

header('ВОССТАНОВЛЕНИЕ · ПАМЯТКА','Порядок приёма в течение дня. Один вариант каждого средства.',1)
y=para(intro,M,H-104,CW,'small')-8
c.setFillColor(HexColor(ink));c.setFont('Body',9)
c.drawString(M,y-8,'Дата начала восстановления: __________________      Дата окончания 30-го дня: __________________')
y=para(base_rule,M,y-24,CW,'small')-12
half=(CW-16)/2
left=M;right=M+half+16

def memo_group(title,entries,x,top,width):
 top=para(title,x,top,width,'bold')-5
 data=[[p(name,'bold'),p(desc,'small')]for key,name,desc,start in entries]
 t=Table(data,colWidths=[100,width-100])
 t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.4,HexColor(line)),('BACKGROUND',(0,0),(-1,-1),white),('BACKGROUND',(0,0),(0,-1),HexColor('#e5efe7')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
 _,h=t.wrap(width,1000);t.drawOn(c,x,top-h);return top-h-11
ly=ry=y
for title,entries in groups[:2]:ly=memo_group(title,entries,left,ly,half)
for title,entries in groups[2:]:ry=memo_group(title,entries,right,ry,half)
ry=para(enzyme_note,right,ry,half,'small')-8
ly=para('Хлорелла: порция 3 г после постепенного введения, с водой.',left,ly,half,'small')-8
y=min(ly,ry)
y=para(courses,M,y,CW,'small')
assert y>25,y
c.showPage()

weeks=[list(range(1,8)),list(range(8,15)),list(range(15,22)),list(range(22,29)),[29,30]]
for idx,days in enumerate(weeks):
 number=idx+2; first,last=days[0],days[-1]
 header(f'ВОССТАНОВЛЕНИЕ · ДНИ {first}-{last}', 'Одна отметка - один приём. Продолжение базы - без докупки. Грибной блок - на отдельном листе.',number)
 c.setFont('Body',9);c.setFillColor(HexColor(ink));c.drawString(M,H-106,'Даты: _________________________      Неделя '+str(idx+1))
 widths=[154,CW-154-210]+[30]*7
 hd=[p('ПРЕПАРАТ / БЛОК','head'),p('КАК ОТМЕЧАТЬ','head')]+[p((f'{d}\n__.__' if d else '-'),'day')for d in days+[None]*(7-len(days))]
 data=[hd];heights=[28];sections=[]
 for ri,(key,title,desc,start) in enumerate(rows,1):
  if key=='section':
   data.append([p(title,'bold')]+['']*8);heights.append(15);sections.append(ri)
  else:
   data.append([p(title,'bold'),p(desc,'small')]+['']*7)
   heights.append(max(19,max(data[-1][j].wrap(widths[j]-16,1000)[1] for j in [0,1])+6))
 extra=[('BACKGROUND',(0,0),(-1,0),HexColor(forest)),('LEFTPADDING',(2,0),(-1,0),2),('RIGHTPADDING',(2,0),(-1,0),2),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]
 for ri in sections:extra.extend([('SPAN',(0,ri),(-1,ri)),('BACKGROUND',(0,ri),(-1,ri),HexColor('#e3eee7'))])
 for ri,(key,title,desc,start) in enumerate(rows,1):
  if key=='section':continue
  for j,d in enumerate(days+[None]*(7-len(days))):
   if d is None or (start and d<start):extra.append(('BACKGROUND',(2+j,ri),(2+j,ri),HexColor('#eeefec')))
 top=H-118;bottom=drawtable(data,widths,top,heights,extra)
 assert bottom>25,(number,bottom)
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
 c.showPage()

header('ФУНГОТЕРАПИЯ · С 15-ГО ДНЯ ВОССТАНОВЛЕНИЯ','Подбираем под задачу: все позиции или 2-3 на выбор. Отмечайте выбранные позиции.',7)
y=H-104
y=para(fungi_guide_title,M,y,CW,'bold')-4
for name,task in fungi_guide:
 q=rich('<b>'+escape(name)+':</b> '+escape(task),'small')
 _,height=q.wrap(CW,1000);q.drawOn(c,M,y-height);y-=height+3
y=para(fungi_guide_note,M,y-1,CW,'small')-5
q=rich('<link href="'+medical_note_url+'" color="#47705b">Медицинская справка: MSK About Herbs - AHCC</link>','small')
_,height=q.wrap(CW,1000);q.drawOn(c,M,y-height);y-=height+8
y=drawtable([[p('КОГДА ПРИНИМАТЬ','head'),p('ПРЕПАРАТ','head'),p('ОДИН ПРИЁМ','head')]]+[[p(when,'bold'),p(name,'small'),p(dose,'small')]for key,when,name,dose in fungi_schedule],[240,250,CW-490],y,extra=[('BACKGROUND',(0,0),(-1,0),HexColor(forest)),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)])
y=para(reishi_note,M,y-6,CW,'small')-7
y=para('ОТМЕТКИ ГРИБНОГО БЛОКА · ДНИ 15-30',M,y,CW,'bold')-5
widths=[190]+[(CW-190)/16]*16
matrix=[[p('ДЕНЬ ВОССТАНОВЛЕНИЯ','head')]+[p(str(d),'day')for d in range(15,31)]]
for key,name in fungi_checks:matrix.append([p(name,'small')]+['']*16)
top=y;hsx=[24]+[20]*len(fungi_checks)
y=drawtable(matrix,widths,top,hsx,[('BACKGROUND',(0,0),(-1,0),HexColor(forest)),('LEFTPADDING',(1,0),(-1,0),2),('RIGHTPADDING',(1,0),(-1,0),2)])
for ri in range(len(fungi_checks)):
 for j in range(16):
  x=M+190+(j+.5)*widths[1];cy=top-24-ri*20-10
  c.setStrokeColor(HexColor('#47705b'));c.roundRect(x-4.5,cy-4.5,9,9,1.2,stroke=1,fill=0)
y=para('Одна отметка - один приём из расписания выше. Отмечайте только выбранные позиции.',M,y-9,CW,'small')
y=para('ПРОДОЛЖИТЕЛЬНОСТЬ КУРСА',M,y-10,CW,'bold')-5
y=para('Базовый курс фунготерапии - 1,5 месяца; расширенный - 3 месяца. AHCC - 8-12 недель.',M,y,CW,'small')
assert y>30,y;c.showPage()

c.save()

# HTML uses the same rows; dates and marks stay locally in this browser.
css='''.memo-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:800px){.memo-grid{grid-template-columns:1fr}}@media print{.memo-grid{grid-template-columns:1fr 1fr}.memo-grid table td:first-child{width:26%}}*{box-sizing:border-box}body{font:15px/1.45 Arial,sans-serif;margin:0;background:#faf7f2;color:#293e35}.toolbar{position:sticky;top:0;background:#fff;padding:12px 24px;box-shadow:0 2px 8px #0001;z-index:4;display:flex;gap:14px;align-items:center;flex-wrap:wrap}button{background:#244d3e;color:#fff;border:0;border-radius:8px;padding:10px 18px;cursor:pointer}section{max-width:1250px;margin:28px auto;padding:24px;background:#fff;border:1px solid #d4ddd5;border-radius:14px}header{background:#244d3e;color:#fff;padding:22px;border-radius:12px;margin-bottom:18px}h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;color:#244d3e}p{margin:8px 0 14px}table{width:100%;border-collapse:collapse;margin:16px 0}th,td{border:1px solid #cbd8d0;padding:9px;vertical-align:middle}th{background:#244d3e;color:white;text-align:left}.ref td:first-child{width:25%;font-weight:bold;background:#e5efe7}.schedule td:first-child{width:20%;font-weight:bold}.schedule td:nth-child(2){width:42%}.schedule th:nth-child(n+3),.schedule td:nth-child(n+3){text-align:center;width:5.4%}.section td{background:#e3eee7;font-size:13px;font-weight:bold}.off{background:#eeefec;color:#9aa69d}.muted{color:#5f7065;font-size:13px}input[type=checkbox]{width:19px;height:19px;accent-color:#244d3e}input[type=date],input[type=text],textarea{font:inherit;padding:6px;border:1px solid #b8c8bd;border-radius:5px}textarea{width:100%;min-height:60px;resize:vertical}.tablewrap{overflow-x:auto}.schedule{min-width:800px}.meta{display:flex;gap:16px;flex-wrap:wrap}.daydate{font-weight:normal;font-size:12px;display:block}.notice{background:#f5eddc;border-left:4px solid #bb9c59;padding:12px 16px}@media print{@page{size:A4 landscape;margin:8mm}body{font-size:8.5pt;background:#fff}.toolbar{display:none}section{padding:0;border:0;margin:0;border-radius:0;break-after:page;max-width:none}section:last-child{break-after:auto}header{padding:10px 14px;margin-bottom:8px}h1{font-size:19pt}h2{font-size:10pt}p{margin:4px 0 8px}td,th{padding:4px 6px}.schedule{min-width:0}table{margin:8px 0}input[type=checkbox]{width:11px;height:11px}textarea{min-height:25px}.muted,.section td,.daydate{font-size:8pt}.tablewrap{overflow:visible}.notice{padding:6px 10px}input[type=date],input[type=text]{padding:2px}.toolbar+section{break-before:auto}tr{break-inside:avoid}}'''
def ht(heads,data,cl='ref'):
 return '<div class="tablewrap"><table class="'+cl+'">'+('<thead><tr>'+''.join('<th>'+escape(x)+'</th>'for x in heads)+'</tr></thead>' if heads else '')+'<tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>'for x in r)+'</tr>'for r in data)+'</tbody></table></div>'
def hs(title,sub):return '<section><header><h1>'+escape(title)+'</h1>'+escape(sub)+'</header>'
s='<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Восстановление - первые 30 дней</title><style>'+css+'</style><div class="toolbar"><button onclick="window.print()">Печать</button><a href="../output/pdf/recovery-tracker-30-days-v9.pdf">PDF для печати</a></div>'
s+=hs('Восстановление · памятка','Порядок приёма в течение дня. Один вариант каждого средства.')
s+='<div class="meta"><label>Дата начала <input type="date" id="start" data-save="start" aria-label="Дата начала восстановления"></label></div><p>'+escape(intro)+'</p><p>'+escape(base_rule)+'</p>'
s+='<div class="memo-grid">'
for column in [groups[:2],groups[2:]]:
 s+='<div>'
 for title,entries in column:
  s+='<h2>'+escape(title)+'</h2>'+ht([],[(name,desc)for key,name,desc,start in entries])
 s+='</div>'
s+='</div><p>Хлорелла: порция 3 г после постепенного введения, с водой.</p><p>'+escape(enzyme_note)+'</p><p>'+escape(courses)+'</p></section>'

checks=0
for idx,days in enumerate(weeks):
 s+=hs(f'Восстановление · дни {days[0]}-{days[-1]}','Одна отметка - один приём. Продолжение базы - без докупки. Грибной блок - на отдельном листе.')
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
 s+='</tbody></table></div>'
 s+='</section>'

s+=hs('Фунготерапия · с 15-го дня восстановления','Подбираем под задачу: все позиции или 2-3 на выбор. Отмечайте выбранные позиции.')
s+='<h2>'+escape(fungi_guide_title)+'</h2><div class="fungi-guide">'+''.join('<p><strong>'+escape(name)+':</strong> '+escape(task)+'</p>'for name,task in fungi_guide)+'</div><p class="muted">'+escape(fungi_guide_note)+'</p><p class="muted"><a href="'+medical_note_url+'">Медицинская справка: MSK About Herbs - AHCC</a></p>'
s+=ht(['Когда принимать','Препарат','Один приём'],[(when,name,dose)for key,when,name,dose in fungi_schedule])
s+='<p>Дозы относятся к указанным формам препаратов.</p><p class="notice">'+escape(reishi_note)+'</p><div class="tablewrap"><table><tr><th>Препарат</th>'+''.join('<th>'+str(d)+'</th>'for d in range(15,31))+'</tr>'
for key,name in fungi_checks:
 s+='<tr><td>'+escape(name)+'</td>'+''.join(f'<td><input type="checkbox" data-save="{key}-{d}" aria-label="{escape(name)}: день {d}"></td>'for d in range(15,31))+'</tr>'
s+='</table></div><p>Одна отметка - один приём из расписания выше. Отмечайте только выбранные позиции.</p><p>Базовый грибной курс - 1,5 месяца; расширенный - 3 месяца. AHCC - 8-12 недель.</p></section>'

s+='''<script>
const prefix='recovery30-20261104-v9-';
function dates(){const v=document.getElementById('start').value;document.querySelectorAll('[data-day]').forEach(el=>{if(!v){el.textContent='__.__';return}const a=v.split('-').map(Number);const d=new Date(a[0],a[1]-1,a[2]+Number(el.dataset.day)-1);el.textContent=String(d.getDate()).padStart(2,'0')+'.'+String(d.getMonth()+1).padStart(2,'0')})}
document.querySelectorAll('[data-save]').forEach(el=>{try{const v=localStorage.getItem(prefix+el.dataset.save);if(v!==null){if(el.type==='checkbox')el.checked=v==='1';else el.value=v}}catch(e){}el.addEventListener(el.type==='checkbox'?'change':'input',()=>{try{localStorage.setItem(prefix+el.dataset.save,el.type==='checkbox'?(el.checked?'1':'0'):el.value)}catch(e){}if(el.id==='start')dates()})});dates();
</script></html>'''
HTML.write_text(s)
print(OUT);print(HTML);print('Pages',TOTAL,'weekly_checkboxes',checks,'fungi_checkboxes',len(fungi_checks)*16)
