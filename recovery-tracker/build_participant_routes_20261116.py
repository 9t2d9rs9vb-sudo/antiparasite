"""Two plain-language recovery routes, with explicit product/label alternatives."""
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
AUDIT=ROOT/'audit/recovery-routes-2026-11-16'
W,H=landscape(A4);M=23;CW=W-2*M
FOREST='#214f40';MID='#386b59';INK='#293f36';LINE='#c9d8d0';PAPER='#faf7f2'
TINT=['#e4efe8','#e4edf1','#ece7f0','#f2eadb']
for name,filename in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+filename))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')

styles={
 'body':ParagraphStyle('body',fontName='Body',fontSize=9.2,leading=12,textColor=HexColor(INK)),
 'small':ParagraphStyle('small',fontName='Body',fontSize=8.3,leading=10.3,textColor=HexColor(INK)),
 'tiny':ParagraphStyle('tiny',fontName='Body',fontSize=7.2,leading=9.1,textColor=HexColor(INK)),
 'row':ParagraphStyle('row',fontName='Body',fontSize=8.7,leading=10.6,textColor=HexColor(INK)),
 'bold':ParagraphStyle('bold',fontName='Bold',fontSize=8.7,leading=10.6,textColor=HexColor(INK)),
 'label':ParagraphStyle('label',fontName='Bold',fontSize=10.2,leading=12.7,textColor=HexColor(FOREST)),
 'head':ParagraphStyle('head',fontName='Bold',fontSize=8.1,leading=10.3,textColor=white),
 'day':ParagraphStyle('day',fontName='Bold',fontSize=7.6,leading=10.4,textColor=white,alignment=1),
}
S=json.loads((ROOT/'audit/recovery-check-2026-11-15/review-sources.json').read_text())
S['lecpowder']='https://www.nowfoods.com/products/supplements/sunflower-lecithin-pure-powder'
CHAT='https://t.me/c/3932056904/2234'

def p(text,style='body',rich=False):
    return Paragraph(text if rich else escape(text).replace('\n','<br/>'),styles[style])

def brand(label,key):
    return '<link href="'+S[key]+'" color="'+INK+'">'+escape(label)+'</link>'


class Writer:
    def __init__(self,path,route):
        self.path=path;self.route=route;self.c=canvas.Canvas(str(path),pagesize=(W,H))
        self.c.setTitle('Восстановление - '+('без отдельного курса ивермектина' if route=='without' else 'после отдельного курса ивермектина'))
        self.c.setAuthor('Памятка участницам второго потока')
        self.c.setSubject('Два маршрута восстановления и варианты препаратов. Редакция 16.11.2026.')
        self.layout=[];self.checks=[]

    def para(self,text,x,top,width,style='body',rich=False):
        obj=p(text,style,rich);_,height=obj.wrap(width,1000)
        assert top-height>25,(self.c.getPageNumber(),text[:70],top-height)
        obj.drawOn(self.c,x,top-height)
        self.layout.append(dict(page=self.c.getPageNumber(),kind='paragraph',bottom=round(top-height,2)))
        return top-height

    def header(self,title,subtitle,page,week=False):
        c=self.c;c.setFillColor(HexColor(PAPER));c.rect(0,0,W,H,fill=1,stroke=0)
        c.setFillColor(HexColor(FOREST));c.roundRect(M,H-87,CW,64,12,fill=1,stroke=0)
        max_title_width=CW-(215 if week else 28)
        fs=19.5
        while pdfmetrics.stringWidth(title,'Bold',fs)>max_title_width:fs-=.3
        c.setFillColor(white);c.setFont('Bold',fs);c.drawString(M+14,H-49,title)
        c.setFont('Body',9.1);c.drawString(M+14,H-71,subtitle)
        if week:
            x=W-M-198;c.setFillColor(white);c.roundRect(x,H-77,184,44,7,fill=1,stroke=0)
            c.setFillColor(HexColor(FOREST));c.setFont('Bold',8.3)
            c.drawString(x+10,H-49,'Неделя № ______')
            c.drawString(x+10,H-65,'Дни восстановления: ____ - ____')
        c.setFillColor(HexColor(INK));c.setFont('Body',7)
        route_label='Без отдельного ивермектина' if self.route=='without' else 'После отдельного курса ивермектина'
        c.drawString(M,14,route_label+' | Второй поток | 16.11.2026')
        c.drawRightString(W-M,14,str(page)+' / 4')

    def table(self,data,widths,top,heights=None,extra=None,x=M):
        t=Table(data,colWidths=widths,rowHeights=heights)
        t.setStyle(TableStyle([
            ('BACKGROUND',(0,0),(-1,-1),white),('GRID',(0,0),(-1,-1),.4,HexColor(LINE)),
            ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),
            ('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),
            ('BOTTOMPADDING',(0,0),(-1,-1),5),
        ]+(extra or [])))
        _,height=t.wrap(sum(widths),1000);bottom=top-height
        assert bottom>=29,(self.c.getPageNumber(),'table overflow',bottom)
        t.drawOn(self.c,x,bottom)
        self.layout.append(dict(page=self.c.getPageNumber(),kind='table',bottom=round(bottom,2),rows=len(data)))
        return bottom

    def card(self,title,text,x,top,width,color=TINT[0],style='small'):
        a=p(title,'label');b=p(text,style)
        _,ha=a.wrap(width-22,1000);_,hb=b.wrap(width-22,1000)
        height=ha+hb+27;bottom=top-height
        assert bottom>27,(title,bottom)
        self.c.setFillColor(HexColor(color));self.c.roundRect(x,bottom,width,height,8,fill=1,stroke=0)
        a.drawOn(self.c,x+11,top-10-ha);b.drawOn(self.c,x+11,top-16-ha-hb)
        self.layout.append(dict(page=self.c.getPageNumber(),kind='card',bottom=round(bottom,2)))
        return bottom

    def weekly(self,groups,top):
        widths=[90,177,CW-267-7*35]+[35]*7
        data=[[p('КОГДА / ВАРИАНТ','head'),p('ПРЕПАРАТ','head'),p('ОДИН ПРИЁМ','head')]+[p('ДЕНЬ __\n__.__','day') for _ in range(7)]]
        heights=[30];sections=[];check_rows=[]
        for group_index,(title,entries) in enumerate(groups):
            sections.append((len(data),group_index));data.append([p(title,'bold')]+['']*9);heights.append(17)
            for key,when,name,dose in entries:
                cells=[p(when,'row'),p(name,'bold',True),p(dose,'row')]+['']*7
                height=max(23,max(cells[j].wrap(widths[j]-14,1000)[1] for j in range(3))+8)
                check_rows.append((len(data),key));data.append(cells);heights.append(height)
        extra=[('BACKGROUND',(0,0),(-1,0),HexColor(MID)),('TOPPADDING',(0,0),(-1,-1),3),
               ('BOTTOMPADDING',(0,0),(-1,-1),3),('LEFTPADDING',(3,0),(-1,0),1),('RIGHTPADDING',(3,0),(-1,0),1)]
        for row,gi in sections:
            extra += [('SPAN',(0,row),(-1,row)),('BACKGROUND',(0,row),(-1,row),HexColor(TINT[gi%4]))]
        bottom=self.table(data,widths,top,heights,extra)
        self.c.setLineWidth(.8);self.c.setStrokeColor(HexColor('#477a63'))
        for row,key in check_rows:
            cy=top-sum(heights[:row])-heights[row]/2
            for day in range(7):
                x=M+sum(widths[:3])+35*(day+.5)
                self.c.roundRect(x-4,cy-4,8,8,1.1,fill=0,stroke=1)
                self.checks.append(dict(page=self.c.getPageNumber(),row=key,day_column=day+1))
        return bottom

    def end(self):self.c.showPage()


BASE=[
 ('ЗАВТРАК - ВО ВРЕМЯ ЕДЫ',[
  ('probielle','Дни 1-30','Probielle Bio','1 капсула.'),
  ('daigo','Одна фасовка',brand('DAIGO','daigo'),'10 мл: 1 саше по 10 мл ИЛИ 2 саше по 5 мл. Развести в воде.'),
  ('lec-caps','Один лецитин',brand('NOW Sunflower Lecithin 1200 мг - капсулы','lec'),'2 капсулы.'),
  ('lec-powder','Один лецитин',brand('NOW Sunflower Lecithin Pure Powder - порошок','lecpowder'),'10 г порошка по этикетке этой формы. Отмерять по весу; смешать с пищей или напитком.'),
  ('art-solgar','Один артишок',brand('Solgar Artichoke - российская инструкция','solgar'),'3 капсулы за один приём.'),
  ('art-nw-am','Один артишок',brand('Nature’s Way Artichoke','artnw'),'2 капсулы.'),
  ('tudca250-am','Одна сила капсулы',brand('TUDCA ALLMAX 250 мг','allmax'),'1 капсула утром. Второй приём - с ужином.'),
  ('tudca500','Одна сила капсулы',brand('TUDCA Nutricost 500 мг','nutricost'),'1 капсула утром. Вечернюю строку 250 мг зачеркните.'),
  ('chlorella','Порция 3 г','Хлорелла - выберите свою форму','NOW 1000 мг: 3 табл.; NOW/Sun 500 мг: 6 табл.; Sun A 200 мг: 15 табл. После постепенного введения.'),
 ]),
 ('ОБЕД - ВО ВРЕМЯ ЕДЫ',[
  ('art-nw-lunch','Только Nature’s Way',brand('Nature’s Way Artichoke','artnw'),'2 капсулы. Для Solgar обеденная строка не используется.'),
 ]),
 ('УЖИН - ВО ВРЕМЯ ЕДЫ',[
  ('tudca250-pm','Только 250 мг',brand('TUDCA ALLMAX 250 мг','allmax'),'1 капсула. Для формы 500 мг эта строка не используется.'),
 ]),
]

ASH_ENZYMES=[
 ('АШВАГАНДА - LIFE EXTENSION 125 МГ: ДВА ПРИЁМА НАТОЩАК',[
  ('life-am','Утро\nДо завтрака',brand('Life Extension Optimized Ashwagandha 125 мг','life'),'1 капсула натощак.'),
  ('life-pm','Вечер\nДо ужина',brand('Life Extension Optimized Ashwagandha 125 мг','life'),'1 капсула натощак.'),
 ]),
 ('АШВАГАНДА - NOW 450 МГ: ОТМЕТЬТЕ ВАРИАНТ [ ] 2 ИЛИ [ ] 3 ПРИЁМА В ДЕНЬ',[
  ('now-am','Утро',brand('NOW Ashwagandha 450 мг','nowash'),'1 капсула.'),
  ('now-day','Вариант 3 приёма\nДень',brand('NOW Ashwagandha 450 мг','nowash'),'1 капсула. В варианте 2 приёма дневную строку зачеркните.'),
  ('now-pm','Вечер',brand('NOW Ashwagandha 450 мг','nowash'),'1 капсула.'),
 ]),
 ('АШВАГАНДА - SWANSON FULL SPECTRUM 450 МГ: [ ] 1 ИЛИ [ ] 2 ПРИЁМА В ДЕНЬ',[
  ('swanson-am','Утро',brand('Swanson Full Spectrum Ashwagandha 450 мг','swanson'),'2 капсулы с водой.'),
  ('swanson-pm','Вариант 2 приёма\nВечер',brand('Swanson Full Spectrum Ashwagandha 450 мг','swanson'),'2 капсулы с водой. В варианте 1 приём вечернюю строку зачеркните.'),
 ]),
 ('ФЕРМЕНТЫ ENZYMEDICA - ВЕЧЕРОМ НАТОЩАК, ЧЕРЕЗ 3-4 ЧАСА ПОСЛЕ ПОСЛЕДНЕЙ ЕДЫ',[
  ('immune','Вечер','Immune Defense','1 капсула.'),
  ('candidase','Вечер','Candidase','1 капсула.'),
  ('repair','Вечер','Repair Gold','1 капсула.'),
  ('mucostop','Дополнительная\nпозиция','MucoStop','1 капсула. Ненужную строку зачеркните.'),
 ]),
]

EXTRA=[
 ('КОЛЛАГЕН - С 15-ГО ДНЯ, УТРОМ НАТОЩАК С ВОДОЙ. ОСТАВЬТЕ ОДИН ВАРИАНТ',[
  ('meiji','Один коллаген',brand('Meiji Amino Collagen Premium','meiji'),'7 г порошка: 5 г коллагена в порции.'),
  ('shiseido','Один коллаген',brand('Shiseido The Collagen Powder','shiseido'),'6 г порошка: 5 г коллагена в порции.'),
  ('dhc','Один коллаген',brand('DHC Collagen - таблетки','dhc'),'6 таблеток: 2,05 г коллагена в порции. Не увеличивать число таблеток до эквивалента 5 г.'),
 ]),
 ('ГРИБНОЙ БЛОК - С 15-ГО ДНЯ. ЗАЧЕРКНИТЕ НЕВЫБРАННЫЕ ПОЗИЦИИ',[
  ('ahcc','Утро\nДо завтрака',brand('AHCC Kinoko Gold 500 мг','ahcc'),'2 капсулы по 500 мг.'),
  ('chaga','Завтрак\nС едой',brand('Chaga Host Defense','chaga'),'2 капсулы по 500 мг.'),
  ('reishi-am','Между завтраком\nи обедом',brand('Reishi Nature’s Answer - жидкий','reishi'),'1 мл с водой.'),
  ('turkey','Обед\nС едой',brand('Turkey Tail Host Defense','turkey'),'2 капсулы по 500 мг.'),
  ('reishi-day','Между обедом\nи ужином',brand('Reishi Nature’s Answer - жидкий','reishi'),'1 мл с водой.'),
  ('reishi-pm','Вечер\nОтдельно от еды',brand('Reishi Nature’s Answer - жидкий','reishi'),'1 мл с водой. За день три приёма по 1 мл, всего 3 мл.'),
 ]),
]


def make(route,path):
    w=Writer(path,route);c=w.c
    subtitle=('Без отдельного курса ивермектина' if route=='without' else 'После отдельного курса ивермектина')
    w.header('ВОССТАНОВЛЕНИЕ',subtitle+' | Выбор препаратов и календарь',1)
    y=H-101
    if route=='without':
        y=w.card('ВАШ ПОРЯДОК ЭТАПОВ','Завершение активной чистки → следующий день = день 1 восстановления. '
                 'Коллаген и выбранные грибы начинаются с 15-го дня восстановления.',M,y,CW,TINT[0])-8
        y=w.para('Активная чистка завершена: __.__.____     День 1 восстановления: __.__.____     День 15: __.__.____',M,y,CW,'small')-10
    else:
        y=w.card('ВАШ ПОРЯДОК ЭТАПОВ','Активная чистка → отдельный курс ивермектина целиком, включая перерывы → '
                 'следующий день после завершения курса = день 1 восстановления. Коллаген и грибы - с дня 15 восстановления.',M,y,CW,TINT[1])-8
        y=w.para('Отдельный курс завершён: __.__.____     День 1 восстановления: __.__.____     День 15: __.__.____',M,y,CW,'small')-5
        y=w.para('Эти листы используются после окончания отдельного курса. Дозы и график самого ивермектина находятся в отдельном листе лечения.',M,y,CW,'tiny')-8

    y=w.para('ВЫБЕРИТЕ СВОИ УПАКОВКИ ОДИН РАЗ',M,y,CW,'label')-5
    choices=[
      ('Ашваганда','[ ] Life Extension 125 мг     [ ] NOW 450 мг     [ ] Swanson Full Spectrum 450 мг'),
      ('Лецитин','[ ] NOW Sunflower 1200 мг, капсулы     [ ] NOW Sunflower Pure Powder, порошок'),
      ('Артишок','[ ] Solgar, российская инструкция     [ ] Nature’s Way'),
      ('TUDCA','[ ] ALLMAX 250 мг в капсуле     [ ] Nutricost 500 мг в капсуле'),
      ('Хлорелла','[ ] NOW 1000 мг     [ ] NOW 500 мг     [ ] Sun 500 мг     [ ] Sun A 200 мг'),
      ('Коллаген','[ ] Meiji Premium     [ ] Shiseido Powder     [ ] DHC, таблетки'),
      ('Грибные позиции','[ ] AHCC Gold     [ ] Chaga     [ ] Turkey Tail     [ ] Reishi Nature’s Answer'),
      ('Ферменты Enzymedica','[ ] Immune Defense     [ ] Candidase     [ ] Repair Gold     [ ] MucoStop'),
    ]
    data=[[p('ГРУППА','head'),p('ВАШ ВАРИАНТ','head')]]+[[p(a,'bold'),p(b,'small')]for a,b in choices]
    y=w.table(data,[145,CW-145],y,extra=[('BACKGROUND',(0,0),(-1,0),HexColor(MID))])-9
    y=w.para('Для ашваганды, лецитина, артишока, TUDCA, хлореллы и коллагена оставьте по одному варианту. '
             'В грибном и ферментном блоках отметьте выбранные средства. Остальные строки на недельных листах зачеркните.',M,y,CW,'small')-10

    half=(CW-12)/2
    a=w.card('КАК ПОЛЬЗОВАТЬСЯ ЛИСТАМИ',
             'Лист 2 - питание и база. Лист 3 - выбранная ашваганда и вечерние ферменты. '
             'Лист 4 - коллаген и грибы с дня 15. Впишите дни восстановления и даты. Одна клетка - один приём.',M,y,half,TINT[0])
    b=w.card('ПЕРВЫЕ 30 ДНЕЙ',
             'Листы 2 и 3: по 5 копий на дни 1-7, 8-14, 15-21, 22-28 и 29-30. '
             'Лист 4: 3 копии на дни 15-21, 22-28 и 29-30. В последней неделе зачеркните лишние столбцы.',M+half+12,y,half,TINT[3])
    y=min(a,b)-10
    y=w.para('ДАТЫ ЗАВЕРШЕНИЯ БАЗЫ - ЗАПОЛНИТЬ ДО НАЧАЛА',M,y,CW,'label')-4
    y=w.para('Артишок: __.__.____   TUDCA: __.__.____   Ашваганда: __.__.____   Хлорелла: __.__.____   Лецитин: __.__.____',M,y,CW,'small')-5
    y=w.para('Даты завершения и кратность из диапазонов фиксируют с врачом до старта. Окончание банки не задаёт срок курса. '
             'Эти листы помогают учитывать приёмы, но не заменяют проверку совместимости препаратов.',M,y,CW,'tiny')
    w.end()

    w.header('ЕЖЕДНЕВНАЯ ОСНОВА','Оставьте строки своих упаковок, остальные зачеркните',2,True)
    y=w.para('Ашваганда и ночные Enzymedica находятся на листе 3. Альтернативы одного препарата не складываются: '
             'капсулы и порошок лецитина, разные формы TUDCA и артишока - это отдельные варианты.',M,H-100,CW,'small')-8
    y=w.weekly(BASE,y)-9
    y=w.para('TUDCA: два приёма по 250 мг ИЛИ один по 500 мг дают одинаковые 500 мг в сутки в схеме потока. '
             'Для хлореллы здесь показана порция 3 г после постепенного введения; ранее переносимую меньшую дозу не повышают ради таблицы.',M,y,CW,'small')-6
    y=w.para('Лецитин NOW: 2 капсулы и 10 г порошка - разные порции разных форм. Порошок 10 г относится только к указанному Pure Powder. '
             'Новые позиции не добавляют автоматически вместо уже выбранного варианта.',M,y,CW,'tiny')
    w.end()

    w.header('АШВАГАНДА И ВЕЧЕРНИЕ ФЕРМЕНТЫ','Выберите один бренд ашваганды и одну его кратность',3)
    y=w.para('Кратность: Life Extension - 2 приёма; NOW - [ ] 2 или [ ] 3; Swanson - [ ] 1 или [ ] 2. '
             'Дневной приём NOW и второй приём Swanson относятся только к отмеченному варианту. Ненужные строки зачеркните.',M,H-100,CW,'small')-8
    y=w.weekly(ASH_ENZYMES,y)-9
    y=w.para('Для Life Extension натощак указано производителем. Для NOW и Swanson инструкция не задаёт связь с едой; '
             '«утро / день / вечер» здесь распределяет выбранное число приёмов. Пустые клетки не означают необходимость повысить дозу.',M,y,CW,'small')-6
    y=w.para('Ферменты продолжаются на восстановлении и весь выбранный грибной курс, включая дни после 30-го. '
             'Без грибного блока заранее впишите дату завершения ферментов: __.__.____. MucoStop - отдельная дополнительная позиция.',M,y,CW,'tiny')
    w.end()

    w.header('КОЛЛАГЕН И ГРИБНОЙ БЛОК','С 15-го дня восстановления | Дни 15-30: 16 календарных дней',4,True)
    y=w.para('Из трёх строк коллагена оставьте одну. В грибном блоке оставьте выбранные позиции. '
             'Другие формы рейши, чаги и AHCC требуют своей этикетки - миллилитры и капсулы между ними не переносятся.',M,H-100,CW,'small')-8
    y=w.weekly(EXTRA,y)-10
    half=(CW-12)/2
    a=w.card('СРОКИ КУРСОВ',
             'Probielle Bio - первый месяц восстановления; ранний старт не запускает повторный месяц автоматически. '
             'DAIGO - 3 месяца. Коллаген - 3 месяца от своего старта. '
             'Грибной курс - 1,5 или 3 месяца от старта; AHCC - 8-12 недель. Листы можно повторять с новыми датами.',M,y,half,TINT[0])
    b=w.card('РЕЙШИ: ОТМЕРЯЙТЕ МИЛЛИЛИТРЫ',
             'Встряхните флакон Nature’s Answer и отмерьте 1 мл. Одна полная пипетка не равна автоматически 1 мл. '
             'Три приёма между едой - режим этой формы. Он не означает 3 мл за один вечерний приём.',M+half+12,y,half,TINT[3])
    y=min(a,b)-8
    y=w.para('Старт с дня 15 сохранён из '+
             '<link href="'+CHAT+'" color="'+MID+'"><u>памятки второго потока от 04.11</u></link>. '
             'Названия производителей в таблицах открывают инструкции конкретных форм. '
             '30 дней трекера не означают окончание всех курсов.',M,y,CW,'tiny',True)-5
    y=w.para('Сбор №68-а, осина, чёрный орех, полынь/Artemisia & Clove, масло чёрного тмина и Энтеросгель '
             'относятся к завершённой активной фазе и в эти листы не входят. Другие лекарственные назначения ведутся отдельно.',M,y,CW,'tiny')
    w.end();w.c.save()
    return dict(route=route,path=str(path),pages=4,checkboxes=len(w.checks),
                checkboxes_by_page={str(n):sum(x['page']==n for x in w.checks) for n in range(1,5)},
                layout=w.layout)


outputs=[]
for route,filename in [
 ('without','Восстановление - без отдельного курса ивермектина - 16.11.2026.pdf'),
 ('after','Восстановление - после отдельного курса ивермектина - 16.11.2026.pdf'),
]:
    path=ROOT/'output/pdf'/filename
    outputs.append(make(route,path))
(AUDIT/'build.json').write_text(json.dumps(dict(outputs=outputs,sources=S),ensure_ascii=False,indent=2))
print(json.dumps([dict(path=o['path'],pages=o['pages'],checkboxes=o['checkboxes'],min_bottom=min(x['bottom']for x in o['layout']))for o in outputs],ensure_ascii=False,indent=2))
