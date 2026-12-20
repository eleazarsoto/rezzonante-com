import html, os, json, re

_svg_n = [0]
def kit(name, label=""):
    """Inserta el SVG del kit directamente en el HTML (sin archivo externo), con ids únicos por instancia."""
    _svg_n[0] += 1
    p = f"s{_svg_n[0]}"
    raw = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg", name), encoding="utf-8").read()
    raw = re.sub(r'<\?xml[^>]*\?>', '', raw).strip()
    raw = re.sub(r'\bwidth="[^"]*"\s*height="[^"]*"', '', raw, count=1)
    ids = set(re.findall(r'\bid="([^"]+)"', raw))
    for i in ids:
        raw = raw.replace(f'id="{i}"', f'id="{p}-{i}"').replace(f'url(#{i})', f'url(#{p}-{i})').replace(f'href="#{i}"', f'href="#{p}-{i}"')
    aria = f'role="img" aria-label="{html.escape(label)}"' if label else 'aria-hidden="true" focusable="false"'
    return raw.replace('<svg ', f'<svg class="kit" {aria} style="width:100%;height:auto;display:block" ', 1)

MP_MUSICA = "https://mpago.la/12MWRpE"
MP_SUNSET = "https://mpago.la/2SLt43t"
MP_SEBAS = "https://mpago.la/2HYoY2z"
WA_FLYER = "https://wa.me/523319780196"   # WhatsApp de boletos y reservas (ver pendiente de confirmación)
WA_STUDIO = "https://wa.me/525133221400"  # Estudio

BASE = """
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:"Helvetica Neue",Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.55;overflow-x:hidden}
a{color:inherit}
img{display:block;max-width:100%}
.serif{font-family:Georgia,"Times New Roman",serif}
.kicker{font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--acc);font-weight:700}
h1,h2,h3{font-family:Georgia,"Times New Roman",serif;font-weight:400;line-height:1.05}
h1{font-size:clamp(44px,8vw,96px);letter-spacing:-.01em;font-style:italic}
h2{font-size:clamp(30px,4.5vw,52px);margin-bottom:18px}
p{font-size:clamp(16px,1.6vw,18px);max-width:62ch}
.wrap{max-width:1180px;margin:0 auto;padding:0 clamp(18px,4vw,40px)}
.nav{position:sticky;top:0;z-index:50;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap;padding:12px clamp(18px,4vw,40px);background:var(--nav);color:var(--navtxt);backdrop-filter:blur(8px)}
.nav img{height:30px;width:auto;filter:brightness(0) invert(1)}
.nav nav{display:flex;gap:18px;flex-wrap:wrap;font-size:14px}
.nav a{text-decoration:none;opacity:.85}
.nav a:hover{opacity:1;text-decoration:underline}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--acc);color:var(--accTxt);font-weight:700;text-decoration:none;padding:16px 28px;border-radius:999px;font-size:15px;letter-spacing:.02em;transition:transform .25s ease,box-shadow .25s ease,background .25s}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px -12px var(--acc)}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid currentColor}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.chip{border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:14px}
.hero{position:relative;padding:clamp(40px,8vw,96px) 0 clamp(40px,6vw,72px);overflow:hidden}
.hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(28px,5vw,64px);align-items:center}
.hero-img{border-radius:18px;overflow:hidden;box-shadow:0 30px 60px -28px rgba(0,0,0,.45);animation:float 7s ease-in-out infinite}
.hero-img img{width:100%;height:auto;transform:scale(1.04);transition:transform 1.2s ease}
.hero-img:hover img{transform:scale(1.09)}
.marquee{overflow:hidden;white-space:nowrap;background:var(--acc);color:var(--accTxt);padding:14px 0;font-family:Georgia,serif;font-style:italic;font-size:clamp(18px,2.4vw,26px)}
.marquee div{display:inline-block;padding-left:100%;animation:marq 26s linear infinite}
.marquee span{margin:0 26px}
.split{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:34px}
.box{border:1px solid var(--line);border-radius:18px;padding:clamp(20px,3vw,30px);background:var(--card);transition:transform .35s ease,box-shadow .35s ease}
.box:hover{transform:translateY(-6px);box-shadow:0 22px 40px -26px rgba(0,0,0,.45)}
.box h3{font-size:26px;font-style:italic;margin:8px 0 10px}
.meta{font-size:15px;line-height:1.65}
.tline{position:relative;margin-top:30px;padding-left:28px;border-left:2px solid var(--acc)}
.tline div{position:relative;padding:0 0 26px 10px}
.tline div::before{content:"";position:absolute;left:-37px;top:4px;width:14px;height:14px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 6px var(--bg)}
.tline b{font-family:Georgia,serif;font-weight:400;font-size:22px;display:block}
.buybar{position:sticky;bottom:0;z-index:40;display:none;justify-content:space-between;align-items:center;gap:12px;padding:12px 18px;background:var(--nav);color:var(--navtxt)}
.buybar .btn{padding:12px 20px;font-size:14px}
footer{background:var(--nav);color:var(--navtxt);font-size:14px;padding:34px clamp(18px,4vw,40px);text-align:center;margin-top:60px}
footer a{color:var(--navtxt)}
.js .rv{opacity:0;transform:translateY(26px);transition:opacity .9s ease,transform .9s ease}
.js .rv.in{opacity:1;transform:none}
@keyframes marq{to{transform:translate(-100%,0)}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@keyframes up{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
.hero-copy > *{animation:up .9s ease both}
.hero-copy > *:nth-child(2){animation-delay:.12s}.hero-copy > *:nth-child(3){animation-delay:.24s}.hero-copy > *:nth-child(4){animation-delay:.36s}
@media (max-width:820px){
 .hero-grid{grid-template-columns:1fr}
 .hero-img{order:-1;max-width:420px;margin:0 auto;width:100%}
 .nav nav{display:none}
 .buybar{display:flex}
}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#000;padding:10px 14px;border-radius:8px;z-index:99}
.skip:focus{left:12px}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px;border-radius:4px}
.faq{margin-top:28px;border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line);padding:18px 0}
.faq summary{cursor:pointer;font-family:Georgia,serif;font-size:clamp(18px,2vw,22px);list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::after{content:"+";font-family:Arial,sans-serif;font-size:24px;line-height:1;transition:transform .3s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{margin-top:10px;font-size:16px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:30px}
.stats div{border-top:2px solid var(--acc);padding-top:12px}
.stats b{display:block;font-family:Georgia,serif;font-weight:400;font-size:clamp(30px,4vw,44px);color:var(--acc)}
.stats span{font-size:14px;opacity:.85}
ART_CSS_PLACEHOLDER
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.js .rv{opacity:1;transform:none}}
"""

LOGO_CSS = """
.logos{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:30px}
.logo-card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:clamp(20px,3vw,34px);display:flex;flex-direction:column;justify-content:space-between;gap:18px;transition:transform .35s ease,box-shadow .35s ease;text-decoration:none}
.logo-card:hover{transform:translateY(-6px);box-shadow:0 22px 40px -26px rgba(0,0,0,.45)}
.logo-card .lg{display:flex;align-items:center;justify-content:center;min-height:120px}
.logo-card img{max-height:150px;width:auto;max-width:100%;object-fit:contain}
.logo-card p{font-size:14px;color:var(--ink);opacity:.85}
.portrait{display:grid;grid-template-columns:minmax(200px,.8fr) 1.2fr;gap:clamp(20px,4vw,40px);align-items:center;margin-top:34px}
.portrait img{width:100%;border-radius:18px;aspect-ratio:1/1;object-fit:cover;filter:grayscale(.15) contrast(1.05);transition:transform 1s ease}
.portrait:hover img{transform:scale(1.03)}
.team{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:28px;align-items:start}
.team figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;transition:transform .35s ease,box-shadow .35s ease}
.team figure:hover{transform:translateY(-6px);box-shadow:0 22px 40px -26px rgba(0,0,0,.45)}
.team img{width:100%;height:340px;object-fit:cover;object-position:center top;transition:transform 1s ease}
.team figure:hover img{transform:scale(1.04)}
.team figcaption{padding:14px 16px 18px;display:flex;flex-direction:column;gap:2px}
.team figcaption b{font-family:Georgia,serif;font-weight:400;font-size:20px}
.team figcaption span{font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}
@media (max-width:820px){.portrait{grid-template-columns:1fr}}
"""

SCRIPT = """<script>document.documentElement.classList.add('js');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));</script>"""

THEMES = {
 "encuentro": dict(bg="#F4EEE2", ink="#14262A", acc="#0E7C7B", accTxt="#F4EEE2", nav="#14262A", navtxt="#F4EEE2", card="#FBF7EE", line="#DCCDB0"),
 "musica":    dict(bg="#FAF8F2", ink="#262B80", acc="#353B94", accTxt="#FAF8F2", nav="#262B80", navtxt="#FAF8F2", card="#FFFFFF", line="#D9DBEA"),
 "sunset":    dict(bg="#0B1B2C", ink="#FFF3E0", acc="#F2B560", accTxt="#0B1B2C", nav="#071420", navtxt="#FFF3E0", card="#132A40", line="#24405C"),
 "sebas":     dict(bg="#0B1B2C", ink="#FFF3E0", acc="#F6A56A", accTxt="#0B1B2C", nav="#071420", navtxt="#FFF3E0", card="#132A40", line="#24405C"),
 "master":    dict(bg="#F4EEE2", ink="#14262A", acc="#0E7C7B", accTxt="#F4EEE2", nav="#14262A", navtxt="#F4EEE2", card="#FBF7EE", line="#DCCDB0"),
}

ART_CSS = """
.art{position:relative;aspect-ratio:3/4;border-radius:22px;overflow:hidden;background:var(--card);box-shadow:0 30px 60px -28px rgba(0,0,0,.5);isolation:isolate}
.art svg{position:absolute;inset:0;width:100%;height:100%}
.art .ttl{position:absolute;left:0;right:0;bottom:9%;text-align:center;padding:0 6%}
.art .ttl h4{font-family:Georgia,serif;font-weight:400;font-style:italic;line-height:.95;font-size:clamp(34px,6vw,64px)}
.art .ttl small{display:block;letter-spacing:.32em;font-size:11px;text-transform:uppercase;font-weight:700;margin-top:10px}
.art .top{position:absolute;top:7%;left:0;right:0;text-align:center;font-size:10px;letter-spacing:.3em;text-transform:uppercase;font-weight:700;opacity:.85}
.art .drift{animation:drift 14s ease-in-out infinite alternate}
@keyframes drift{from{transform:translateY(-6px) rotate(-1deg)}to{transform:translateY(8px) rotate(1deg)}}
@media (prefers-reduced-motion:reduce){.art .drift{animation:none}}
"""

def art_musica(t):
    return f"""<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="gm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B3A8C"/><stop offset="1" stop-color="#8FA3D6"/></linearGradient></defs>
<rect width="300" height="400" fill="#F3F1EA"/>
<g stroke="#2B3A8C" stroke-opacity=".10">{''.join(f'<line x1="0" y1="{y}" x2="300" y2="{y}"/>' for y in range(40,400,12))}</g>
<g class="drift"><circle cx="150" cy="150" r="104" fill="url(#gm)"/>
<circle cx="196" cy="110" r="22" fill="#F3F1EA" opacity=".9"/>
<text x="150" y="196" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-weight="700" font-size="92" fill="#F3F1EA">20</text></g>
<text x="150" y="300" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-weight="700" font-size="34" letter-spacing="2" fill="#2B3A8C">MÚSICA VIVA</text>
<rect x="34" y="318" width="232" height="26" fill="#2B3A8C"/>
<text x="150" y="336" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="12" fill="#F3F1EA">4º Encuentro · Ajijic 2027</text></svg>"""

def art_sunset(t):
    return f"""<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17614B"/><stop offset=".6" stop-color="#0D3A2C"/><stop offset="1" stop-color="#082A20"/></linearGradient>
<linearGradient id="gsun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7CF8A"/><stop offset="1" stop-color="#E9A65A"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#gs)"/>
<circle cx="150" cy="190" r="86" fill="url(#gsun)" class="drift"/>
<g fill="#0D3A2C">{''.join(f'<rect x="60" y="{y}" width="180" height="{h}"/>' for y,h in [(196,4),(212,3),(226,3),(238,2)])}</g>
<g stroke="#F7CF8A" stroke-opacity=".45" stroke-width="2">{''.join(f'<line x1="70" y1="{y}" x2="230" y2="{y}"/>' for y in range(262,300,10))}</g>
<text x="150" y="346" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="30" fill="#F7EBD0">The Sunset Set</text>
<text x="150" y="368" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="10" letter-spacing="4" fill="#F7CF8A">ONE NIGHT · ONE SUNSET</text></svg>"""

def art_sebas(t):
    return f"""<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><radialGradient id="gb" cx=".5" cy=".28" r=".75"><stop offset="0" stop-color="#6A3A9A"/><stop offset=".55" stop-color="#2A1140"/><stop offset="1" stop-color="#0F0619"/></radialGradient></defs>
<rect width="300" height="400" fill="url(#gb)"/>
<g fill="#B98BE0">{''.join(f'<circle cx="{x}" cy="{y}" r="{r}" opacity="{o}"/>' for x,y,r,o in [(56,96,20,.18),(236,74,30,.14),(258,196,14,.22),(44,232,26,.14),(200,262,18,.2),(120,44,10,.25)])}</g>
<ellipse cx="150" cy="170" rx="70" ry="90" fill="#F1E9F8" opacity=".08" class="drift"/>
<text x="150" y="252" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="40" fill="#F1E9F8">Sebastián</text>
<text x="150" y="292" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="40" fill="#F1E9F8">Domínguez</text>
<text x="150" y="324" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="12" letter-spacing="8" fill="#B98BE0">QUARTET</text>
<text x="150" y="366" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="10" letter-spacing="3" fill="#F1E9F8">JAZZ PARA SABOREAR · 22 ENE</text></svg>"""

def art_master(t):
    return f"""<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<rect width="300" height="400" fill="#F4EEE2"/>
<g stroke="#0E7C7B" stroke-width="1.5" fill="none">{''.join(f'<path d="M30 {y} Q75 {y-14} 150 {y} T270 {y}"/>' for y in range(120,300,20))}</g>
<circle cx="150" cy="150" r="46" fill="#0E7C7B" class="drift"/>
<text x="150" y="330" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="30" fill="#14262A">Armonía Modal</text>
<text x="150" y="354" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="10" letter-spacing="3" fill="#0E7C7B">MASTER CLASS · ENTRADA LIBRE</text></svg>"""

ART = {"musica": art_musica, "sunset": art_sunset, "sebas": art_sebas, "master": art_master}

def vars_(t):
    return ":root{" + ";".join(f"--{k}:{v}" for k, v in t.items()) + "}"

def nav():
    return """<header class="nav"><a href="/"><img src="/assets/rz-wordmark.png" alt="Rezzonante"></a>
<nav><a href="/">Encuentro 2027</a><a href="/producciones/">Producciones</a><a href="/estudio/">Estudio</a><a href="/#contacto">Contacto</a></nav></header>"""

def footer():
    return f"""<footer id="contacto">REZZONANTE · AJIJIC, JALISCO, MÉXICO<br>
WhatsApp Estudio: <a href="{WA_STUDIO}">+52 33 5122 1400</a> · rezzonante@gmail.com</footer>"""

def page(title, theme, body, buybar="", desc="", image="/assets/rz-wordmark.png", jsonld=None):
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Rezzonante</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)} · Rezzonante"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="https://rezzonante.com{image}"><meta property="og:type" content="website">
<meta name="theme-color" content="{THEMES[theme]['nav']}">
<link rel="preconnect" href="https://mpago.la">
{ld}
<style>{vars_(THEMES[theme])}{BASE}{ART_CSS}{LOGO_CSS}</style></head><body>
<a class="skip" href="#contenido">Saltar al contenido</a>
{nav()}
<main id="contenido">{body}</main>
{buybar}
{footer()}
{SCRIPT}
</body></html>"""

EVENTS = [
 dict(slug="musica-viva-2027", start="2027-01-20T18:00-06:00", end="2027-01-20T21:00-06:00", venue="La Puerta Azul", street="Boulevard de Jin Xi 46", price_num=250, theme="musica", kicker="Miércoles 20 · Enero 2027", t="Música Viva",
      meta="6:00 pm · La Puerta Azul<br>Boulevard de Jin Xi 46, Ajijic", price="Preventa $250 MXN · $350 el día del evento",
      lineup=["Sebastián Domínguez · guitarra","Pablo Loaiza · batería","Gilberto Ríos · bajo","Eleazar Soto · saxofón"],
      tag="Música original, una sola noche, irrepetible.", mp=MP_MUSICA, flyer="flyer-musica-viva.jpg",
      cta="Comprar boletos", extra="Boletos en Mia's Boutique y en línea."),
 dict(slug="sunset-set-2027", start="2027-01-21T18:00-06:00", end="2027-01-21T21:00-06:00", venue="Letra CH", street="Cosalá", price_num=700, theme="sunset", kicker="Jueves 21 · Enero 2027", t="The Sunset Set",
      meta="Cena 5:00 pm · Concierto 6:00 pm<br>Letra CH · Cosalá", price="$700 MXN · incluye cena y concierto",
      lineup=["Eleazar Soto Quartet","Cena de gala"],
      tag="One night, one sunset, never repeated. Aforo limitado.", mp=MP_SUNSET, flyer="flyer-sunset-set.jpg",
      cta="Comprar boletos", extra=""),
 dict(slug="sebastian-dominguez-2027", start="2027-01-22T18:00-06:00", end="2027-01-22T21:00-06:00", venue="4to Sentido Restaurant", street="Chulavista 89, San Antonio Tlayacapan", price_num=700, theme="sebas", kicker="Viernes 22 · Enero 2027", t="Sebastián Domínguez Quartet",
      meta="Cena 5:00 pm · Concierto 6:00 pm<br>4to Sentido Restaurant · Chulavista 89, San Antonio Tlayacapan", price="$700 MXN · incluye cena y concierto · bebidas aparte",
      lineup=["Sebastián Domínguez · guitarra","Pablo Loaiza · batería","Gilberto Ríos · bajo","Eleazar Soto · saxofón"],
      tag="Jazz para saborear. Una sola noche, irrepetible.", mp=MP_SEBAS, flyer="flyer-sebastian.jpg",
      cta="Comprar boletos", extra="Informes · WhatsApp 33 19 78 01 96"),
 dict(slug="master-class-2027", start="2027-01-19T16:00-06:00", end="2027-01-19T18:00-06:00", venue="La Puerta Azul", street="Boulevard de Jin Xi 46", price_num=0, theme="master", kicker="Martes 19 · Enero 2027", t="Master Class · Armonía Modal",
      meta="4:00 pm – 6:00 pm · La Puerta Azul<br>Boulevard de Jin Xi 46, Ajijic", price="Entrada libre · confirma tu lugar",
      lineup=["Impartida por Sebastián Domínguez"],
      tag="Herramientas para la construcción de un pensamiento libre en la composición e interpretación.", mp=None, flyer=None,
      cta="Confirmar lugar por WhatsApp", extra=""),
]

def event_page(e):
    t = e["theme"]
    hero_svg = {"musica-viva-2027":("azul_hero_completo.svg","Ilustración Música Viva"),"sunset-set-2027":("color_hero_atardecer.svg","Ilustración The Sunset Set"),"sebastian-dominguez-2027":("color_hero_noche.svg","Ilustración Sebastián Domínguez"),"master-class-2027":("azul_saxofon.svg","Ilustración Master Class")}[e["slug"]]
    img = f'<div class="hero-img">{kit(hero_svg[0], hero_svg[1])}</div>'
    href = e["mp"] or WA_FLYER
    cta_label = e["cta"]
    e.setdefault("faq_buy", "Usa el botón de compra: el pago se procesa en Mercado Pago." if e["mp"] else "Confirma tu lugar escribiendo por WhatsApp; la entrada es libre.")
    buy = f'<a class="btn" href="{href}">{cta_label} →</a>'
    bar = f'<div class="buybar"><span class="serif">{html.escape(e["t"])}</span><a class="btn" href="{href}">{cta_label}</a></div>'
    lineup = "".join(f"<span class='chip'>{html.escape(x)}</span>" for x in e["lineup"])
    extra = f'<p class="small" style="margin-top:14px;opacity:.8;font-size:14px">{e["extra"]}</p>' if e["extra"] else ""
    portrait = ""
    org_map = {
      "musica-viva-2027": ('/assets/kit/lagosuena_emblema.png', 'El Lago Suena · Sede: La Puerta Azul'),
      "sebastian-dominguez-2027": ('/assets/kit/4to_sentido.png', 'Sede: 4to Sentido Restaurant'),
      "sunset-set-2027": ('/assets/kit/letra_ch_color.png', 'Sede: Letra CH'),
      "master-class-2027": ('/assets/kit/puerta_azul_azul_completo.png', 'Sede: La Puerta Azul'),
    }
    src, label = org_map[e["slug"]]
    org = f'<a class="logo-card" href="/producciones/"><div class="lg"><img src="{src}" alt="{html.escape(label)}" loading="lazy"></div><p>{html.escape(label)}</p></a>'
    body = f"""
<section class="hero"><div class="wrap hero-grid">
 <div class="hero-copy">
  <p class="kicker">{e["kicker"]} · Encuentro Ajijic 2027</p>
  <h1 style="margin-top:14px">{html.escape(e["t"])}</h1>
  <p style="margin-top:18px">{e["tag"]}</p>
  <div class="meta" style="margin-top:22px">{e["meta"]}<br><strong>{e["price"]}</strong></div>
  <div style="margin-top:26px">{buy}</div>{extra}
 </div>
 {img}
</div></section>
<div class="marquee"><div>{" <span>✦</span> ".join(html.escape(x) for x in e["lineup"])} <span>✦</span> {html.escape(e["t"])}</div></div>
<section class="wrap rv" style="padding:clamp(40px,6vw,80px) 0"><p class="kicker">Lineup</p><h2>Quiénes tocan</h2><div class="chips">{lineup}</div></section>
{portrait}
<section class="wrap rv" style="padding-bottom:20px"><p class="kicker">Organiza</p><div class="logos" style="margin-top:14px">{org}</div></section>
<section class="wrap rv" style="padding-bottom:20px"><p class="kicker">Preguntas frecuentes</p><h2>Antes de llegar</h2>
<div class="faq">
<details><summary>¿Cómo compro boletos?</summary><p>{e["faq_buy"]}</p></details>
<details><summary>¿Dónde es el evento?</summary><p>{e["venue"]}, {e["street"]}, Ajijic, Jalisco.</p></details>
<details><summary>¿Hay estacionamiento o llegada en transporte?</summary><p>Consulta la dirección en el mapa de Google antes de salir; te recomendamos llegar 20 minutos antes del inicio.</p></details>
</div></section>
<section class="wrap rv" style="padding-bottom:40px"><p class="kicker">Parte del Encuentro</p><h2>4º Encuentro Internacional de Músicos de Jazz</h2>
<p>Cuatro días de jazz en Ajijic, del 19 al 22 de enero de 2027. <a href="/">Ver el programa completo →</a></p></section>
"""
    ev = {"@context":"https://schema.org","@type":"MusicEvent" if e["slug"]!="master-class-2027" else "EducationEvent",
          "name": e["t"], "startDate": e["start"], "endDate": e["end"], "eventStatus":"https://schema.org/EventScheduled",
          "eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
          "location":{"@type":"Place","name":e["venue"],"address":{"@type":"PostalAddress","streetAddress":e["street"],"addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"}},
          "performer":[{"@type":"Person","name":n.split(" · ")[0]} for n in e["lineup"]],
          "organizer":{"@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/"},
          "image":["https://rezzonante.com/assets/rz-wordmark.png"]}
    if e["mp"]:
        ev["offers"]={"@type":"Offer","url":e["mp"],"price":e["price_num"],"priceCurrency":"MXN","availability":"https://schema.org/InStock","validFrom":"2026-12-19"}
    return page(e["t"], t, body, bar, desc=e["tag"], image="/assets/rz-wordmark.png", jsonld=ev)

def home():
    cards = "".join(f"""<a class="box rv" href="/{e["slug"]}/" style="text-decoration:none;display:block">
<p class="kicker">{e["kicker"]}</p><h3>{html.escape(e["t"])}</h3><p class="meta">{e["meta"]}</p></a>""" for e in EVENTS if False)
    body = f"""
<section class="hero" aria-labelledby="t-home"><div class="wrap hero-grid">
 <div class="hero-copy">
  <p class="kicker">Ajijic · Jalisco · 19 – 22 enero 2027</p>
  <h1 id="t-home" style="margin-top:14px">Encuentro Internacional de Músicos de Jazz</h1>
  <p style="margin-top:18px">Cuatro noches de jazz junto al Lago de Chapala: una master class, tres conciertos y una sola semana de música viva.</p>
  <div style="margin-top:26px"><a class="btn" href="#programa">Ver programa →</a> <a class="btn ghost" href="/producciones/" style="margin-left:10px">Rezzonante Producciones</a></div>
 </div>
 <div class="hero-img">{kit("azul_hero_completo.svg", "Ilustración Encuentro 2027")}</div>
</div></section>
<div class="marquee"><div>Master Class <span>✦</span> Música Viva <span>✦</span> The Sunset Set <span>✦</span> Sebastián Domínguez Quartet <span>✦</span> Recording Session <span>✦</span></div></div>
<section class="wrap rv" aria-label="Cifras"><div class="stats">
<div><b>135+</b><span>conciertos producidos</span></div><div><b>25+</b><span>años enseñando música</span></div><div><b>7</b><span>países en el escenario</span></div><div><b>8</b><span>temporadas de El Lago Suena</span></div></div></section>
<section class="wrap rv" style="padding:clamp(40px,6vw,70px) 0 10px"><p class="kicker">Lineup</p><h2>Quiénes tocan</h2>
<div class="team">
 <figure><img src="/assets/photos/gilberto-rios.jpg" alt="Gilberto Ríos tocando el contrabajo" loading="lazy" width="800" height="533"><figcaption><b>Gilberto Ríos</b><span>Contrabajo</span></figcaption></figure>
 <figure><img src="/assets/photos/pablo-loaiza.jpg" alt="Pablo Loaiza en la batería" loading="lazy" width="800" height="533"><figcaption><b>Pablo Loaiza</b><span>Batería</span></figcaption></figure>
 <figure><img src="/assets/photos/sebastian-dominguez.jpg" alt="Sebastián Domínguez con su guitarra" loading="lazy" width="800" height="622"><figcaption><b>Sebastián Domínguez</b><span>Guitarra</span></figcaption></figure>
 <figure><img src="/assets/photos/eleazar-soto.jpg" alt="Eleazar Soto con su saxofón" loading="lazy" width="800" height="800"><figcaption><b>Eleazar Soto</b><span>Saxofón</span></figcaption></figure>
</div></section>
<section id="programa" class="wrap rv" style="padding:clamp(48px,7vw,90px) 0 20px"><p class="kicker">Programa</p><h2>Cuatro días</h2>
<div class="tline">
 <div><b>Martes 19 de enero</b>Master Class «Armonía Modal» con Sebastián Domínguez · 4:00–6:00 pm · entrada libre</div>
 <div><b>Miércoles 20 de enero</b>Música Viva · 6:00 pm · La Puerta Azul</div>
 <div><b>Jueves 21 de enero</b>The Sunset Set · cena 5:00 pm · concierto 6:00 pm · Letra CH, Cosalá</div>
 <div><b>Viernes 22 de enero</b>Sebastián Domínguez Quartet · cena 5:00 pm · concierto 6:00 pm · 4to Sentido</div>
</div></section>
<section class="wrap" style="padding:20px 0 40px"><div class="split">
 <a class="box rv" href="/master-class-2027/" style="text-decoration:none"><p class="kicker">Gratis · 19 ene</p><h3>Master Class</h3><p class="meta">Armonía Modal · La Puerta Azul</p></a>
 <a class="box rv" href="/musica-viva-2027/" style="text-decoration:none"><p class="kicker">20 ene · $250 MXN</p><h3>Música Viva</h3><p class="meta">Sebastián, Pablo, Gilberto y Eleazar</p></a>
 <a class="box rv" href="/sunset-set-2027/" style="text-decoration:none"><p class="kicker">21 ene · $700 MXN</p><h3>The Sunset Set</h3><p class="meta">Cena de gala · Letra CH, Cosalá</p></a>
 <a class="box rv" href="/sebastian-dominguez-2027/" style="text-decoration:none"><p class="kicker">22 ene · $700 MXN</p><h3>Sebastián Domínguez</h3><p class="meta">Quartet · 4to Sentido</p></a>
</div></section>
<section class="wrap rv" style="padding:30px 0 10px"><p class="kicker">Cuatro momentos</p><h2>Un disco por noche</h2>
<div class="logos">
 <div class="logo-card"><div class="lg">{kit("azul_disco_dia.svg","19 de enero · día")}</div><p>19 ene · Master Class · día</p></div>
 <div class="logo-card"><div class="lg">{kit("azul_disco_tarde.svg","20 de enero · tarde")}</div><p>20 ene · Música Viva · tarde</p></div>
 <div class="logo-card"><div class="lg">{kit("color_disco_tarde.svg","21 de enero · atardecer")}</div><p>21 ene · The Sunset Set · atardecer</p></div>
 <div class="logo-card"><div class="lg">{kit("color_disco_noche.svg","22 de enero · noche")}</div><p>22 ene · Sebastián Domínguez · noche</p></div>
</div></section>
<section class="wrap rv" style="padding:30px 0 60px"><p class="kicker">Rezzonante</p><h2>Proyectos</h2>
<div class="logos">
 <a class="logo-card" href="/producciones/"><div class="lg"><img src="/assets/site/ciclo-jazz-2026.png" alt="Ciclo Internacional de Jazz El Lago Suena 2026" loading="lazy"></div><p>Historia · El Lago Suena 2026</p></a>
 <a class="logo-card" href="/producciones/"><div class="lg"><img src="/assets/site/juntos-lago-suene.png" alt="Juntos hacemos que el Lago suene" loading="lazy"></div><p>Juntos hacemos que el Lago suene</p></a>
 <a class="logo-card" href="/producciones/"><div class="lg"><img src="/assets/site/speakeasy.png" alt="Lakeside Speakeasy" loading="lazy"></div><p>Lakeside Speakeasy</p></a>
 <a class="logo-card" href="/estudio/"><div class="lg"><img src="/assets/site/rz-studio.png" alt="Rezzonante Studio" loading="lazy"></div><p>Rezzonante Estudio · clases</p></a>
</div></section>
"""
    return page("Encuentro Internacional de Músicos de Jazz 2027", "encuentro", body, desc="Cuatro noches de jazz en Ajijic, Jalisco, del 19 al 22 de enero de 2027.", jsonld={"@context":"https://schema.org","@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/","address":{"@type":"PostalAddress","addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"},"email":"rezzonante@gmail.com"})

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

write("index.html", home())
for e in EVENTS:
    write(f"{e['slug']}/index.html", event_page(e))
print("ok")
