"""ใบงาน การเหนี่ยวนำไฟฟ้าสถิต (เติมรายละเอียดในรูป ไม่มีคำนวณ) 2 หน้า A4 → CH13-Induction-Worksheet.pdf"""
import os, json, base64, math
HERE = os.path.dirname(os.path.abspath(__file__))
G = {}
exec(open(os.path.join(HERE, 'figs.py'), encoding='utf8').read(), G)
T, arrow, plus, minus, ch, rod, ground, POS, NEG, INK, MUTED, METAL = (G[k] for k in ['T', 'arrow', 'plus', 'minus', 'ch', 'rod', 'ground', 'POS', 'NEG', 'INK', 'MUTED', 'METAL'])

def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

def cap(x, y, s, size=24):  # ป้ายภาพย่อย
    return T(x, y, s, size, INK, weight=600)

def stand(x, y, h=40):
    return f'<path d="M{x} {y}v{h}M{x-22} {y+h}h44" stroke="{MUTED}" stroke-width="4"/>'

def bar(x, y, w, h):  # ตัวนำทรงยาวว่างเปล่า
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="none" stroke="{INK}" stroke-width="2.4"/>' + stand(x + w / 2, y + h)

def ball(cx, cy, R, st=True):
    return f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2.4"/>' + (stand(cx, cy + R) if st else '')

def sep(x, y1, y2):
    return f'<path d="M{x} {y1}V{y2}" stroke="#D9D2C2" stroke-width="1.4"/>'

def escope(cx, top, s=1.0, leaf=None, lch=0):
    """อิเล็กโทรสโคป (ไม่มีสีพื้น) · leaf=None ไม่วาดแผ่นโลหะ ให้นักเรียนวาดเอง"""
    k = s; dr = 22 * k; yr = top + 128 * k
    o = f'<rect x="{cx-68*k:.1f}" y="{top+58*k:.1f}" width="{136*k:.1f}" height="{128*k:.1f}" rx="{9*k:.1f}" fill="none" stroke="{METAL}" stroke-width="2"/>'
    o += f'<rect x="{cx-12*k:.1f}" y="{top+52*k:.1f}" width="{24*k:.1f}" height="{15*k:.1f}" rx="3" fill="none" stroke="{MUTED}" stroke-width="1.6"/>'
    o += f'<path d="M{cx:.1f} {top+dr:.1f}V{yr:.1f}" stroke="{INK}" stroke-width="{3.4*k:.1f}"/>'
    o += f'<circle cx="{cx:.1f}" cy="{top:.1f}" r="{dr:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    o += f'<circle cx="{cx:.1f}" cy="{yr:.1f}" r="3" fill="{INK}"/>'
    if leaf is not None:
        a = math.radians(leaf); L = 52 * k
        for sg in (-1, 1):
            o += f'<path d="M{cx:.1f} {yr:.1f}L{cx+sg*L*math.sin(a):.1f} {yr+L*math.cos(a):.1f}" stroke="#C99A2E" stroke-width="{5*k:.1f}"/>'
            for j in range(abs(lch)):
                t = 0.45 + 0.4 * j / max(1, abs(lch) - 1)
                o += ch(cx + sg * (L * t * math.sin(a) + 10 * k * math.cos(a)), yr + L * t * math.cos(a), lch, 4.5)
    return o

F = {}
# ข้อ 1: ตัวนำเป็นกลาง + แท่งลบ / แท่งบวก
b = cap(200, 26, '(ก) แท่งประจุลบเข้าใกล้') + cap(600, 26, '(ข) แท่งประจุบวกเข้าใกล้')
b += rod(118, 92, 100, 180, -5, INK) + bar(140, 54, 220, 76)
b += rod(518, 92, 100, 180, 5, INK) + bar(540, 54, 220, 76)
b += sep(400, 10, 180)
F[1] = svg(800, 186, b)

# ข้อ 2: ลูกโป่งประจุลบใกล้ผนัง (โพลาไรเซชัน)
b = f'<ellipse cx="150" cy="104" rx="64" ry="78" fill="none" stroke="{POS}" stroke-width="2.4"/><path d="M150 182l-6 10h12z" fill="{POS}"/><path d="M150 192q-10 10 2 20" stroke="{MUTED}" stroke-width="1.6" fill="none"/>'
for k in range(7):
    a = math.radians(-70 + 140 * k / 6)
    b += minus(150 + 50 * math.cos(a), 104 + 62 * math.sin(a), 5)
b += T(150, 240, 'ลูกโป่ง (ประจุลบ)', 22, INK, weight=600)
b += f'<path d="M262 20V220" stroke="{INK}" stroke-width="2.6"/>' + T(410, 240, 'โมเลกุลที่ผิวผนัง (ฉนวน)', 22, INK, weight=600)
for r in range(4):
    for c in range(4):
        x, y = 310 + c * 64, 48 + r * 48
        b += f'<ellipse cx="{x}" cy="{y}" rx="24" ry="13" fill="none" stroke="{METAL}" stroke-width="1.6"/>'
b += f'<path d="M262 20H560V220H262" stroke="{METAL}" stroke-width="1.2" stroke-dasharray="4 4" fill="none"/>'
F[2] = svg(600, 246, b)

# ข้อ 3: อิเล็กโทรสโคปเป็นกลาง — แท่งบวกเข้าใกล้ / แท่งบวกแตะจานแล้วนำออก
b = cap(200, 246, '(ก) แท่งบวกอยู่ใกล้ (ไม่แตะ)') + cap(600, 246, '(ข) แท่งบวกแตะจานแล้วนำออก')
b += escope(220, 40, 0.9) + rod(186, 24, 84, 205, 4, INK, thick=12)
b += escope(600, 40, 0.9)
b += sep(400, 10, 250)
F[3] = svg(800, 256, b)

# ข้อ 4: อิเล็กโทรสโคปมีประจุลบ ทดสอบด้วยวัตถุ 3 แบบ
b = ''
for i, (t, sg) in enumerate([('(ก) แท่งลบเข้าใกล้', -1), ('(ข) แท่งบวกเข้าใกล้', 1), ('(ค) ลูกโลหะเป็นกลาง', 0)]):
    cx = 140 + i * 260
    b += escope(cx, 74, 0.82)
    if sg:
        b += rod(cx - 22, 56, 72, 205, 4 * sg, INK, thick=11)
    else:
        b += f'<circle cx="{cx-50}" cy="40" r="18" fill="none" stroke="{INK}" stroke-width="2.2"/>'
    b += cap(cx, 254, t, 20)
    if i: b += sep(cx - 130, 30, 262)
F[4] = svg(800, 262, b)

# ข้อ 5: ทำให้ทรงกลมมีประจุด้วยการเหนี่ยวนำ + ต่อสายดิน (แท่งบวก)
b = ''
for i, t in enumerate(['① นำแท่งเข้าใกล้', '② ต่อสายดิน', '③ ตัดสายดิน', '④ นำแท่งออก']):
    cx = 100 + i * 200
    b += cap(cx, 26, t, 19) + ball(cx + 10, 100, 42)
    if i < 3:
        b += rod(cx - 40, 100, 50, 180, 3, INK, thick=12)
    if i == 1:
        b += f'<path d="M{cx+52} 100H{cx+78}V140" stroke="{INK}" stroke-width="2" fill="none"/>' + ground(cx + 78, 140)
    if i == 2:
        b += f'<path d="M{cx+52} 100H{cx+66}M{cx+78} 118V140" stroke="{INK}" stroke-width="2" fill="none"/>' + ground(cx + 78, 140)
    if i: b += sep(cx - 100, 10, 190)
F[5] = svg(800, 192, b)

# ข้อ 6: ทรงกลมคู่ (แท่งลบเข้าใกล้ B ทางขวา)
b = ''
for i, (t, gap, rodon) in enumerate([('① แตะกัน แท่งลบเข้าใกล้', 0, True), ('② แยก A ออก (แท่งยังอยู่)', 18, True), ('③ นำแท่งออก', 18, False)]):
    cx = 130 + i * 270
    xa, xb = cx - 34 - gap / 2, cx + 30 + gap / 2
    b += cap(cx, 26, t, 19)
    b += ball(xa, 96, 32) + ball(xb, 96, 32)
    b += T(xa, 184, 'A', 20, MUTED, weight=600) + T(xb, 184, 'B', 20, MUTED, weight=600)
    if rodon:
        b += rod(xb + 46, 96, 40, 0, -3, INK, thick=12)
    if i: b += sep(cx - 135, 10, 186)
F[6] = svg(800, 192, b)

ITEMS = [
 (1, 'นำแท่งที่มีประจุเข้าใกล้ตัวนำที่เป็นกลางซึ่งวางบนขาฉนวน (ไม่แตะ) <b>วาดสัญลักษณ์ + และ −</b> ที่เกิดขึ้นบนตัวนำ และ<b>วาดลูกศร</b>แสดงทิศที่อิเล็กตรอนเคลื่อนที่',
  F[1], ['ประจุรวมของตัวนำในรูป (ก) และ (ข) เท่ากับ ........................ เพราะ', '']),
 (2, 'นำลูกโป่งประจุลบเข้าใกล้ผนัง <b>ใส่สัญลักษณ์ + และ −</b> ในโมเลกุลของผนังทุกโมเลกุล ให้แสดงการโพลาไรเซชัน',
  F[2], ['ลูกโป่งกับผนัง ดูดกัน / ผลักกัน (วงกลม) เพราะ', '']),
 (3, 'อิเล็กโทรสโคปเป็นกลาง <b>วาดแผ่นโลหะ</b> (กางหรือหุบ) และ<b>วาดสัญลักษณ์ประจุ</b>บนจานโลหะและแผ่นโลหะ ของแต่ละกรณี',
  F[3], ['ผลที่ต่างกันระหว่าง (ก) และ (ข) คือ', '']),
 (4, 'อิเล็กโทรสโคปมีประจุลบอยู่ก่อน นำวัตถุเข้าใกล้จานโลหะ (ไม่แตะ) (ก่อนทดสอบแผ่นโลหะกางอยู่) <b>วาดแผ่นโลหะ</b>ให้แสดงว่ากางมากขึ้นหรือหุบลง พร้อม<b>วาดประจุ</b>บนจานและแผ่นโลหะ',
  F[4], ['กรณีใดบ้างที่ทำให้แผ่นโลหะหุบลง ........................ จึงสรุปชนิดประจุได้แน่นอนจากกรณี', '']),
 (5, 'ทำให้ทรงกลมโลหะมีประจุโดยการเหนี่ยวนำด้วย<b>แท่งประจุบวก</b> <b>วาดประจุ</b>บนทรงกลมทุกขั้น และ<b>วาดลูกศร</b>แสดงทิศอิเล็กตรอนในขั้นที่ ②',
  F[5], ['สุดท้ายทรงกลมมีประจุ ........................ และแท่งเสียประจุหรือไม่ เพราะ']),
 (6, 'ทรงกลมโลหะ A และ B เหมือนกันบนขาฉนวน <b>วาดประจุ</b>บน A และ B ทุกขั้น',
  F[6], ['สุดท้าย A มีประจุ .................. B มีประจุ .................. ขนาดเปรียบเทียบกันได้ว่า', '']),
]

def ff(fam, w):
    css = ''
    for sub in ('thai', 'latin'):
        p = os.path.join(HERE, 'node_modules/@fontsource/%s/files/%s-%s-%d-normal.woff2' % (fam.lower(), fam.lower(), sub, w))
        css += "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}\n" % (fam, w, base64.b64encode(open(p, 'rb').read()).decode())
    return css
FONTS = ff('Sarabun', 400) + ff('Sarabun', 600) + ff('Kanit', 500) + ff('Kanit', 600) + ff('Prompt', 600) + ff('Prompt', 700)

FH = {1: 29, 2: 40, 3: 42, 4: 54, 5: 44, 6: 42}
def item(no, text, fig, answers):
    ans = ''.join(f'<div class="al"><span>{a}</span><i></i></div>' for a in answers)
    return f'<div class="q"><div class="qh"><span class="no">{no}.</span><div class="qt">{text}</div></div><div class="figw">{fig.replace('<svg ', '<svg style="height:%dmm" ' % FH[no], 1)}</div>{ans}</div>'

head = ('<div class="title"><h1>แบบฝึกหัด เรื่อง การเหนี่ยวนำไฟฟ้าสถิต</h1><span>วิชาฟิสิกส์ 4 (ว32202) ชั้น ม.5</span></div>'
        '<div class="who"><span>ชื่อ-สกุล</span><i style="flex:6"></i><span>ชั้น</span><i style="flex:.5"></i><span>/</span><i style="flex:.5"></i><span>เลขที่</span><i style="flex:.6"></i></div>'
        '<div class="fbox"><b>วิธีวาด</b><span>ประจุบวก <b class="p">+</b></span><span>ประจุลบ <b class="n">−</b></span><span>ทิศอิเล็กตรอน <b class="n">→ e⁻</b></span>'
        '<span class="tip">วาดเฉพาะประจุส่วนที่เกิน · จำนวนสัญลักษณ์ + และ − บนตัวนำที่เป็นกลางต้องเท่ากัน</span></div>')
pages = [ITEMS[0:3], ITEMS[3:6]]
body = ''
for pi, pq in enumerate(pages):
    body += '<section class="page">' + (head if pi == 0 else '') + ''.join(item(*q) for q in pq) + f'<div class="foot">{pi+1} / 2</div></section>'

HTML = '''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><style>
%s
@page{size:A4;margin:0;}
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:'Sarabun';color:#123A63;font-size:11.5pt;line-height:1.5;}
.page{width:210mm;height:297mm;padding:13mm 15mm 15mm;position:relative;page-break-after:always;display:flex;flex-direction:column;gap:4mm;}
.title{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #0B1F3A;padding-bottom:2mm;}
.title h1{font-family:'Prompt';font-weight:700;font-size:17pt;color:#0B1F3A;}
.title span{font-family:'Kanit';font-weight:500;font-size:11pt;}
.who{display:flex;align-items:flex-end;gap:2mm;font-family:'Kanit';font-weight:500;font-size:11pt;}
.who i{border-bottom:1.2px dashed #5B6B7C;height:5mm;}
.fbox{display:flex;flex-wrap:wrap;align-items:center;gap:2mm 6mm;border:1px solid #9DB5CC;border-radius:3mm;padding:2mm 5mm;font-size:10.5pt;}
.fbox b{font-family:'Kanit';font-weight:600;color:#1E6091;}
.fbox b.p{color:#E8654A;font-size:14pt;} .fbox b.n{color:#1E6091;font-size:13pt;}
.fbox .tip{color:#5B6B7C;font-size:10pt;flex-basis:100%%;}
.q{display:flex;flex-direction:column;gap:1.5mm;flex:1;justify-content:space-between;}
.qh{display:grid;grid-template-columns:7mm 1fr;gap:1mm;}
.no{font-family:'Prompt';font-weight:700;font-size:13pt;color:#1E6091;}
.figw svg{width:auto;max-width:100%%;display:block;margin:0 auto;}
.figw{padding:0 4mm;}
.al{display:flex;align-items:flex-end;gap:2mm;min-height:8.4mm;font-size:11pt;}
.al span{white-space:nowrap;} .al i{flex:1;border-bottom:.7pt solid rgba(91,124,156,.5);height:6mm;}
.foot{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font-family:'Kanit';font-size:9pt;color:#5B6B7C;}
</style></head><body>%s</body></html>''' % (FONTS, body)
open(os.path.join(HERE, 'ws13b.html'), 'w', encoding='utf8').write(HTML)

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + os.path.join(HERE, 'ws13b.html')); pg.wait_for_timeout(500)
    print('ล้น (px):', pg.evaluate("""()=>[...document.querySelectorAll('.page')].map(p=>{const r=p.getBoundingClientRect();const f=p.querySelector('.foot').getBoundingClientRect();const q=[...p.querySelectorAll('.q')].pop().getBoundingClientRect();return +(q.bottom-f.top).toFixed(0)})"""))
    pg.pdf(path=os.path.join(HERE, 'CH13-Induction-Worksheet.pdf'), format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'}, prefer_css_page_size=True)
    b.close()
