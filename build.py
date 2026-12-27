"""Run: python build.py  ->  regenerates the animated SVGs in assets/"""
import math, random

NAME = "elagrnh"
BEAT = 60 / 72                      # seconds per heartbeat (72 bpm)
BG, PINK, CYAN, VIOLET, TEXT = "#0d0b1f", "#ff4d7d", "#5ee7ff", "#a78bfa", "#f4f1ff"
MONO = "font-family:Consolas,'SF Mono',Menlo,monospace"
random.seed(7)

def ecg(x0, x1, y, amp, period=200):
    d, x = f"M{x0} {y}", x0
    while x < x1:
        for dx, dy in [(50,0),(12,-.15),(12,0),(14,0),(6,.25),(8,-1),(9,.45),(8,0),(18,0),(18,-.28),(18,0),(27,0)]:
            x += dx * period / 200
            d += f" L{x:.1f} {y + dy*amp:.1f}"
    return d

def hair():
    """Flowing strands; light pulses travel along some of them on every beat."""
    out = []
    for i in range(90):
        t = i / 89
        sx, sy = 960 - 70*math.sin(t*math.pi) + random.uniform(-8,8), 30 + t*120
        d = (f"M{sx:.0f} {sy:.0f} C{820-t*40:.0f} {-20+t*130:.0f}, "
             f"{700+random.uniform(-30,30):.0f} {170+t*190:.0f}, "
             f"{430+t*260+random.uniform(-40,40):.0f} {150+t*230:.0f}")
        color = [PINK, VIOLET, VIOLET, CYAN][i % 4]
        out.append(f'<path d="{d}" stroke="{color}" stroke-width="{random.uniform(.5,1.6):.1f}" opacity="{random.uniform(.2,.6):.2f}"/>')
        if i % 6 == 0:
            out.append(f'<path class="pulse" d="{d}" pathLength="100" stroke="{color}" stroke-width="2.6" style="animation-delay:-{random.uniform(0,BEAT*3):.2f}s"/>')
    return "".join(out)

def svg(w, h, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<style>text{{{MONO}}}{style}</style><rect width="{w}" height="{h}" rx="16" fill="{BG}"/>{body}</svg>')

banner_css = f"""
.pulse{{stroke-dasharray:7 193;animation:flow {BEAT*3:.2f}s linear infinite}}
@keyframes flow{{from{{stroke-dashoffset:200}}to{{stroke-dashoffset:0}}}}
.sway{{transform-origin:960px 40px;animation:sway 6s ease-in-out infinite alternate}}
@keyframes sway{{from{{transform:rotate(-2deg)}}to{{transform:rotate(2.5deg)}}}}
.heart{{transform-box:fill-box;transform-origin:center;animation:beat {BEAT:.3f}s infinite}}
@keyframes beat{{0%,45%,100%{{transform:scale(1)}}15%{{transform:scale(1.25)}}30%{{transform:scale(1.05)}}}}
.trace{{stroke-dasharray:18 82;animation:run {BEAT*4:.2f}s linear infinite}}
@keyframes run{{from{{stroke-dashoffset:100}}to{{stroke-dashoffset:0}}}}
"""
banner = f'''<g fill="none" stroke-linecap="round" class="sway">{hair()}</g>
<text x="56" y="130" font-size="78" font-weight="700" fill="{TEXT}">{NAME}</text>
<text x="60" y="172" font-size="21" fill="{CYAN}">Biomedical Engineering student</text>
<text x="60" y="202" font-size="17" fill="{VIOLET}">Python and machine learning for living signals</text>
<path class="heart" fill="{PINK}" d="M70 243 C52 231 48 222 55 216 C61 211 68 214 70 219 C72 214 79 211 85 216 C92 222 88 231 70 243Z"/>
<text x="100" y="235" font-size="16" fill="{TEXT}">72 bpm</text>
<path d="{ecg(0,1000,305,44)}" fill="none" stroke="{PINK}" stroke-width="1.5" opacity=".25"/>
<path class="trace" d="{ecg(0,1000,305,44)}" pathLength="100" fill="none" stroke="{PINK}" stroke-width="3" stroke-linejoin="round"/>'''
open("assets/banner.svg","w").write(svg(1000,360,banner_css,banner))

lines = ["$ whoami  ->  elagrnh, biomedical engineering",
         "$ python + MATLAB  # two labs, one brain",
         "$ model.fit(heartbeats, curiosity)",
         "$ status  ->  leveling up"]
T = len(lines) * 4
css, body = "", ""
for i, s in enumerate(lines):
    a, step = i*100/len(lines), 100/len(lines)
    css += (f".l{i}{{opacity:0;animation:s{i} {T}s infinite}}"
            f"@keyframes s{i}{{0%,{a:.2f}%{{opacity:0}}{a+.1:.2f}%,{a+step-.1:.2f}%{{opacity:1}}{a+step:.2f}%,100%{{opacity:0}}}}"
            f".c{i}{{animation:t{i} {T}s infinite steps(40)}}"
            f"@keyframes t{i}{{0%,{a:.2f}%{{transform:translateX(0)}}{a+step*.6:.2f}%,100%{{transform:translateX(760px)}}}}")
    body += f'<g class="l{i}"><text x="40" y="39" font-size="20" fill="{CYAN}" xml:space="preserve">{s.replace(">","&gt;")}</text><rect class="c{i}" x="38" y="12" width="760" height="40" fill="{BG}"/></g>'
open("assets/typing.svg","w").write(svg(800,62,css,body))

def save(n, w, h, css, body): open(f"assets/{n}.svg","w").write(svg(w,h,css,body))
def txt(x,y,s,size=16,fill=TEXT,extra=""): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'

# section headers with a running pulse
for n, title in [("h-vitals","Vital signs"),("h-lab","Signal lab"),("h-tools","Lab DNA"),("h-snake","Commit activity")]:
    line = ecg(330,980,38,24)
    save(n,1000,56,banner_css, txt(24,36,title,24,extra='font-weight="700"')
         + f'<path d="{line}" fill="none" stroke="{VIOLET}" opacity=".3"/><path class="trace" d="{line}" pathLength="100" fill="none" stroke="{PINK}" stroke-width="2.5"/>')

# patient monitor
def wave(y, f, amp): return "M"+" L".join(f"{x} {y+amp*f(x):.1f}" for x in range(360,961,4))
body = ""
for i,(k,v) in enumerate([("name","elagrnh"),("field","Biomedical Engineering"),("campus","Science and Research Branch"),("code","Python, MATLAB, ML")]):
    body += txt(32,44+i*52,k,13,VIOLET) + txt(32,66+i*52,v,17)
for y,label,c,f,a in [(50,"ECG",PINK,None,32),(120,"EEG",CYAN,lambda x:math.sin(x/7)*math.sin(x/31)+.4*math.sin(x/3.3),14),(185,"Breathing",VIOLET,lambda x:math.sin(x/28),18)]:
    d = ecg(360,940,y+10,a) if f is None else wave(y,f,a)
    body += txt(360,y-24,label,12,c) + f'<path d="{d}" fill="none" stroke="{c}" opacity=".25"/><path class="trace" d="{d}" pathLength="100" fill="none" stroke="{c}" stroke-width="2.5"/>'
save("monitor",1000,230,banner_css,body)

# three project cards
css = banner_css + f".bar{{transform-box:fill-box;transform-origin:bottom;animation:eq 1.6s ease-in-out infinite alternate}}@keyframes eq{{from{{transform:scaleY(.2)}}to{{transform:scaleY(1)}}}}"
def card(n,title,sub,lang,art): save(n,320,230,css, art+txt(20,160,title,22,extra='font-weight="700"')+txt(20,186,sub,13,CYAN)+txt(20,212,lang+" | planned",12,VIOLET))
d = ecg(20,300,90,55,140)
card("c-pulse","PulseNet","ECG arrhythmia classifier","Python, ML",f'<path class="trace" d="{d}" pathLength="100" fill="none" stroke="{PINK}" stroke-width="3"/><path d="{d}" fill="none" stroke="{PINK}" opacity=".3"/>')
s = "".join(f'<path class="pulse" style="animation-delay:-{i*.17:.2f}s" pathLength="100" d="M{30+i*22} 125 C{10+i*22} 90 {80+i*22} 70 {50+i*22} 20" stroke="{VIOLET}" stroke-width="3" fill="none"/><path d="M{30+i*22} 125 C{10+i*22} 90 {80+i*22} 70 {50+i*22} 20" stroke="{VIOLET}" opacity=".35" fill="none"/>' for i in range(11))
card("c-hair","StrandScope","Hair density from scalp images","Python, ML",s)
b = "".join(f'<rect class="bar" x="{22+i*14}" y="{120-h:.0f}" width="8" height="{h:.0f}" rx="3" fill="{CYAN}" style="animation-delay:-{i*.13:.2f}s"/>' for i in range(20) for h in [20+80*abs(math.sin(i*.7))])
card("c-fft","NeuroFilter","EEG filtering and FFT analysis","MATLAB",b)

# rotating DNA with the toolbox
css = ".n{animation:spin 4s ease-in-out infinite alternate}@keyframes spin{from{transform:translateY(-42px)}to{transform:translateY(42px)}}.m{animation:spin 4s ease-in-out infinite alternate-reverse}"
body = "".join(f'<g style="opacity:.8"><circle class="n" style="animation-delay:-{i*.25:.2f}s" cx="{30+i*24}" cy="80" r="6" fill="{PINK}"/><circle class="m" style="animation-delay:-{i*.25:.2f}s" cx="{30+i*24}" cy="80" r="6" fill="{CYAN}"/></g>' for i in range(40))
for i,t in enumerate(["Python","MATLAB","Machine Learning","Signal Processing"]):
    x = 30+i*240
    body += f'<rect x="{x}" y="150" width="220" height="42" rx="21" fill="none" stroke="{VIOLET}"/>' + txt(x+110,177,t,16,extra='text-anchor="middle"')
save("dna",1000,215,css,body)

# hair follicle scanner: strands grow from the scalp while a scan line sweeps
css = banner_css + f".grow{{stroke-dasharray:100;animation:grow 7s ease-out infinite}}@keyframes grow{{0%{{stroke-dashoffset:100}}60%,92%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:100}}}}.scan{{animation:scan 5s ease-in-out infinite alternate}}@keyframes scan{{from{{transform:translateX(30px)}}to{{transform:translateX(970px)}}}}"
body = txt(24,32,"Follicle scanner",20,extra='font-weight="700"') + '<path d="M0 205 Q250 188 500 205 T1000 205 V270 H0Z" fill="#2a1b45"/>'
for i in range(34):
    x, lean = 30+i*28.5, random.uniform(20,70)
    d = f"M{x:.0f} 236 C{x:.0f} 180 {x+lean*.2:.0f} 120 {x+lean:.0f} {random.uniform(55,110):.0f}"
    body += f'<path class="grow" pathLength="100" style="animation-delay:-{random.uniform(0,7):.2f}s" d="{d}" fill="none" stroke="{[VIOLET,PINK,CYAN][i%3]}" stroke-width="2.5" stroke-linecap="round"/><ellipse class="heart" cx="{x:.0f}" cy="238" rx="6" ry="9" fill="{PINK}"/>'
body += f'<g class="scan"><rect x="-18" y="46" width="36" height="210" fill="{CYAN}" opacity=".12"/><rect x="-1" y="46" width="2" height="210" fill="{CYAN}"/></g>'
save("follicle",1000,270,css,body)

# neural net reading a heartbeat
layers = [(330,4),(470,6),(610,6),(750,2)]
pts = [[(x, 150+(j-(n-1)/2)*36) for j in range(n)] for x,n in layers]
body = txt(24,32,"A network that listens to the heart",20,extra='font-weight="700"')
d = ecg(20,300,160,60,140)
body += f'<path class="trace" d="{d}" pathLength="100" fill="none" stroke="{PINK}" stroke-width="3"/>'
for l,(A,B) in enumerate(zip(pts,pts[1:])):
    for k,(a,b) in enumerate((a,b) for a in A for b in B):
        line = f"M{a[0]} {a[1]:.0f}L{b[0]} {b[1]:.0f}"
        body += f'<path d="{line}" stroke="{VIOLET}" opacity=".18"/>'
        if k%4==0: body += f'<path class="pulse" pathLength="100" style="animation-delay:-{k*.13:.2f}s" d="{line}" stroke="{CYAN}" stroke-width="2"/>'
body += "".join(f'<circle class="heart" style="animation-delay:{l*.18:.2f}s" cx="{x}" cy="{y:.0f}" r="9" fill="{[CYAN,VIOLET,VIOLET,PINK][l]}"/>' for l,p in enumerate(pts) for x,y in p)
body += txt(780,138,"normal",16) + txt(780,174,"arrhythmia",16) + txt(24,275,"concept art for PulseNet",12,VIOLET)
save("network",1000,290,banner_css,body)

# swaying hair footer
css = ".w{transform-box:fill-box;transform-origin:bottom;animation:w 3s ease-in-out infinite alternate}@keyframes w{from{transform:skewX(-14deg)}to{transform:skewX(14deg)}}"
body = "".join(f'<path class="w" style="animation-delay:-{i*.06:.2f}s" d="M{8+i*8} 110 q8 -30 0 -{35+30*abs(math.sin(i/9)):.0f}" fill="none" stroke="{[VIOLET,PINK,CYAN][i%3]}" stroke-width="1.6" stroke-linecap="round"/>' for i in range(124))
save("footer",1000,110,css,body+txt(500,34,"keep your curiosity beating",18,extra='text-anchor="middle"'))
