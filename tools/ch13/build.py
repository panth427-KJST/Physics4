"""ไปป์ไลน์บทที่ 13 ไฟฟ้าสถิต: parts/*.part -> build/*.html -> CH13-Electrostatics.html
ใช้:  python3 build.py            (render สมการ + build ทุก part + merge)
รูปแบบ .part:  <TITLE>..</TITLE> <CSS>..</CSS> <SLIDES>..</SLIDES> <FULL>..</FULL> <STATE>..</STATE> <SCRIPT>..</SCRIPT>
สมการ:  <!--EQ:key-->  (display)   <!--IEQ:key-->  (inline)   นิยามใน eqs.json
"""
import re, os, json, base64, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)

CSS_SETS = {'base': ['base.css'], 'home': ['base.css', 'home.css'],
            'model': ['base.css', 'model2.css', 'qa.css'], 'problems': ['base.css', 'problems.css']}

CHAPTER = [
    {'name': 'หน้าแรก', 'parts': ['t0_home']},
    {'name': '13.1.1 ประจุไฟฟ้าและกฎการอนุรักษ์ประจุ', 'parts': ['t1a_concept', 't1a_model']},
    {'name': '13.1.2 การเหนี่ยวนำไฟฟ้าสถิต', 'parts': ['t1b_concept', 't1b_model', 't1b_problems']},
    {'name': '13.2 กฎของคูลอมบ์', 'parts': ['t2_concept', 't2_model', 't2_calc']},
]
PLABEL = {'t0_home': 'หน้าแรก', 't1a_concept': 'เนื้อหา', 't1a_model': 'แบบจำลอง',
          't1b_concept': 'เนื้อหา', 't1b_model': 'แบบจำลอง', 't1b_problems': 'โจทย์แนวคิด', 't2_concept': 'เนื้อหา', 't2_model': 'แบบจำลอง', 't2_calc': 'โจทย์คำนวณ'}
KIND = {'t0_home': 'home', 't1a_concept': 'base', 't1a_model': 'model',
        't1b_concept': 'base', 't1b_model': 'model', 't1b_problems': 'problems', 't2_concept': 'base', 't2_model': 'model', 't2_calc': 'problems'}
OUT = 'CH13-Electrostatics.html'

NAV = '<div id="nav"><button onclick="go(-1)">◀ ก่อนหน้า</button><span id="pageTag">1 / 1</span><button onclick="go(1)">ถัดไป ▶</button><button id="fsBtn" onclick="toggleFS()">⛶ เต็มจอ</button></div>'
NAVJS = r"""
const slides=[...document.querySelectorAll('.slide')];
const N=slides.length; let cur=0;
function render(){
  slides.forEach((s,i)=>s.classList.toggle('active',i===cur));
  document.getElementById('pageTag').textContent=(cur+1)+' / '+N;
  if(typeof onSlide==='function') onSlide(cur);
}
function go(d){ cur=Math.max(0,Math.min(N-1,cur+d)); render(); }
function jump(i){ if(document.body.classList.contains('full-open')&&typeof closeFull==='function') closeFull(); cur=Math.max(0,Math.min(N-1,i)); render(); }
function toggleFS(){ if(!document.fullscreenElement){document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();} else {document.exitFullscreen&&document.exitFullscreen();} }
document.addEventListener('keydown',e=>{
  if(e.target&&(e.target.tagName==='INPUT'||e.target.tagName==='SELECT')) return;
  if(document.body.classList.contains('full-open')) return;
  if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){e.preventDefault();go(1);}
  if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(-1);}
  if(e.key==='f') toggleFS();
});
"""
BRIDGE = r"""<style>#nav{display:none !important;}#fsBtn{display:none !important;}</style>
<script>
(function(){
  function getCur(){ return (typeof cur!=='undefined')?cur:0; }
  function post(kind){ parent.postMessage({__chap:kind, count:document.querySelectorAll('.slide').length, cur:getCur()}, '*'); }
  window.addEventListener('message',function(ev){
    var d=ev.data||{};
    if(d.__chap==='set'){ if(typeof jump==='function') jump(d.i); post('moved'); }
  });
  if(typeof window.go==='function'){
    var _go=window.go;
    window.go=function(dd){
      var before=getCur(); _go(dd); var after=getCur();
      if(before===after){ parent.postMessage({__chap:'overflow', dir:(dd>0?1:-1)}, '*'); }
      else { post('moved'); }
    };
  }
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!document.body.classList.contains('full-open')) parent.postMessage({__chap:'esc'},'*'); });
  window.addEventListener('load',function(){ setTimeout(function(){ post('ready'); },50); });
})();
</script>
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700;800&family=Sarabun:wght@300;400;500;600;700&family=Kanit:wght@400;500;600;700;800&display=swap" rel="stylesheet">'


def sec(src, tag, req=False):
    m = re.search(r'<%s>([\s\S]*?)</%s>' % (tag, tag), src)
    if not m:
        if req: raise SystemExit('ไม่พบ <%s>' % tag)
        return ''
    return m.group(1)


def render_eqs():
    eqs = json.load(open(P('eqs.json'), encoding='utf8'))
    cache_p = P('eqs_svg.json')
    cache = json.load(open(cache_p, encoding='utf8')) if os.path.exists(cache_p) else {}
    if cache.get('__src') != eqs:
        out = subprocess.run(['node', P('render.mjs')], input=json.dumps(eqs), capture_output=True, text=True, cwd=HERE)
        if out.returncode: raise SystemExit(out.stderr)
        cache = json.loads(out.stdout); cache['__src'] = eqs
        json.dump(cache, open(cache_p, 'w', encoding='utf8'), ensure_ascii=False)
    return cache


FIGS = None
def inject_figs(html):
    global FIGS
    if FIGS is None:
        subprocess.run([sys.executable, P('figs.py')], check=True, cwd=HERE, capture_output=True)
        FIGS = json.load(open(P('figs.json'), encoding='utf8'))
    def rep(m):
        if m.group(1) not in FIGS: raise SystemExit('ไม่พบรูป: ' + m.group(1))
        return FIGS[m.group(1)]
    return re.sub(r'<!--FIG:([a-zA-Z0-9_]+)-->', rep, html)


def inject(html, E):
    def rep(m):
        k = m.group(2)
        key = ('i:' if m.group(1) == 'IEQ' else 'd:') + k
        if key not in E: raise SystemExit('ไม่พบสมการ: ' + k)
        return E[key]
    return re.sub(r'<!--(EQ|IEQ):([a-zA-Z0-9_]+)-->', rep, html)


def build_part(name, E):
    src = open(P('parts', name + '.part'), encoding='utf8').read()
    css = ''.join(open(P(f), encoding='utf8').read() + '\n' for f in CSS_SETS[KIND[name]])
    html = ('<!DOCTYPE html>\n<html lang="th">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            '<title>%s</title>\n%s\n<style>\n%s\n%s\n</style>\n</head>\n<body>\n<div id="deck">\n%s\n%s\n%s\n</div>\n'
            '<script>\n%s\n%s\n%s\nrender();\n</script>\n') % (
        sec(src, 'TITLE', True).strip(), FONTS, css, sec(src, 'CSS'), sec(src, 'SLIDES', True),
        sec(src, 'FULL'), NAV, sec(src, 'STATE'), NAVJS, sec(src, 'SCRIPT'))
    html = inject_figs(inject(html, E))
    os.makedirs(P('build'), exist_ok=True)
    open(P('build', name + '.html'), 'w', encoding='utf8').write(html + '</body>\n</html>\n')
    merged = html + BRIDGE + '</body>\n</html>\n'
    return merged, len(re.findall(r'<section class="slide[ "]', html))


def merge(parts):
    tpl = open(P('shell_tpl.html'), encoding='utf8').read()
    B64 = {k: base64.b64encode(v[0].encode('utf8')).decode() for k, v in parts.items()}
    COUNTS = {k: v[1] for k, v in parts.items()}
    rep = {'__B64__': json.dumps(B64), '__COUNTS__': json.dumps(COUNTS),
           '__CHAPTER__': json.dumps(CHAPTER, ensure_ascii=False),
           '__PLABEL__': json.dumps(PLABEL, ensure_ascii=False), '__TITLE__': 'บทที่ 13 ไฟฟ้าสถิต — ฟิสิกส์ 4 ม.5'}
    for k, v in rep.items(): tpl = tpl.replace(k, v)
    open(P(OUT), 'w', encoding='utf8').write(tpl)
    return COUNTS


if __name__ == '__main__':
    E = render_eqs()
    names = [p for t in CHAPTER for p in t['parts']]
    only = sys.argv[1:]
    parts = {}
    for n in names:
        if not os.path.exists(P('parts', n + '.part')): print('ข้าม (ยังไม่มี):', n); continue
        parts[n] = build_part(n, E)
    C = merge(parts)
    print(C, 'รวม', sum(C.values()), 'หน้า')
