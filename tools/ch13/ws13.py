"""ใบงาน กฎของคูลอมบ์ (8 ข้อ 4 หน้า A4) → CH13-Coulomb-Worksheet.pdf"""
import os, json, base64, subprocess, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['figs.py']
G = {}
exec(open(os.path.join(HERE, 'figs.py'), encoding='utf8').read(), G)   # ใช้ฟังก์ชันวาดร่วมกับสไลด์
svg, T, qball, dim, arrow, POS, NEG, INK, MUTED, METAL, OK, SUN = (G[k] for k in ['svg', 'T', 'qball', 'dim', 'arrow', 'POS', 'NEG', 'INK', 'MUTED', 'METAL', 'OK', 'SUN'])

# ---------- รูป ----------
F = {}
F[1] = svg((420, 150), qball(110, 60, 1, 24, '+2.0 μC') + qball(310, 60, 1, 24, '+5.0 μC') + dim(110, 310, 128, '0.10 m'))
F[4] = svg((420, 200), T(210, 22, 'ก่อนแตะ', 15, MUTED, weight=600) + qball(110, 64, 1, 22, 'A +8.0 μC') + qball(310, 64, -1, 22, 'B −2.0 μC') + dim(110, 310, 124, '0.30 m')
            + T(210, 166, 'แตะกันแล้วแยกกลับไปวางที่เดิม', 15, INK, weight=600) + T(210, 190, 'แรงเปลี่ยนไปอย่างไร ?', 15, POS, weight=600))
b = f'<path d="M20 64H410" stroke="{METAL}" stroke-width="1.4" stroke-dasharray="5 5"/>'
b += qball(50, 64, 1, 20, 'A +3.0 μC') + qball(260, 64, -1, 20, 'B −2.0 μC') + qball(380, 64, 1, 20, 'C +4.0 μC')
b += dim(50, 260, 130, '0.30 m') + dim(260, 380, 130, '0.20 m')
F[5] = svg((430, 150), b)
ox, oy = 150, 190
b = f'<path d="M{ox} {oy-140}V{oy}H{ox+210}" stroke="{METAL}" stroke-width="1.4" stroke-dasharray="5 5" fill="none"/>'
b += qball(ox, oy - 140, 1, 18) + T(ox + 26, oy - 134, 'A +4.0 μC', 15, INK, 'start', 600)
b += qball(ox + 210, oy, -1, 20) + T(ox + 210, oy + 40, 'B −12 μC', 15, INK, weight=600)
b += qball(ox, oy, 1, 15) + T(ox - 10, oy + 36, 'O : q₀ = +2.0 μC', 15, INK, weight=600)
b += f'<path d="M{ox+14} {oy}V{oy-14}H{ox}" stroke="{MUTED}" stroke-width="1.4" fill="none"/>'
b += f'<path d="M{ox-40} {oy-140}h12M{ox-40} {oy}h12M{ox-34} {oy-140}V{oy}" stroke="{MUTED}" stroke-width="1.6"/>' + T(ox - 44, oy - 66, '0.20 m', 15, INK, 'end', 600)
b += dim(ox, ox + 210, oy + 70, '0.30 m')
F[7] = svg((440, 290), b)
b = f'<path d="M20 64H420" stroke="{METAL}" stroke-width="1.4" stroke-dasharray="5 5"/>'
b += qball(60, 64, 1, 24, 'q₁ = +4.0 μC') + qball(240, 64, -1, 18, 'q₂ = −1.0 μC') + dim(60, 240, 132, '0.30 m')
b += f'<circle cx="380" cy="64" r="9" fill="none" stroke="{SUN}" stroke-width="2.4" stroke-dasharray="3 3"/>' + T(380, 36, 'P ?', 16, '#B07A00', weight=700)
F[8] = svg((440, 156), b)

# ---------- สมการในกล่องสูตร ----------
E = {'f': 'F = k\\,\\dfrac{q_1q_2}{r^2}', 'k': 'k = 9.0\\times10^{9}\\ \\mathrm{N\\,m^2/C^2}',
     'u': '1\\ \\mu\\mathrm{C}=10^{-6}\\ \\mathrm{C}\\qquad e=1.6\\times10^{-19}\\ \\mathrm{C}'}
out = subprocess.run(['node', os.path.join(HERE, 'render.mjs')], input=json.dumps(E), capture_output=True, text=True, cwd=HERE)
EQ = json.loads(out.stdout)

# ---------- โจทย์ ----------
Q = [
 (1, 'easy', 'จุดประจุ +2.0 μC และ +5.0 μC วางห่างกัน 0.10 m จงหาขนาดของแรงไฟฟ้าระหว่างประจุทั้งสอง และบอกว่าเป็นแรงดูดหรือแรงผลัก', F[1], 6),
 (2, 'easy', 'จุดประจุสองจุดวางห่างกัน 0.30 m ออกแรงกระทำต่อกัน 1.6 N ถ้าประจุจุดหนึ่งมีขนาด 4.0 μC ประจุอีกจุดหนึ่งมีขนาดเท่าใด', None, 6),
 (3, 'medium', 'จุดประจุสองจุดออกแรงกระทำต่อกัน 12 N ถ้าลดประจุของ<b>ทั้งสองจุด</b>ลงเหลือครึ่งหนึ่ง และเลื่อนเข้าใกล้กันจนระยะห่างเหลือครึ่งหนึ่งของเดิม แรงใหม่มีขนาดเท่าใด จงแสดงเหตุผลด้วยอัตราส่วน', None, 7),
 (4, 'medium', 'ทรงกลมโลหะขนาดเล็ก A และ B เหมือนกันทุกประการ A มีประจุ +8.0 μC และ B มีประจุ −2.0 μC วางห่างกัน 0.30 m (ก) แรงระหว่างทรงกลมมีขนาดเท่าใด เป็นแรงดูดหรือผลัก (ข) ถ้านำทรงกลมมาแตะกันแล้ววางกลับที่เดิม แรงระหว่างทรงกลมเป็นเท่าใด เป็นแรงดูดหรือผลัก', F[4], 7),
 (5, 'medium', 'จุดประจุ A = +3.0 μC, B = −2.0 μC และ C = +4.0 μC วางเรียงบนเส้นตรง B อยู่ระหว่าง A กับ C โดยห่างจาก A 0.30 m และห่างจาก C 0.20 m จงหาขนาดและทิศของแรงลัพธ์ที่กระทำต่อประจุ B', F[5], 7),
 (6, 'medium', 'ลูกบอลโลหะขนาดเล็กสองลูกมีประจุบวกเท่ากัน วางห่างกัน 0.10 m ผลักกันด้วยแรง 0.90 N (ก) ลูกบอลแต่ละลูกมีประจุเท่าใด (ข) ลูกบอลแต่ละลูกขาดอิเล็กตรอนไปกี่ตัว', None, 7),
 (7, 'hard', 'ประจุ q₀ = +2.0 μC อยู่ที่จุด O มีประจุ A = +4.0 μC อยู่เหนือ O เป็นระยะ 0.20 m และประจุ B = −12 μC อยู่ทางขวาของ O เป็นระยะ 0.30 m ดังรูป จงหาขนาดและทิศของแรงลัพธ์ที่กระทำต่อ q₀', F[7], 9),
 (8, 'hard', 'จุดประจุ q₁ = +4.0 μC และ q₂ = −1.0 μC วางห่างกัน 0.30 m จุด P ซึ่งประจุทดสอบใด ๆ ที่วางไว้จะมีแรงลัพธ์เป็นศูนย์ อยู่ที่ใด (บอกระยะจาก q₁) และเพราะเหตุใดจุดนี้จึงอยู่<b>นอก</b>ช่วงระหว่างประจุทั้งสอง', F[8], 9),
]
LV = {'easy': ('ง่าย', '#D7F5EA', '#0B7A57'), 'medium': ('ปานกลาง', '#FFF1CC', '#9A6700'), 'hard': ('ยาก', '#FDE1DA', '#B4351C')}

# ---------- ฟอนต์ไทยฝัง base64 ----------
def ff(fam, w):
    css = ''
    for sub in ('thai', 'latin'):
        p = os.path.join(HERE, 'node_modules/@fontsource/%s/files/%s-%s-%d-normal.woff2' % (fam.lower(), fam.lower(), sub, w))
        b64 = base64.b64encode(open(p, 'rb').read()).decode()
        css += "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}\n" % (fam, w, b64)
    return css
FONTS = ff('Sarabun', 400) + ff('Sarabun', 600) + ff('Kanit', 500) + ff('Kanit', 600) + ff('Prompt', 600) + ff('Prompt', 700)

def problem(no, lv, text, fig, lines):
    name, bg, fg = LV[lv]
    figh = f'<div class="fig">{fig}</div>' if fig else ''
    return (f'<div class="q"><div class="qh"><span class="no">{no}.</span><span class="lv" style="background:{bg};color:{fg}">{name}</span>'
            f'<div class="qt">{text}</div>{figh}</div><div class="lines">' + '<i></i>' * 30 + '</div></div>')

pages = [Q[0:2], Q[2:4], Q[4:6], Q[6:8]]
body = ''
for pi, pq in enumerate(pages):
    head = ''
    if pi == 0:
        head = ('<div class="title"><h1>แบบฝึกหัด เรื่อง กฎของคูลอมบ์</h1><span>วิชาฟิสิกส์ 4 (ว32202) ชั้น ม.5</span></div>'
                '<div class="who"><span>ชื่อ-สกุล</span><i style="flex:6"></i><span>ชั้น</span><i style="flex:.5"></i><span>/</span><i style="flex:.5"></i><span>เลขที่</span><i style="flex:.6"></i></div>'
                f'<div class="fbox"><b>สูตรที่ใช้</b><div class="eq">{EQ["d:f"]}</div><div class="eq sm">{EQ["d:k"]}</div><div class="eq sm">{EQ["d:u"]}</div></div>'
                '<div class="note">ใช้ขนาดของประจุในการคำนวณ แล้วระบุทิศของแรงจากชนิดประจุ (ชนิดเดียวกันผลัก ต่างชนิดดูด) · แรงหลายแรงต้องรวมแบบเวกเตอร์ · แสดงวิธีทำทุกข้อ</div>')
    body += f'<section class="page">{head}' + ''.join(problem(*q) for q in pq) + f'<div class="foot">{pi+1} / 4</div></section>'

HTML = '''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><style>
%s
@page{size:A4;margin:0;}
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:'Sarabun';color:#123A63;font-size:11.5pt;line-height:1.55;}
.page{width:210mm;height:297mm;padding:14mm 15mm 16mm;position:relative;page-break-after:always;display:flex;flex-direction:column;gap:5mm;}
.title{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #0B1F3A;padding-bottom:2mm;}
.title h1{font-family:'Prompt';font-weight:700;font-size:17pt;color:#0B1F3A;}
.title span{font-family:'Kanit';font-weight:500;font-size:11pt;}
.who{display:flex;align-items:flex-end;gap:2mm;font-family:'Kanit';font-weight:500;font-size:11pt;}
.who i{border-bottom:1.2px dashed #5B6B7C;height:5mm;}
.fbox{display:flex;align-items:center;gap:7mm;background:#F3F7FA;border:1px solid #9DB5CC;border-radius:3mm;padding:2.5mm 5mm;}
.fbox b{font-family:'Kanit';font-weight:600;color:#1E6091;}
.eq{font-size:13pt;} .eq.sm{font-size:10.5pt;}
.eq mjx-container{margin:0!important;} .eq svg{vertical-align:middle;}
.note{font-size:10pt;color:#5B6B7C;margin-top:-2mm;}
.q{display:flex;flex-direction:column;gap:3mm;break-inside:avoid;flex:1;min-height:0;}
.qh{display:grid;grid-template-columns:7mm 19mm 1fr auto;gap:2mm;align-items:start;}
.no{font-family:'Prompt';font-weight:700;font-size:13pt;color:#1E6091;}
.lv{font-family:'Kanit';font-weight:600;font-size:9.5pt;border-radius:10pt;padding:.3mm 2mm;text-align:center;margin-top:.8mm;white-space:nowrap;}
.qt{font-size:11.5pt;}
.fig{width:86mm;background:#FBF7EE;border:1px solid #E3D8C2;border-radius:3mm;padding:2mm;}
.fig svg{width:100%%;height:auto;display:block;}
.lines{flex:1;min-height:30mm;border:1px solid #C9D7E3;border-radius:3mm;padding:0 4mm;background:#F3F7FA;overflow:hidden;}.lines i{display:block;height:8.45mm;border-bottom:.7pt solid rgba(91,124,156,.5);}
.foot{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font-family:'Kanit';font-size:9pt;color:#5B6B7C;}
</style></head><body>%s</body></html>''' % (FONTS, body)
open(os.path.join(HERE, 'ws13.html'), 'w', encoding='utf8').write(HTML)

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + os.path.join(HERE, 'ws13.html')); pg.wait_for_timeout(500)
    over = pg.evaluate("""()=>[...document.querySelectorAll('.page')].map(p=>{const r=p.getBoundingClientRect();const q=[...p.querySelectorAll('.q')].pop().getBoundingClientRect();return +(r.bottom-q.bottom).toFixed(0)})""")
    print('ที่ว่างใต้ข้อสุดท้ายแต่ละหน้า (px):', over)
    pg.pdf(path=os.path.join(HERE, 'CH13-Coulomb-Worksheet.pdf'), format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'}, prefer_css_page_size=True)
    b.close()
