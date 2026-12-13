"""รูปลายเส้น SVG ของบทที่ 13 — คำนวณพิกัดจริงทั้งหมด แล้วแทรกใน .part ด้วย <!--FIG:key-->"""
import math, json

POS, NEG, INK, MUTED, SUN, OK, METAL = '#E8654A', '#1E6091', '#123A63', '#5B6B7C', '#F4B740', '#12B886', '#8FA7BF'
FONT = "font-family=\"Kanit, sans-serif\""


def svg(vb, body, cls='fig'):
    w, h = vb
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'


def T(x, y, s, size=16, col=INK, anchor='middle', weight=500):
    return f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}">{s}</text>'


def plus(x, y, r=6, col=POS, w=2.4):
    return f'<path d="M{x-r:.1f} {y:.1f}h{2*r:.1f}M{x:.1f} {y-r:.1f}v{2*r:.1f}" stroke="{col}" stroke-width="{w}" fill="none"/>'


def minus(x, y, r=6, col=NEG, w=2.4):
    return f'<path d="M{x-r:.1f} {y:.1f}h{2*r:.1f}" stroke="{col}" stroke-width="{w}" fill="none"/>'


def ch(x, y, s, r=6):
    return plus(x, y, r) if s > 0 else minus(x, y, r)


def arrow(x1, y1, x2, y2, col=INK, w=2.2, head=9, dash=None):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45)
    hx2, hy2 = x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45)
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{col}" stroke-width="{w}" fill="none"{d}/>'
            f'<path d="M{hx1:.1f} {hy1:.1f}L{x2:.1f} {y2:.1f}L{hx2:.1f} {hy2:.1f}" stroke="{col}" stroke-width="{w}" fill="none"/>')


def sphere(cx, cy, R, charges=0, stand=True, label=None, lab_dy=None, fill='#fff', ring=None, arc=(0, 360)):
    """ทรงกลมตัวนำบนขาฉนวน ประจุเกินกระจายสม่ำเสมอรอบผิว (ตัวนำ)"""
    out = ''
    if stand:
        out += f'<path d="M{cx} {cy+R}V{cy+R+46}" stroke="{MUTED}" stroke-width="5"/><path d="M{cx-22} {cy+R+46}h44" stroke="{MUTED}" stroke-width="4"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{fill}" stroke="{ring or INK}" stroke-width="2.4"/>'
    n = abs(charges)
    for k in range(n):
        a = math.radians(-90 + 360 * k / n) if n else 0
        out += ch(cx + (R - 11) * math.cos(a), cy + (R - 11) * math.sin(a), charges, 5)
    if label:
        out += T(cx, cy + (lab_dy if lab_dy is not None else R + 74), label, 17, INK, weight=600)
    return out


def ground(x, y):
    return (f'<path d="M{x} {y}v14M{x-16} {y+14}h32M{x-10} {y+21}h20M{x-4} {y+28}h8" stroke="{INK}" stroke-width="2.2" fill="none"/>')


def rod(x, y, L, ang, charges, col=INK, label=None, thick=14):
    """แท่งฉนวนเอียงมุม ang (องศา) ประจุอยู่เฉพาะปลายที่ถู (ปลายหน้า = จุด x,y)"""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    x2, y2 = x + L * ux, y + L * uy
    out = (f'<path d="M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}" stroke="{col}" stroke-width="{thick}" stroke-opacity=".16"/>'
           f'<path d="M{x+nx*thick/2:.1f} {y+ny*thick/2:.1f}L{x2+nx*thick/2:.1f} {y2+ny*thick/2:.1f}M{x-nx*thick/2:.1f} {y-ny*thick/2:.1f}L{x2-nx*thick/2:.1f} {y2-ny*thick/2:.1f}" stroke="{col}" stroke-width="2"/>')
    n = abs(charges)
    for k in range(n):
        t = 10 + k * 15
        out += ch(x + ux * t, y + uy * t, charges, 4.5)
    if label:
        out += T(x2 + ux * 8, y2 + uy * 8 + 22, label, 15, MUTED)
    return out


def escope(cx, top, leaf_deg, disk=0, leaf=0, s=1.0, labels=False, finger=False):
    """อิเล็กโทรสโคปแผ่นโลหะ: จาน (top) แกน แผ่นโลหะบางสองแผ่น กล่องแก้ว"""
    k = s
    dr = 26 * k                  # รัศมีครึ่งจาน (วาดเป็นทรงกลมเล็ก)
    yb = top + dr                # ใต้จาน
    yr = top + 150 * k           # ปลายแกน (จุดหมุนแผ่นโลหะ)
    box = (cx - 80 * k, top + 70 * k, 160 * k, 150 * k)
    out = f'<rect x="{box[0]:.1f}" y="{box[1]:.1f}" width="{box[2]:.1f}" height="{box[3]:.1f}" rx="{10*k:.1f}" fill="#F3F7FA" fill-opacity=".55" stroke="{METAL}" stroke-width="2"/>'
    out += f'<rect x="{cx-14*k:.1f}" y="{top+62*k:.1f}" width="{28*k:.1f}" height="{18*k:.1f}" rx="{3*k:.1f}" fill="#E3D8C2" stroke="{MUTED}" stroke-width="1.6"/>'
    out += f'<path d="M{cx:.1f} {yb:.1f}V{yr:.1f}" stroke="{INK}" stroke-width="{4*k:.1f}"/>'
    out += f'<circle cx="{cx:.1f}" cy="{top:.1f}" r="{dr:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    Lf = 62 * k
    a = math.radians(leaf_deg)
    for sgn in (-1, 1):
        x2, y2 = cx + sgn * Lf * math.sin(a), yr + Lf * math.cos(a)
        out += f'<path d="M{cx:.1f} {yr:.1f}L{x2:.1f} {y2:.1f}" stroke="{SUN}" stroke-width="{6*k:.1f}"/>'
        n = abs(leaf)
        for j in range(n):
            t = (0.35 + 0.6 * j / max(1, n - 1)) if n > 1 else 0.65
            px, py = cx + sgn * Lf * t * math.sin(a), yr + Lf * t * math.cos(a)
            out += ch(px + sgn * 11 * k * math.cos(a), py - 11 * k * math.sin(a) * 0 + 2, leaf, 4.5 * k + 0.5)
    n = abs(disk)
    for j in range(n):
        ang = math.radians(200 + 140 * (j + 0.5) / n)
        out += ch(cx + (dr - 9 * k) * math.cos(ang), top + (dr - 9 * k) * math.sin(ang) + 2 * k, disk, 4.5 * k + 0.5)
    if finger:
        out += f'<path d="M{cx+dr+40*k:.1f} {top-34*k:.1f}Q{cx+dr+8*k:.1f} {top-30*k:.1f} {cx+dr*0.72:.1f} {top-dr*0.72:.1f}" stroke="{MUTED}" stroke-width="{11*k:.1f}" fill="none" stroke-opacity=".55"/>'
        out += T(cx + dr + 44 * k, top - 40 * k, 'ต่อดิน (นิ้วแตะ)', 14, MUTED, 'start')
    if labels:
        L = [(cx + dr + 6, top, 'จานโลหะ'), (cx + 16 * k, top + 71 * k, 'จุกฉนวน'), (cx + 80 * k, top + 100 * k, 'กล่องแก้ว'),
             (cx + 4, top + 135 * k, 'แกนโลหะ'), (cx + 30 * k, yr + 44 * k, 'แผ่นโลหะบาง')]
        tx = cx + 150 * k
        for (x, y, s) in L:
            out += f'<path d="M{x:.1f} {y:.1f}L{tx-6:.1f} {y:.1f}" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 3"/>'
            out += T(tx, y + 5, s, 16, INK, 'start')
    return out


F = {}

# ---------- 13.1.1 ----------
# ไฟฟ้าสถิตรอบตัว: หวีดูดเศษกระดาษ + ลูกโป่งติดผนัง
b = ''
# หวี
b += f'<rect x="40" y="60" width="230" height="26" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
for i in range(22):
    x = 48 + i * 10
    b += f'<path d="M{x} 86v26" stroke="{INK}" stroke-width="2"/>'
for i in range(7):
    b += minus(60 + i * 30, 73, 5)
# เศษกระดาษ (บางชิ้นลอยขึ้นติดหวี)
pieces = [(70, 128, -15), (110, 150, 20), (150, 122, 8), (205, 170, -25), (240, 132, 12), (95, 255, 10), (170, 262, -8), (230, 258, 18), (130, 270, 30)]
for (x, y, a) in pieces:
    b += f'<rect x="{x-10}" y="{y-6}" width="20" height="12" fill="#fff" stroke="{MUTED}" stroke-width="1.6" transform="rotate({a} {x} {y})"/>'
b += f'<path d="M30 285h260" stroke="{MUTED}" stroke-width="2"/>'
for (x, y, a) in pieces[:5]:
    b += arrow(x, y + 30, x, y + 12, OK, 1.6, 6, '4 3')
b += T(160, 318, 'หวีที่หวีผมแล้ว ดูดเศษกระดาษ', 17, INK, weight=600)
# ลูกโป่งติดผนัง
b += f'<path d="M560 30V290" stroke="{INK}" stroke-width="3"/>'
for y in range(40, 290, 22):
    b += f'<path d="M560 {y}l14 -12" stroke="{MUTED}" stroke-width="1.4"/>'
b += f'<ellipse cx="478" cy="140" rx="70" ry="84" fill="#FDE1DA" fill-opacity=".55" stroke="{POS}" stroke-width="2.4"/>'
b += f'<path d="M478 224l-7 12h14z" fill="{POS}"/><path d="M478 236q-14 30 4 56" stroke="{MUTED}" stroke-width="1.6" fill="none"/>'
for k in range(6):
    a = math.radians(-60 + 24 * k)
    b += minus(478 + 56 * math.cos(a), 140 + 70 * math.sin(a), 5)
for k in range(5):
    b += plus(548, 82 + k * 26, 4.5)
b += T(470, 318, 'ลูกโป่งที่ถูผม ติดผนัง', 17, INK, weight=600)
F['static'] = svg((600, 330), b)

# ประจุสองชนิด: ลูกพิธแขวน 3 คู่
b = ''
def pair(cx, s1, s2, attract, title):
    o = f'<path d="M{cx-70} 30h140" stroke="{INK}" stroke-width="3"/>'
    sep = 26 if attract else 64
    xs = (cx - sep, cx + sep)
    for x, sg in zip(xs, (s1, s2)):
        o += f'<path d="M{cx + (-18 if x < cx else 18)} 30L{x} 150" stroke="{MUTED}" stroke-width="1.6"/>'
        col = POS if sg > 0 else NEG
        o += f'<circle cx="{x}" cy="165" r="17" fill="#fff" stroke="{col}" stroke-width="2.4"/>' + ch(x, 165, sg, 7)
    if attract:
        o += arrow(xs[0] - 40, 205, xs[0] - 6, 205, OK, 2.6) + arrow(xs[1] + 40, 205, xs[1] + 6, 205, OK, 2.6)
        o += T(cx, 245, 'ดูดกัน', 18, OK, weight=600)
    else:
        o += arrow(xs[0] + 4, 205, xs[0] - 30, 205, POS, 2.6) + arrow(xs[1] - 4, 205, xs[1] + 30, 205, POS, 2.6)
        o += T(cx, 245, 'ผลักกัน', 18, POS, weight=600)
    o += T(cx, 278, title, 16, MUTED)
    return o
b += pair(100, 1, 1, False, 'บวก กับ บวก') + pair(300, -1, -1, False, 'ลบ กับ ลบ') + pair(500, 1, -1, True, 'บวก กับ ลบ')
F['types'] = svg((600, 290), b)

# อะตอม: เป็นกลาง / เสียอิเล็กตรอน / รับอิเล็กตรอน (แบบจำลองอย่างง่าย 3p 3n)
b = ''
def atom(cx, ne, title, sub, col):
    o = f'<circle cx="{cx}" cy="120" r="78" fill="none" stroke="{METAL}" stroke-width="1.4" stroke-dasharray="4 4"/>'
    o += f'<circle cx="{cx}" cy="120" r="50" fill="none" stroke="{METAL}" stroke-width="1.4" stroke-dasharray="4 4"/>'
    nuc = [(-7, -6), (7, -6), (0, 6), (-8, 8), (8, 8), (0, -14)]
    for i, (dx, dy) in enumerate(nuc):
        if i % 2 == 0:
            o += f'<circle cx="{cx+dx}" cy="{120+dy}" r="8" fill="#FDE1DA" stroke="{POS}" stroke-width="1.6"/>' + plus(cx + dx, 120 + dy, 3.6, POS, 1.6)
        else:
            o += f'<circle cx="{cx+dx}" cy="{120+dy}" r="8" fill="#EEE" stroke="{MUTED}" stroke-width="1.6"/>'
    spots = [(50, -90), (50, 30), (50, 150), (78, -40), (78, 100)]
    for i in range(ne):
        r, a = spots[i]
        x, y = cx + r * math.cos(math.radians(a)), 120 + r * math.sin(math.radians(a))
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#DCEEF7" stroke="{NEG}" stroke-width="1.6"/>' + minus(x, y, 3.6, NEG, 1.6)
    o += T(cx, 230, title, 18, col, weight=600) + T(cx, 254, sub, 15, MUTED)
    return o
b += atom(100, 3, 'เป็นกลาง', 'p = 3 · e = 3', INK)
b += atom(300, 2, 'ประจุบวก', 'เสียอิเล็กตรอน 1 ตัว', POS)
b += atom(500, 4, 'ประจุลบ', 'ได้อิเล็กตรอนเพิ่ม 1 ตัว', NEG)
F['atoms'] = svg((600, 266), b)

# การขัดสี: ก่อนถู (เป็นกลาง) -> หลังถู
b = ''
def block(x, y, w, h, npos, nneg, fill, stroke, title, rodlike=False):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2 if rodlike else 10}" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>'
    for i in range(npos):
        o += plus(x + 26 + i * (w - 52) / max(1, npos - 1), y + h / 2 - 11, 5)
    for i in range(nneg):
        o += minus(x + 26 + i * (w - 52) / max(1, nneg - 1), y + h / 2 + 11, 5)
    o += T(x + w / 2, y - 10, title, 16, INK, weight=600)
    return o
# ก่อนถู
b += T(150, 26, 'ก่อนถู — เป็นกลางทั้งคู่', 17, MUTED, weight=600)
b += block(40, 62, 220, 50, 6, 6, '#fff', INK, 'แท่งพีวีซี', True)
b += block(40, 160, 220, 60, 6, 6, '#F6EBDD', '#B08A5A', 'ผ้าขนสัตว์')
# หลังถู
b += T(450, 26, 'หลังถู — อิเล็กตรอนย้ายไปที่พีวีซี', 17, MUTED, weight=600)
b += block(340, 62, 220, 50, 6, 9, '#fff', INK, 'พีวีซี: −3 (ลบ)', True)
b += block(340, 160, 220, 60, 6, 3, '#F6EBDD', '#B08A5A', 'ขนสัตว์: +3 (บวก)')
b += arrow(322, 190, 322, 92, NEG, 2.6)
b += T(314, 146, 'e⁻', 17, NEG, 'end', 600)
b += T(300, 262, 'ประจุรวมก่อนถู = 0 · หลังถู (−3) + (+3) = 0', 17, OK, weight=600)
F['rub'] = svg((600, 280), b)

# ตัวนำกับฉนวน
b = ''
b += sphere(150, 100, 64, 10, True, 'ตัวนำ (โลหะ)', 140)
b += T(150, 264, 'ประจุกระจายทั่วผิวนอก', 15, MUTED)
b += rod(330, 110, 230, 0, -6, INK)
b += T(445, 164, 'ฉนวน (พีวีซี)', 17, INK, weight=600)
b += T(445, 188, 'ประจุอยู่เฉพาะบริเวณที่ถู', 15, MUTED)
b += f'<path d="M330 92q0-22 24-22h44" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="4 3" fill="none"/>' + T(404, 72, 'บริเวณที่ถู', 14, MUTED, 'start')
F['cond'] = svg((600, 280), b)

# ควอนไทซ์: เส้นจำนวนของประจุ
b = ''
b += f'<path d="M30 70H570" stroke="{INK}" stroke-width="2"/>'
for k in range(-4, 5):
    x = 300 + k * 64
    b += f'<path d="M{x} 62v16" stroke="{INK}" stroke-width="2"/>'
    lab = '0' if k == 0 else (('+' if k > 0 else '−') + (str(abs(k)) if abs(k) > 1 else '') + 'e')
    b += T(x, 104, lab, 17, POS if k > 0 else (NEG if k < 0 else INK), weight=600)
    b += f'<circle cx="{x}" cy="70" r="6" fill="{OK}"/>'
x = 300 + 1.5 * 64
b += f'<path d="M{x-8} 32l16 16M{x+8} 32l-16 16" stroke="{POS}" stroke-width="2.6"/>' + T(x, 24, '1.5e ไม่มี', 14, POS, weight=600)
b += T(300, 140, 'ประจุของวัตถุใด ๆ เป็นจำนวนเต็มเท่าของ e เท่านั้น', 16, MUTED)
F['quant'] = svg((600, 150), b)

# อนุรักษ์ประจุ: ทรงกลมเหมือนกันสองลูกแตะกัน
b = ''
b += T(110, 24, 'ก่อนแตะ', 16, MUTED, weight=600) + T(300, 24, 'แตะกัน', 16, MUTED, weight=600) + T(490, 24, 'แยกออก', 16, MUTED, weight=600)
b += sphere(70, 90, 34, 6, True, 'A +6', 104) + sphere(150, 90, 34, -2, True, 'B −2', 104)
b += sphere(266, 90, 34, 0, True) + sphere(334, 90, 34, 0, True)
b += arrow(320, 74, 282, 74, NEG, 2.2) + T(300, 60, 'e⁻', 15, NEG, weight=600)
b += T(300, 208, 'รวม +4 แบ่งเท่ากัน', 16, INK, weight=600)
b += sphere(450, 90, 34, 2, True, 'A +2', 104) + sphere(530, 90, 34, 2, True, 'B +2', 104)
b += T(300, 244, 'หน่วย nC · ประจุรวม (+6) + (−2) = (+2) + (+2) = +4', 16, OK, weight=600)
F['conserve'] = svg((600, 256), b)

# linefig เล็ก ๆ
F['lf_spark'] = svg((400, 110), (f'<path d="M40 70H130q16 0 16-12t-16-12H120" stroke="{MUTED}" stroke-width="2.2" fill="none"/>'
                                  f'<path d="M150 58l14-8 4 12 14-10 4 12 12-8" stroke="{SUN}" stroke-width="2.6" fill="none"/>'
                                  f'<rect x="270" y="20" width="16" height="76" rx="4" fill="none" stroke="{INK}" stroke-width="2"/>'
                                  f'<circle cx="236" cy="58" r="20" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M256 58h14" stroke="{INK}" stroke-width="5"/>'
                                  + minus(70, 54, 4.5) + minus(95, 54, 4.5) + plus(226, 58, 4.5) + T(250, 104, 'นิ้ว → ลูกบิดประตู', 14, MUTED)), 'lf')
F['lf_like'] = svg((400, 100), (sphere(120, 50, 26, 3, False) + sphere(280, 50, 26, 3, False) + arrow(92, 50, 50, 50, POS, 2.2) + arrow(308, 50, 350, 50, POS, 2.2)), 'lf')
F['lf_e'] = svg((400, 100), (''.join(f'<circle cx="{60+i*40}" cy="50" r="12" fill="#DCEEF7" stroke="{NEG}" stroke-width="1.6"/>' + minus(60 + i * 40, 50, 5, NEG, 1.8) for i in range(8))), 'lf')
F['lf_rub'] = svg((400, 110), (rod(70, 40, 260, 0, -8, INK) + f'<path d="M60 70q50-14 100 0t100 0t100 0v26q-50 14-100 0t-100 0t-100 0z" fill="#F6EBDD" stroke="#B08A5A" stroke-width="1.8"/>' + ''.join(plus(90 + 34 * k, 84, 4.5) for k in range(8))), 'lf')
F['lf_balloon'] = svg((400, 120), (f'<ellipse cx="200" cy="52" rx="38" ry="46" fill="#FDE1DA" fill-opacity=".5" stroke="{POS}" stroke-width="2"/><path d="M200 98l-5 8h10z" fill="{POS}"/><path d="M200 106q-10 8 2 14" stroke="{MUTED}" stroke-width="1.4" fill="none"/>' + ''.join(minus(200 + 28 * math.cos(math.radians(a)), 52 + 34 * math.sin(math.radians(a)), 4.5) for a in range(0, 360, 45)) + T(300, 60, '−3.2 nC', 18, NEG, 'start', 600) + T(100, 60, '2.0×10¹⁰ e⁻', 16, MUTED, 'end')), 'lf')
F['lf_ground'] = svg((400, 110), (sphere(140, 40, 26, -4, False) + f'<path d="M166 40H260V60" stroke="{INK}" stroke-width="2" fill="none"/>' + ground(260, 60) + arrow(190, 28, 240, 28, NEG, 2) + T(215, 20, 'e⁻', 14, NEG, weight=600)), 'lf')

# ---------- 13.1.2 ----------
# การเหนี่ยวนำ: แท่งลบเข้าใกล้ตัวนำเป็นกลาง
b = ''
b += rod(40, 110, 150, 180 + 0, 0, INK)  # placeholder (ไม่ใช้)
b = ''
def conductor(x, y, w, h, left, right, stand=True):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    if stand:
        o += f'<path d="M{x+w/2} {y+h}v44M{x+w/2-24} {y+h+44}h48" stroke="{MUTED}" stroke-width="4"/>'
    r = h / 2 - 13
    for i in range(abs(left)):
        a = math.radians(125 + 110 * (i + 0.5) / abs(left))
        o += ch(x + h / 2 + r * math.cos(a), y + h / 2 + r * math.sin(a), left, 5)
    for i in range(abs(right)):
        a = math.radians(-55 + 110 * (i + 0.5) / abs(right))
        o += ch(x + w - h / 2 + r * math.cos(a), y + h / 2 + r * math.sin(a), right, 5)
    return o
# ซ้าย: ไม่มีแท่ง
b += T(150, 26, 'ตัวนำเป็นกลาง', 16, MUTED, weight=600)
b += conductor(50, 60, 190, 84, 0, 0)
b += T(145, 108, 'บวก = ลบ', 15, MUTED)
# ขวา: แท่งลบเข้าใกล้
b += T(440, 26, 'นำแท่งประจุลบเข้าใกล้ (ไม่แตะ)', 16, MUTED, weight=600)
b += rod(338, 102, 66, 180, -4, INK)
b += conductor(352, 60, 210, 84, 5, -5)
b += arrow(440, 102, 500, 102, NEG, 2.2) + T(470, 92, 'e⁻', 14, NEG, weight=600) + T(500, 236, 'ด้านไกล: −', 14, NEG, weight=600)
b += T(392, 236, 'ด้านใกล้: +', 14, POS, weight=600)
b += T(300, 270, 'ประจุรวมของตัวนำยังเป็นศูนย์ · ถ้านำแท่งออก ประจุกลับไปกระจายเหมือนเดิม', 15, OK, weight=600)
F['induce'] = svg((600, 284), b)

# โพลาไรเซชันในฉนวน: หวีลบดูดกระดาษ
b = ''
b += f'<rect x="60" y="30" width="480" height="30" rx="7" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
for i in range(10):
    b += minus(90 + i * 46, 45, 5)
b += T(300, 22, 'หวีมีประจุลบ', 15, MUTED, weight=600)
b += f'<rect x="110" y="120" width="380" height="110" rx="8" fill="#FBF7EE" stroke="{MUTED}" stroke-width="2"/>'
for r in range(3):
    for c in range(6):
        x, y = 150 + c * 60, 145 + r * 32
        b += f'<ellipse cx="{x}" cy="{y}" rx="20" ry="11" fill="#fff" stroke="{METAL}" stroke-width="1.4"/>'
        b += plus(x, y - 4, 3.6, POS, 1.8) + minus(x, y + 5, 3.6, NEG, 1.8)
b += T(300, 252, 'เศษกระดาษ: โมเลกุลถูกโพลาไรส์ ด้านบวกหันเข้าหาหวี', 15, INK, weight=600)
b += arrow(510, 160, 510, 110, OK, 2.4) + T(520, 140, 'ดูด > ผลัก', 14, OK, 'start', 600)
F['polar'] = svg((600, 266), b)

# อิเล็กโทรสโคป มีป้ายชื่อ
b = escope(130, 50, 18, labels=True)
# ลูกพิธ
b += f'<path d="M470 40V70M430 70h80M470 70V200" stroke="{INK}" stroke-width="3" fill="none"/><path d="M440 250h60" stroke="{INK}" stroke-width="3"/><path d="M470 200V250" stroke="{INK}" stroke-width="3"/>'
b += f'<path d="M500 70V150" stroke="{MUTED}" stroke-width="1.4"/><circle cx="500" cy="160" r="11" fill="#fff" stroke="{INK}" stroke-width="2"/>'
b += T(470, 286, 'อิเล็กโทรสโคปลูกพิธ', 16, INK, weight=600)
b += T(200, 300, 'อิเล็กโทรสโคปแผ่นโลหะ', 16, INK, weight=600)
F['escope'] = svg((600, 310), b)

# ใช้อิเล็กโทรสโคปที่มีประจุลบ ทดสอบวัตถุ
b = ''
cases = [(100, 'แท่งลบเข้าใกล้', 'กางมากขึ้น', -1, 34, 0, -3), (300, 'แท่งบวกเข้าใกล้', 'หุบลง', 1, 8, -4, -1), (500, 'ตัวนำเป็นกลางเข้าใกล้', 'หุบลงเล็กน้อย', 0, 16, -2, -2)]
for (cx, t1, t2, sg, ang, d, lf) in cases:
    b += escope(cx, 96, ang, disk=d, leaf=lf, s=0.72)
    if sg != 0:
        b += rod(cx - 24, 66, 70, 200, 3 * sg, INK, thick=12)
    else:
        b += f'<circle cx="{cx-46}" cy="52" r="18" fill="#fff" stroke="{METAL}" stroke-width="2.2"/>'
    b += T(cx, 280, t1, 15, INK, weight=600) + T(cx, 300, t2, 15, POS if sg > 0 else (NEG if sg < 0 else MUTED), weight=600)
b += T(300, 22, 'อิเล็กโทรสโคปมีประจุลบอยู่ก่อน', 15, MUTED, weight=600)
F['etest'] = svg((600, 306), b)

# การเหนี่ยวนำ 4 ขั้น (ทรงกลม + ต่อดิน) แท่งลบ
b = ''
steps = [('① นำแท่งเข้าใกล้', 4, -4, False, True), ('② ต่อสายดิน', 4, 0, True, True), ('③ ตัดสายดิน', 4, 0, False, True), ('④ นำแท่งออก', 4, 0, False, False)]
for i, (t, near, far, gnd, rodon) in enumerate(steps):
    cx = 100 + i * 200
    b += T(cx, 24, t, 16, INK, weight=600)
    b += f'<circle cx="{cx+10}" cy="120" r="46" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M{cx+10} 166v40M{cx-14} 206h48" stroke="{MUTED}" stroke-width="4"/>'
    if i < 3:
        for k in range(near):
            a = math.radians(125 + 110 * (k + 0.5) / near)
            b += plus(cx + 10 + 34 * math.cos(a), 120 + 34 * math.sin(a), 4.5)
        for k in range(abs(far)):
            a = math.radians(-55 + 110 * (k + 0.5) / abs(far))
            b += minus(cx + 10 + 34 * math.cos(a), 120 + 34 * math.sin(a), 4.5)
    else:
        for k in range(4):
            a = math.radians(-90 + 90 * k)
            b += plus(cx + 10 + 36 * math.cos(a), 120 + 36 * math.sin(a), 4.5)
    if rodon:
        b += rod(cx - 44, 120, 46, 180, -3, INK, thick=12)
    if gnd:
        b += f'<path d="M{cx+56} 120H{cx+80}V160" stroke="{INK}" stroke-width="2" fill="none"/>' + ground(cx + 80, 160)
        b += arrow(cx + 62, 108, cx + 86, 108, NEG, 1.8, 6) + T(cx + 76, 98, 'e⁻', 13, NEG, weight=600)
    if i == 2:
        b += f'<path d="M{cx+56} 120H{cx+70}" stroke="{INK}" stroke-width="2"/><path d="M{cx+80} 136V160" stroke="{INK}" stroke-width="2"/>' + ground(cx + 80, 160)
    if i > 0:
        b += f'<path d="M{cx-100} 60V230" stroke="#E3D8C2" stroke-width="1.4"/>'
b += T(400, 252, 'ผลลัพธ์: ทรงกลมมีประจุบวก — ตรงข้ามกับแท่ง และแท่งไม่เสียประจุเลย', 16, OK, weight=600)
F['ground4'] = svg((800, 264), b)

# วิธีทรงกลมคู่
b = ''
for i, (t, sA, sB, rodon, touch) in enumerate([('① แตะกัน นำแท่งเข้าใกล้', 3, -3, True, True), ('② แยกทรงกลมขณะแท่งยังอยู่', 3, -3, True, False), ('③ นำแท่งออก', 3, -3, False, False)]):
    cx = 110 + i * 200
    b += T(cx + 10, 24, t, 15, INK, weight=600)
    gap = 0 if touch else 16
    xa, xb = cx - 22 - gap / 2, cx + 42 + gap / 2
    for (x, s, side) in ((xa, sA, 'L'), (xb, sB, 'R')):
        b += f'<circle cx="{x}" cy="120" r="32" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M{x} 152v40M{x-16} 192h32" stroke="{MUTED}" stroke-width="3.4"/>'
        for k in range(abs(s)):
            if rodon:
                a = math.radians((125 + 110 * (k + 0.5) / abs(s)) if side == 'L' else (-55 + 110 * (k + 0.5) / abs(s)))
            else:
                a = math.radians(-90 + 120 * k)
            b += ch(x + 22 * math.cos(a), 120 + 22 * math.sin(a), s, 4.5)
        b += T(x, 222, 'A' if side == 'L' else 'B', 15, MUTED, weight=600)
    if rodon:
        b += rod(xa - 40, 120, 40, 180, -3, INK, thick=12)
b += T(310, 252, 'A ได้ประจุบวก · B ได้ประจุลบ · ขนาดเท่ากัน', 16, OK, weight=600)
F['twosph'] = svg((620, 262), b)

b = ''
b += escope(150, 92, 24, disk=3, leaf=-2, s=0.76) + rod(122, 56, 80, 205, -4, INK, thick=12)
b += escope(450, 92, 24, disk=-2, leaf=-2, s=0.76) + rod(440, 74, 80, 235, -3, INK, thick=12)
b += T(150, 290, 'นำเข้าใกล้ (เหนี่ยวนำ)', 17, INK, weight=600) + T(450, 290, 'แตะจาน (สัมผัส)', 17, INK, weight=600)
b += T(150, 314, 'นำแท่งออก → แผ่นโลหะหุบ', 15, MUTED) + T(450, 314, 'นำแท่งออก → ยังกาง (มีประจุลบ)', 15, NEG, weight=600)
b += f'<path d="M300 30V300" stroke="#E3D8C2" stroke-width="1.4"/>'
F['enear'] = svg((600, 324), b)
b = f'<rect x="90" y="14" width="220" height="20" rx="5" fill="none" stroke="{INK}" stroke-width="2"/>' + ''.join(f'<path d="M{98+i*9} 34v14" stroke="{INK}" stroke-width="1.6"/>' for i in range(24)) + ''.join(minus(110 + i * 30, 24, 4) for i in range(7))
for (x, y, a) in [(120, 64, -15), (170, 78, 20), (230, 66, 8), (280, 92, -25), (150, 104, 10), (250, 108, -8)]:
    b += f'<rect x="{x-8}" y="{y-5}" width="16" height="10" fill="none" stroke="{MUTED}" stroke-width="1.4" transform="rotate({a} {x} {y})"/>'
F['lf_comb'] = svg((400, 120), b, 'lf')
F['lf_escope'] = svg((400, 120), (escope(200, 24, 24, leaf=-2, s=0.42)), 'lf')
F['lf_rod_sphere'] = svg((400, 110), (rod(160, 50, 90, 180, -3, INK) + sphere(240, 50, 34, 0, False) + ''.join(plus(214 + 4 * k, 36 + 9 * k, 4) for k in range(3)) + ''.join(minus(266 - 4 * k, 36 + 9 * k, 4) for k in range(3))), 'lf')

# โจทย์: แท่งแก้วถูผ้าไหม
b = rod(80, 90, 300, 0, 6, INK) + T(240, 60, 'แท่งแก้ว', 16, INK, weight=600)
b += f'<path d="M60 130q60-20 120 0t120 0v40q-60 20-120 0t-120 0z" fill="#EEF0FA" stroke="#7C83B8" stroke-width="2"/>' + T(180, 200, 'ผ้าไหม', 16, INK, weight=600)
b += T(330, 160, '?', 34, POS, weight=700)
F['q_glass'] = svg((420, 210), b)

# โจทย์ข้อ 3: อิเล็กโทรสโคปประจุลบ + วัตถุ X แผ่นโลหะหุบลง
b = escope(170, 100, 10, disk=-3, leaf=-1, s=0.9) + f'<circle cx="92" cy="46" r="22" fill="#fff" stroke="{METAL}" stroke-width="2.4"/>' + T(92, 53, 'X', 20, INK, weight=700)
b += T(170, 312, 'หลังนำ X เข้าใกล้: แผ่นโลหะหุบลง', 16, POS, weight=600)
b += escope(450, 90, 30, leaf=-2, disk=-1, s=0.5) + T(450, 230, 'ก่อน: อิเล็กโทรสโคปมีประจุลบ กางอยู่', 15, MUTED)
F['q_x'] = svg((560, 320), b)
# โจทย์ข้อ 6: อิเล็กโทรสโคปเป็นกลาง + แท่งบวก 4 ขั้น
b = ''
st6 = [('① แท่งบวกเข้าใกล้', -3, 2, 26, True, False), ('② นิ้วแตะจาน', -3, 0, 0, True, True), ('③ ยกนิ้วออก', -3, 0, 0, True, False), ('④ นำแท่งออก', -1, -2, 26, False, False)]
for i, (t, dk, lf, ang, rodon, fing) in enumerate(st6):
    cx = 100 + i * 200
    b += escope(cx, 96, ang, disk=dk, leaf=lf, s=0.7, finger=False)
    if rodon:
        b += rod(cx - 26, 70, 64, 205, 3, INK, thick=11)
    if fing:
        b += f'<path d="M{cx+60} 60Q{cx+30} 66 {cx+15} 84" stroke="{MUTED}" stroke-width="9" fill="none" stroke-opacity=".5"/>'
    b += T(cx, 280, t, 15, INK, weight=600)
    if i: b += f'<path d="M{cx-100} 40V290" stroke="#E3D8C2" stroke-width="1.4"/>'
F['q_escope4'] = svg((800, 296), b)
json.dump(F, open('figs.json', 'w', encoding='utf8'), ensure_ascii=False)
print(len(F), 'figs')
