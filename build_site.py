import html, os
MP_MUSICA = "https://mpago.la/12MWRpE"
MP_SUNSET = "https://mpago.la/2SLt43t"
MP_SEBAS = "https://mpago.la/2HYoY2z"
WA_FLYER = "https://wa.me/523319780196"   # WhatsApp que aparece en flyers ES/EN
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
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.js .rv{opacity:1;transform:none}}
"""

SCRIPT = """<script>document.documentElement.classList.add('js');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));</script>"""

THEMES = {
 "encuentro": dict(bg="#F4EEE2", ink="#14262A", acc="#0E7C7B", accTxt="#F4EEE2", nav="#14262A", navtxt="#F4EEE2", card="#FBF7EE", line="#DCCDB0"),
 "musica":    dict(bg="#F3F1EA", ink="#1C2150", acc="#2B3A8C", accTxt="#F7F5EE", nav="#1C2150", navtxt="#F3F1EA", card="#FBFAF5", line="#D5D6E4"),
 "sunset":    dict(bg="#0D3A2C", ink="#F7EBD0", acc="#F7CF8A", accTxt="#0D3A2C", nav="#082A20", navtxt="#F7EBD0", card="#114A39", line="#2D6B57"),
 "sebas":     dict(bg="#0F0619", ink="#F1E9F8", acc="#B98BE0", accTxt="#0F0619", nav="#0A0412", navtxt="#F1E9F8", card="#1B0E2A", line="#3B2357"),
 "master":    dict(bg="#F4EEE2", ink="#14262A", acc="#0E7C7B", accTxt="#F4EEE2", nav="#14262A", navtxt="#F4EEE2", card="#FBF7EE", line="#DCCDB0"),
}

def vars_(t):
    return ":root{" + ";".join(f"--{k}:{v}" for k, v in t.items()) + "}"

def nav():
    return """<header class="nav"><a href="/"><img src="/assets/rz-wordmark.png" alt="Rezzonante"></a>
<nav><a href="/">Encuentro 2027</a><a href="/producciones/">Producciones</a><a href="/estudio/">Estudio</a><a href="/#contacto">Contacto</a></nav></header>"""

def footer():
    return f"""<footer id="contacto">REZZONANTE · AJIJIC, JALISCO, MÉXICO<br>
WhatsApp Estudio: <a href="{WA_STUDIO}">+52 33 5122 1400</a> · rezzonante@gmail.com</footer>"""

def page(title, theme, body, buybar=""):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Rezzonante</title>
<style>{vars_(THEMES[theme])}{BASE}</style></head><body>
{nav()}
<main>{body}</main>
{buybar}
{footer()}
{SCRIPT}
</body></html>"""

EVENTS = [
 dict(slug="musica-viva-2027", theme="musica", kicker="Miércoles 20 · Enero 2027", t="Música Viva",
      meta="6:00 pm · La Puerta Azul<br>Boulevard de Jin Xi 46, Ajijic", price="Preventa $250 MXN · $350 el día del evento",
      lineup=["Sebastián Domínguez · guitarra","Pablo Loaiza · batería","Gilberto Ríos · bajo","Eleazar Soto · saxofón"],
      tag="Música original, una sola noche, irrepetible.", mp=MP_MUSICA, flyer="flyer-musica-viva.jpg",
      cta="Comprar boletos", extra="Boletos en Mia's Boutique y en línea."),
 dict(slug="sunset-set-2027", theme="sunset", kicker="Jueves 21 · Enero 2027", t="The Sunset Set",
      meta="Cena 5:00 pm · Concierto 6:00 pm<br>Letra CH · Cosalá", price="$700 MXN · incluye cena y concierto",
      lineup=["Eleazar Soto Quartet","Cena de gala"],
      tag="One night, one sunset, never repeated. Aforo limitado.", mp=MP_SUNSET, flyer="flyer-sunset-set.jpg",
      cta="Comprar boletos", extra=""),
 dict(slug="sebastian-dominguez-2027", theme="sebas", kicker="Viernes 22 · Enero 2027", t="Sebastián Domínguez Quartet",
      meta="Cena 5:00 pm · Concierto 6:00 pm<br>4to Sentido Restaurant · Chulavista 89, San Antonio Tlayacapan", price="$700 MXN · incluye cena y concierto · bebidas aparte",
      lineup=["Sebastián Domínguez · guitarra","Pablo Loaiza · batería","Gilberto Ríos · bajo","Eleazar Soto · saxofón"],
      tag="Jazz para saborear. Una sola noche, irrepetible.", mp=MP_SEBAS, flyer="flyer-sebastian.jpg",
      cta="Comprar boletos", extra="Informes · WhatsApp 33 19 78 01 96"),
 dict(slug="master-class-2027", theme="master", kicker="Martes 19 · Enero 2027", t="Master Class · Armonía Modal",
      meta="4:00 pm – 6:00 pm · La Puerta Azul<br>Boulevard de Jin Xi 46, Ajijic", price="Entrada libre · confirma tu lugar",
      lineup=["Impartida por Sebastián Domínguez"],
      tag="Herramientas para la construcción de un pensamiento libre en la composición e interpretación.", mp=None, flyer=None,
      cta="Confirmar lugar por WhatsApp", extra=""),
]

def event_page(e):
    t = e["theme"]
    img = f'<div class="hero-img"><img src="/assets/flyers/{e["flyer"]}" alt="Flyer {html.escape(e["t"])}"></div>' if e["flyer"] else ""
    href = e["mp"] or WA_FLYER
    cta_label = e["cta"]
    buy = f'<a class="btn" href="{href}">{cta_label} →</a>'
    bar = f'<div class="buybar"><span class="serif">{html.escape(e["t"])}</span><a class="btn" href="{href}">{cta_label}</a></div>'
    lineup = "".join(f"<span class='chip'>{html.escape(x)}</span>" for x in e["lineup"])
    extra = f'<p class="small" style="margin-top:14px;opacity:.8;font-size:14px">{e["extra"]}</p>' if e["extra"] else ""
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
<section class="wrap rv" style="padding-bottom:40px"><p class="kicker">Parte del Encuentro</p><h2>4º Encuentro Internacional de Músicos de Jazz</h2>
<p>Cuatro días de jazz en Ajijic, del 19 al 22 de enero de 2027. <a href="/">Ver el programa completo →</a></p></section>
"""
    return page(e["t"], t, body, bar)

def home():
    cards = "".join(f"""<a class="box rv" href="/{e["slug"]}/" style="text-decoration:none;display:block">
<p class="kicker">{e["kicker"]}</p><h3>{html.escape(e["t"])}</h3><p class="meta">{e["meta"]}</p></a>""" for e in EVENTS if False)
    body = f"""
<section class="hero"><div class="wrap hero-grid">
 <div class="hero-copy">
  <p class="kicker">Ajijic · Jalisco · 19 – 22 enero 2027</p>
  <h1 style="margin-top:14px">Encuentro Internacional de Músicos de Jazz</h1>
  <p style="margin-top:18px">Cuatro noches de jazz junto al Lago de Chapala: una master class, tres conciertos y una sola semana de música viva.</p>
  <div style="margin-top:26px"><a class="btn" href="#programa">Ver programa →</a> <a class="btn ghost" href="/producciones/" style="margin-left:10px">Rezzonante Producciones</a></div>
 </div>
 <div class="hero-img"><img src="/assets/flyers/flyer-musica-viva.jpg" alt="Música Viva 2027"></div>
</div></section>
<div class="marquee"><div>Master Class <span>✦</span> Música Viva <span>✦</span> The Sunset Set <span>✦</span> Sebastián Domínguez Quartet <span>✦</span> Recording Session <span>✦</span></div></div>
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
"""
    return page("Encuentro Internacional de Músicos de Jazz 2027", "encuentro", body)

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

write("index.html", home())
for e in EVENTS:
    write(f"{e['slug']}/index.html", event_page(e))
print("ok")
