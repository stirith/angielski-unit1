"""Generuje mapy-mysli.html (3 strony A4 poziomo): dni tygodnia, do/play, jak często.
Uruchom: python3 generuj-mapy.py, potem wydrukuj do PDF (Chrome headless --print-to-pdf)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'mapy-mysli.html'
W, H = 1090, 740  # obszar mapy w px (A4 poziomo minus marginesy)

CSS = """
@page { size: A4 landscape; margin: 8mm; }
* { box-sizing: border-box; }
body { margin: 0; font: 15px/1.35 "Helvetica Neue", Helvetica, Arial, sans-serif; color: #15172a; }
.page { position: relative; width: %dpx; height: %dpx; break-after: page; overflow: hidden; }
.page:last-child { break-after: auto; }
svg { position: absolute; inset: 0; }
.title { position: absolute; left: 0; top: 0; font-size: 13px; color: #666; letter-spacing: .06em; text-transform: uppercase; }
.center { position: absolute; transform: translate(-50%%, -50%%); text-align: center; color: #fff; background: #1f2a5a;
  border-radius: 999px; padding: 18px 30px; font-weight: 800; font-size: 26px; line-height: 1.15; box-shadow: 0 0 0 6px #f2b632; }
.center small { display: block; font-size: 15px; font-weight: 600; color: #f2d98a; margin-top: 3px; }
.card { position: absolute; background: #fff; border: 3px solid var(--c); border-radius: 18px; padding: 10px 14px 11px; }
.card h3 { margin: -10px -14px 8px; padding: 7px 14px; background: var(--c); color: #fff; font-size: 18px; border-radius: 14px 14px 0 0; }
.card h3 small { font-weight: 500; opacity: .9; font-size: 14px; }
.card ul { margin: 0; padding: 0; list-style: none; }
.card li { padding: 2px 0; }
.card li b { color: var(--c); }
.card .pl { color: #666; font-size: 13.5px; }
.card .ex { font-style: italic; font-size: 14px; color: #333; }
.bar { font-family: monospace; letter-spacing: 1px; color: #fff; margin-right: 8px; }
.tip { background: #fff7df; border-color: #f2b632; --c: #b8860b; }
""" % (W, H)

BLUE, RED, GREEN, ORANGE, PURPLE, TEAL, GOLD = '#1d5fbf', '#c8102e', '#2e8b57', '#d9731a', '#7b3fa0', '#138a8a', '#b8860b'


def page(title, center, cx, cy, cards):
    paths = []
    for c in cards:
        ax, ay = c['x'] + c['w'] / 2, c['y'] + c.get('h', 120) / 2
        mx = (cx + ax) / 2
        paths.append(f'<path d="M{cx},{cy} C{mx},{cy} {mx},{ay} {ax},{ay}" stroke="{c["c"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    out = [f'<div class="page"><svg width="{W}" height="{H}">{"".join(paths)}</svg><div class="title">{title}</div>']
    for c in cards:
        items = ''.join(f'<li>{li}</li>' for li in c['items'])
        cls = 'card tip' if c.get('tip') else 'card'
        out.append(f'<div class="{cls}" style="left:{c["x"]}px;top:{c["y"]}px;width:{c["w"]}px;--c:{c["c"]}"><h3>{c["t"]}</h3><ul>{items}</ul></div>')
    out.append(f'<div class="center" style="left:{cx}px;top:{cy}px">{center}</div></div>')
    return ''.join(out)


def pl(s):
    return f' <span class="pl">– {s}</span>'


days = page('Mapa myśli 1 · Unit 1 · Dni tygodnia', 'DAYS OF<br>THE WEEK<small>dni tygodnia</small>', 545, 345, [
    dict(x=10, y=30, w=330, h=230, c=BLUE, t='WEEKDAYS <small>dni powszednie (szkoła)</small>', items=[
        '<b>Monday</b>' + pl('poniedziałek'), '<b>Tuesday</b>' + pl('wtorek'), '<b>Wednesday</b>' + pl('środa'),
        '<b>Thursday</b>' + pl('czwartek'), '<b>Friday</b>' + pl('piątek')]),
    dict(x=750, y=40, w=330, h=150, c=GREEN, t='WEEKEND <small>sobota + niedziela</small>', items=[
        '<b>Saturday</b>' + pl('sobota'), '<b>Sunday</b>' + pl('niedziela'),
        '<span class="ex">I don\'t go to school at the weekend!</span>']),
    dict(x=10, y=455, w=360, h=210, c=RED, t='ON + dzień', items=[
        '<b>on</b> Monday' + pl('w poniedziałek'), '<b>on</b> Friday morning' + pl('w piątek rano'),
        '<b>on</b> a weekday' + pl('w dzień powszedni'), '<b>on</b> Sundays' + pl('w niedziele'),
        '<span class="ex">We have Maths on Monday.</span>']),
    dict(x=740, y=300, w=340, h=200, c=ORANGE, t='AT the weekend', items=[
        '<b>at</b> the weekend' + pl('w weekend'), '<span class="ex">At the weekend I go to the cinema.</span>',
        '<b>weekday</b> = Mon – Fri', '<b>weekend</b> = Sat + Sun']),
    dict(x=430, y=520, w=420, h=200, c=GOLD, tip=True, t='💡 Pamiętaj!', items=[
        'Dni tygodnia piszemy <b>wielką literą</b>: Monday, nie monday.',
        'Trudna pisownia: <b>We<u>dn</u>esday</b> (czyt. „łenzdej”), <b>T<u>hu</u>rsday</b>, <b>Tu<u>e</u>sday</b>.',
        'Pytanie: <span class="ex">What\'s your favourite day? – It\'s Friday!</span>']),
])

doplay = page('Mapa myśli 2 · Unit 1 · do czy play?', 'DO<br>or PLAY?<small>co robisz w wolnym czasie?</small>', 545, 330, [
    dict(x=10, y=30, w=360, h=250, c=BLUE, t='DO <small>sporty walki, taniec, zajęcia</small>', items=[
        '<b>do</b> judo' + pl('uprawiać judo'), '<b>do</b> karate' + pl('uprawiać karate'),
        '<b>do</b> ballet' + pl('tańczyć w balecie'), '<b>do</b> pottery' + pl('garncarstwo'),
        '<b>do</b> homework' + pl('odrabiać lekcje'), '<span class="ex">She does karate on Monday.</span>']),
    dict(x=720, y=30, w=360, h=250, c=RED, t='PLAY <small>gry z piłką i planszowe – bez THE</small>', items=[
        '<b>play</b> football' + pl('piłka nożna'), '<b>play</b> basketball' + pl('koszykówka'),
        '<b>play</b> tennis' + pl('tenis'), '<b>play</b> chess' + pl('szachy'),
        '<b>play</b> sports' + pl('uprawiać sporty'), '<span class="ex">We play chess after school.</span>']),
    dict(x=720, y=420, w=360, h=220, c=PURPLE, t='PLAY THE <small>instrumenty – zawsze z THE</small>', items=[
        '<b>play the</b> piano' + pl('na pianinie'), '<b>play the</b> guitar' + pl('na gitarze'),
        '<b>play the</b> drums' + pl('na perkusji'), '<b>play in a band</b>' + pl('grać w zespole'),
        '<span class="ex">Carla plays the guitar.</span>']),
    dict(x=10, y=430, w=440, h=230, c=GOLD, tip=True, t='💡 Jak zapamiętać?', items=[
        '<b>PLAY</b> = coś, w co się <b>gra</b> (piłka, plansza) albo <b>na czym</b> się gra (instrument).',
        '<b>DO</b> = sporty walki, taniec, zajęcia, przy których się „ćwiczy”.',
        'Pytanie: <span class="ex">Do you play the drums? – Yes, I do.</span>',
        '<span class="ex">Does your dad do karate? – No, he doesn\'t.</span>']),
])

often = page('Mapa myśli 3 · Unit 1 · Jak często?', 'HOW<br>OFTEN?<small>jak często?</small>', 545, 330, [
    dict(x=10, y=25, w=380, h=110, c=GREEN, t='<span class="bar">■■■■</span>ALWAYS <small>zawsze</small>', items=[
        '<span class="ex">I am <b>always</b> happy.</span>', '<span class="ex">We <b>always</b> have Art on Friday.</span>']),
    dict(x=10, y=180, w=380, h=110, c=TEAL, t='<span class="bar">■■■□</span>USUALLY <small>zwykle</small>', items=[
        '<span class="ex">Tom <b>usually</b> watches TV after dinner.</span>']),
    dict(x=10, y=335, w=380, h=110, c=BLUE, t='<span class="bar">■■□□</span>OFTEN <small>często</small>', items=[
        '<span class="ex">He is <b>often</b> late for school.</span>']),
    dict(x=700, y=25, w=380, h=110, c=ORANGE, t='<span class="bar">■□□□</span>SOMETIMES <small>czasami</small>', items=[
        '<span class="ex">We <b>sometimes</b> watch TV.</span>']),
    dict(x=700, y=180, w=380, h=110, c=RED, t='<span class="bar">□□□□</span>NEVER <small>nigdy</small>', items=[
        '<span class="ex">I <b>never</b> listen to music in class.</span>', 'bez don\'t: <i>I never eat fish.</i>']),
    dict(x=10, y=500, w=520, h=200, c=PURPLE, t='📍 Gdzie w zdaniu?', items=[
        '<b>PRZED</b> zwykłym czasownikiem:<br><span class="ex">I <b>often</b> play football. She <b>never</b> does homework.</span>',
        '<b>PO</b> am / is / are (be):<br><span class="ex">I am <b>always</b> happy. They are <b>sometimes</b> noisy.</span>']),
    dict(x=650, y=345, w=430, h=160, c=GOLD, tip=True, t='❓ Pytanie i odpowiedź', items=[
        '<span class="ex"><b>How often</b> do you play tennis?</span>',
        '<span class="ex">I <b>sometimes</b> play tennis. / <b>Every</b> Saturday.</span>',
        '<span class="ex"><b>How often</b> does she paint? – She <b>usually</b> paints at the weekend.</span>']),
    dict(x=580, y=545, w=500, h=150, c=GOLD, tip=True, t='💡 Pamiętaj!', items=[
        'Kolejność od najczęściej: <b>always → usually → often → sometimes → never</b>.',
        'Przy he/she/it czasownik nadal z <b>-s</b>: <span class="ex">Tom usually watch<b>es</b> TV.</span>']),
])

OUT.write_text(f'<!doctype html><html lang="pl"><head><meta charset="utf-8"><title>Mapy myśli – Unit 1</title><style>{CSS}</style></head>'
               f'<body>{days}{doplay}{often}</body></html>', encoding='utf-8')
print('ok', OUT.name)
