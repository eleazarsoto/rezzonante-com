import html, os
MP_MUSICA = "https://mpago.la/12MWRpE"
MP_SUNSET = "https://mpago.la/2SLt43t"
WA_SITE = "https://wa.me/525133221400"
WA_FLYER = "https://wa.me/523351221400"
WA_SENTIDO = "https://wa.me/523346693622"

CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,"Times New Roman",serif;color:#16282A;background:#F6EEDF}
a{color:inherit}
.nav{display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:center;align-items:center;padding:14px 18px;background:#16282A;font-family:Arial,sans-serif;font-size:14px}
.nav a{color:#F6EEDF;text-decoration:none}
.nav img{height:28px}
.wrap{max-width:980px;margin:0 auto;padding:34px 20px 56px}
.kicker{font-family:Arial,sans-serif;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#0E9594}
h1{font-size:44px;font-weight:400;font-style:italic;line-height:1.08;margin:14px 0 8px}
h2{font-size:26px;font-weight:400;margin:34px 0 10px}
p{font-size:17px;line-height:1.6}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:28px}
.card{background:#FBF5E9;border:1px solid #E7D7BB;border-radius:14px;padding:22px;text-decoration:none;display:block}
.card h3{font-size:24px;font-weight:400;font-style:italic;margin:6px 0 10px}
.meta{font-family:Arial,sans-serif;font-size:14px;line-height:1.55}
.btn{display:inline-block;background:#0E9594;color:#F6EEDF;font-family:Arial,sans-serif;font-weight:700;text-decoration:none;padding:14px 26px;border-radius:999px;font-size:15px;margin-top:12px}
.btn.alt{background:#16282A}
.small{font-family:Arial,sans-serif;font-size:13px;opacity:.8}
footer{background:#16282A;color:#F6EEDF;font-family:Arial,sans-serif;font-size:13px;padding:24px 20px;text-align:center}
footer a{color:#F6EEDF}
"""

def nav(home=False):
    return f"""<nav class="nav"><a href="/"><img src="/assets/rz-wordmark.png" alt="Rezzonante"></a>
<a href="/">Encuentro 2027</a><a href="/producciones/">Rezzonante Producciones</a><a href="/estudio/">Rezzonante Estudio</a><a href="/#contacto">Contacto</a></nav>"""

FOOT = f"""<footer id="contacto">REZZONANTE · AJIJIC, JALISCO, MÉXICO<br>
WhatsApp Estudio: <a href="{WA_SITE}">+52 33 5122 1400</a> · rezzonante@gmail.com</footer>"""

def page(title, body):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Rezzonante</title>
<style>{CSS}</style></head><body>
{nav()}
<main class="wrap">{body}</main>
{FOOT}
</body></html>"""

events = [
 dict(slug="musica-viva-2027", t="Música Viva", meta="Miércoles 20 de enero de 2027 · 6:00 pm<br>La Puerta Azul · Boulevard de Jin Xi 46, Ajijic<br>Preventa $250 MXN · $350 el día del evento", mp=MP_MUSICA,
      art="Sebastián Domínguez · Pablo Loaiza · Gilberto Ríos · Eleazar Soto",
      desc="Música original, una sola noche, irrepetible. Costa Rica · México."),
 dict(slug="sunset-set-2027", t="The Sunset Set", meta="Jueves 21 de enero de 2027 · cena 5:00 pm · concierto 6:00 pm<br>Letra CH · Cosalá<br>$700 MXN (incluye cena y concierto)", mp=MP_SUNSET,
      art="Eleazar Soto Quartet · Gala Dinner",
      desc="One night, one sunset, never repeated. Aforo limitado."),
 dict(slug="master-class-2027", t="Master Class · Armonía Modal", meta="Martes 19 de enero de 2027 · 4:00 pm – 6:00 pm<br>La Puerta Azul · Boulevard de Jin Xi 46, Ajijic<br>Entrada libre · Taller de la residencia artística", mp=None,
      art="Impartida por Sebastián Domínguez",
      desc="Herramientas para la construcción de un pensamiento libre en la composición e interpretación. Confirma tu lugar por WhatsApp."),
 dict(slug="sebastian-dominguez-2027", t="Sebastián Domínguez Quartet", meta="Viernes 22 de enero de 2027 · cena 5:00 pm · concierto 6:00 pm<br>4to Sentido Restaurant · Chulavista 89, San Antonio Tlayacapan<br>$700 MXN (incluye cena y concierto) · Bebidas aparte", mp="https://mpago.la/2HYoY2z",
      art="Sebastián Domínguez Quartet",
      desc="Jazz para saborear, una sola noche, irrepetible. Con Pablo Loaiza (batería), Gilberto Ríos (contrabajo) y Eleazar Soto (saxofón). Reservaciones y boletos en 4to Sentido: 33 4669 3622."),
]

# Encuentro home
cards = "".join(f"""<a class="card" href="/{e['slug']}/"><div class="kicker">Ajijic 2027</div><h3>{html.escape(e['t'])}</h3>
<div class="meta">{e['meta']}</div><p class="small">{html.escape(e['art'])}</p></a>""" for e in events)
home_body = f"""<div class="kicker">4.º Encuentro Internacional de Músicos de Jazz · Ajijic 2027</div>
<h1>Música viva en el Lago de Chapala</h1>
<p>Una residencia del 19 al 22 de enero de 2027, con master class y tres conciertos, en tres espacios de Ajijic, con identidad propia cada uno. Elige un concierto para ver los detalles y comprar boletos en línea.</p>
<div class="grid">{cards}</div>
<h2>Rezzonante</h2>
<p>Rezzonante es un ecosistema de música en Ajijic, fundado en 2017. Tiene dos brazos: <a href="/producciones/">Rezzonante Producciones</a>, que organiza conciertos, la historia y los datos de cada temporada, y <a href="/estudio/">Rezzonante Estudio</a>, con clases y grabación.</p>
"""
open("index.html","w",encoding="utf-8").write(page("4.º Encuentro Internacional de Músicos de Jazz · Ajijic 2027", home_body))

for e in events:
    os.makedirs(e["slug"], exist_ok=True)
    if e["mp"]:
        cta = f'<a class="btn" href="{e["mp"]}">Comprar boletos en línea</a>'
    else:
        cta = f'<a class="btn alt" href="{WA_SENTIDO if e["slug"]=="sebastian-dominguez-2027" else WA_FLYER}">Reservar por WhatsApp</a>'
    body = f"""<div class="kicker"><a href="/">← Encuentro 2027</a></div>
<h1>{html.escape(e['t'])}</h1>
<div class="meta" style="font-size:16px;margin:10px 0 18px">{e['meta']}</div>
<p>{html.escape(e['desc'])}</p>
<p class="small">{html.escape(e['art'])}</p>
{cta}
<p class="small">Informes por WhatsApp: 33 51 22 14 00.</p>"""
    open(f"{e['slug']}/index.html","w",encoding="utf-8").write(page(e["t"]+" · Encuentro 2027", body))
print("ok")
