"""Draws the profile images (dark/light, desktop/mobile) into dist/."""
import html
import pathlib
import textwrap

OUT = pathlib.Path('dist')
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    'dark': dict(bg='#17181f', tile='#1e2029', line='#343746', ink='#f3f4f0', mut='#a9adbb', acc='#a3e635', soft='#2c3a1c', hold='#f5b942', sold='#565a6b'),
    'light': dict(bg='#f4f6ef', tile='#ffffff', line='#d3d8c8', ink='#1b1d25', mut='#535867', acc='#4d8b0b', soft='#dcefc0', hold='#c98500', sold='#b5b9c4'),
}
CSS = '<style>.s{font-family:' + SANS + '}.m{font-family:' + MONO + '}' + '''
@keyframes fill{0%,8%{transform:scaleX(.08)}45%,100%{transform:scaleX(1)}}
@keyframes blink{50%{opacity:.25}}
@keyframes scan{0%,100%{transform:translateY(0)}50%{transform:translateY(58px)}}
@keyframes draw{0%{stroke-dashoffset:170}60%,100%{stroke-dashoffset:0}}
@keyframes flow{to{stroke-dashoffset:-24}}
.f{transform-box:fill-box;transform-origin:left;animation:fill 6s ease-in-out infinite}
.b{animation:blink 3s ease-in-out infinite}.sc{animation:scan 3.6s ease-in-out infinite}
.d{stroke-dasharray:170;animation:draw 5s ease-out infinite}.w{stroke-dasharray:4 8;animation:flow 1.2s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'''


def text(x, y, s, size, fill, cls='s', weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{html.escape(s)}</text>'


def rect(x, y, w, h, r, fill, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def svg(w, h, title, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{html.escape(title)}</title>{CSS}{body}</svg>'


def delay(s, cls='f'):
    return f'class="{cls}" style="animation-delay:{s:.2f}s"'


def pipeline(c):
    edge = f'stroke="{c["line"]}" stroke-width="1.5"'
    o = f'<path class="w" d="M126 110H214" stroke="{c["acc"]}" stroke-width="3" fill="none"/>'
    o += rect(0, 16, 126, 188, 10, c['tile'], edge) + text(16, 44, 'form', 15, c['mut'], 'm')
    for i, (y, w) in enumerate([(60, 94), (98, 72), (136, 94)]):
        o += rect(16, y, 94, 26, 5, c['bg'], edge) + rect(23, y + 10, w - 14, 6, 3, c['ink'], delay(i * .5))
    o += rect(16, 174, 50, 18, 5, c['acc'])
    o += f'<path d="M170 80l26 15v30l-26 15-26-15V95z" fill="{c["soft"]}" stroke="{c["acc"]}" stroke-width="2"/>'
    o += text(170, 115, 'API', 15, c['ink'], 'm', 700, 'middle')
    o += f'<path d="M224 16h74l32 32v156H224a10 10 0 0 1-10-10V26a10 10 0 0 1 10-10z" fill="{c["tile"]}" {edge}/><path d="M298 16v32h32" fill="none" {edge}/>'
    o += text(230, 44, 'pdf', 15, c['mut'], 'm')
    for i, w in enumerate([84, 84, 60, 84, 72]):
        o += rect(230, 68 + i * 18, w, 6, 3, c['mut'], delay(1.6 + i * .25))
    return o + f'<g fill="none" stroke="{c["acc"]}" stroke-width="2.5"><circle cx="300" cy="180" r="13"/><path d="M294 180l4 5 8-10"/></g>'


def hero(c, mobile):
    role = 'Senior Node.js backend developer'
    l1, l2 = 'I turn paperwork, bookings and plot', 'maps into software people use.'
    if mobile:
        w, h = 420, 520
        b = text(28, 52, '</> Yash.dev', 17, c['acc'], 'm', 600) + text(26, 112, 'Yash Suthar', 54, c['ink'], weight=750) + text(28, 150, role, 21, c['ink'], weight=600)
        b += text(28, 186, l1, 18, c['mut']) + text(28, 211, l2, 18, c['mut']) + f'<g transform="translate(45 262)">{pipeline(c)}</g>'
    else:
        w, h = 880, 320
        b = text(40, 62, '</> Yash.dev', 17, c['acc'], 'm', 600) + text(37, 142, 'Yash Suthar', 68, c['ink'], weight=750) + text(40, 186, role, 24, c['ink'], weight=600)
        b += text(40, 230, l1, 19, c['mut']) + text(40, 257, l2, 19, c['mut']) + f'<g transform="translate(508 50)">{pipeline(c)}</g>'
    frame = rect(.75, .75, w - 1.5, h - 1.5, 16, c['bg'], f'stroke="{c["line"]}" stroke-width="1.5"')
    return svg(w, h, 'Yash Suthar, ' + role, frame + b)


def motif(kind, c):
    a = c['acc']
    if kind == 'form':
        return ''.join(rect(0, i * 18 + 6, w, 8, 4, c['sold'] if i else a, delay(i * .3)) for i, w in enumerate([60, 110, 96, 78]))
    if kind == 'qr':
        rows = ['1110111', '1010101', '1110011', '0001010', '1110110', '1010011', '1110101']
        return ''.join(rect(x * 10, y * 10, 9, 9, 0, c['ink']) for y, r in enumerate(rows) for x, v in enumerate(r) if v == '1') + rect(-8, 4, 86, 3, 1.5, a, 'class="sc"')
    if kind == 'plot':
        plots = [a, a, c['sold'], a, c['hold'], c['sold'], a, a, a, c['hold']]
        return ''.join(rect(i % 5 * 28, i // 5 * 37, 25, 34, 3, f) for i, f in enumerate(plots)) + rect(112, 37, 25, 34, 3, c['ink'], 'class="b"')
    if kind == 'farm':
        leaf = f'<path d="M34 70V34M34 48C10 48 6 28 6 18c20 0 28 12 28 30zM34 38c0-20 10-32 30-34 0 22-8 34-30 34z" fill="{c["soft"]}" stroke="{a}" stroke-width="2.5"/>'
        chat = f'<path d="M86 22h56a6 6 0 0 1 6 6v24a6 6 0 0 1-6 6h-40l-12 11V58h-4a6 6 0 0 1-6-6V28a6 6 0 0 1 6-6z" fill="none" stroke="{c["mut"]}" stroke-width="2"/>'
        return leaf + chat + ''.join(f'<circle {delay(i * .4, "b")} cx="{99 + i * 15}" cy="40" r="4" fill="{a}"/>' for i in range(3))
    return f'<path d="M0 70H150M0 70V4" stroke="{c["line"]}" stroke-width="2"/><path class="d" d="M2 68C60 66 104 50 140 8" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'


PROJECTS = [
    ('form', 'Gujarat Forms', 'Fill in a form once, download a print-ready Gujarati PDF. Run with my team.', 'Next.js · Node.js · MongoDB · Playwright'),
    ('qr', 'PassLiya', 'Event passes with QR scanning. Launching soon.', 'Next.js · MongoDB · Razorpay'),
    ('plot', 'Plot 360°', 'Plots on a satellite map, with live availability by colour.', 'Next.js · Google Maps'),
    ('farm', 'Khedut Bajar', 'Farmers list produce. Buyers message them on WhatsApp.', 'Express · MongoDB'),
    ('game', 'Real-time games', 'Multiplayer backends, built at AIS Technolabs.', 'Node.js · Socket.io'),
]


def tile(x, y, w, h, project, c, wide=False):
    kind, name, desc, tech = project
    edge = f'stroke="{c["line"]}" stroke-width="1.5"'
    o = f'<g transform="translate({x} {y})">' + rect(.75, .75, w - 1.5, h - 1.5, 14, c['tile'], edge)
    if wide:
        o += text(28, 58, name, 32, c['ink'], weight=700)
        o += ''.join(text(28, 96 + i * 25, l, 18, c['mut']) for i, l in enumerate(textwrap.wrap(desc, 31)))
        o += text(28, h - 26, tech, 14, c['acc'], 'm')
        o += f'<g transform="translate({w - 190} 38)"><path d="M8 0h108l36 36v124H8a8 8 0 0 1-8-8V8a8 8 0 0 1 8-8z" fill="{c["bg"]}" {edge}/><path d="M116 0v36h36" fill="none" {edge}/><g transform="translate(20 52)">{motif(kind, c)}</g></g>'
    else:
        o += f'<g transform="translate(26 24)">{motif(kind, c)}</g>' + text(24, 134, name, 23, c['ink'], weight=700)
        o += ''.join(text(24, 161 + i * 22, l, 16, c['mut']) for i, l in enumerate(textwrap.wrap(desc, 46 if w > 400 else 30)))
        o += text(24, h - 20, tech, 13.5, c['acc'], 'm')
    return o + '</g>'


def work(c, mobile):
    if mobile:
        w, h = 420, 5 * 256 - 16
        b = ''.join(tile(0, i * 256, 420, 240, p, c) for i, p in enumerate(PROJECTS))
    else:
        w, h = 880, 516
        b = tile(0, 0, 560, 250, PROJECTS[0], c, True) + tile(576, 0, 304, 250, PROJECTS[1], c)
        b += ''.join(tile(i * 298.67, 266, 282.67, 250, p, c) for i, p in enumerate(PROJECTS[2:]))
    return svg(w, h, 'Selected work: ' + ', '.join(p[1] for p in PROJECTS), b)


OUT.mkdir(exist_ok=True)
for name, draw in (('hero', hero), ('work', work)):
    for theme, colours in THEMES.items():
        for size in ('desktop', 'mobile'):
            (OUT / f'{name}-{size}-{theme}.svg').write_text(draw(colours, size == 'mobile'), encoding='utf-8')
