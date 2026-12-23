import re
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
WA_FLYER = "https://wa.me/523351221400"   # WhatsApp de boletos y reservas (ver pendiente de confirmación)
WA_STUDIO = "https://wa.me/523351221400"  # Estudio

BASE = """
.lang-sw{display:inline-flex;gap:4px;margin-left:14px;vertical-align:middle}.lang-sw a{padding:3px 9px;border:1px solid rgba(255,255,255,.45);border-radius:999px;font-size:12px;letter-spacing:.06em;opacity:.8}.lang-sw a.on{opacity:1;background:rgba(255,255,255,.18)}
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
.nav{position:sticky;top:0;z-index:1000;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap;padding:12px clamp(18px,4vw,40px);background:var(--nav);color:var(--navtxt);backdrop-filter:blur(8px)}
.nav .brand{font-family:Georgia,serif;font-style:italic;font-size:20px;color:var(--navtxt);text-decoration:none}
.nav nav{display:flex;gap:18px;flex-wrap:wrap;font-size:14px}body>.nav.nav{position:sticky;top:0;z-index:1000}.marquee a{color:inherit;text-decoration:none}.marquee a:hover{text-decoration:underline}.prog-link{display:block;color:inherit;text-decoration:none}.prog-link:hover{opacity:.8}.prog-go{display:inline-block;margin-left:4px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;text-decoration:underline;text-underline-offset:4px}.act-menu{position:relative}.act-menu summary{cursor:pointer;list-style:none}.act-menu summary::-webkit-details-marker{display:none}.act-menu summary::after{content:" ▾";font-size:11px}.act-menu>div{position:absolute;z-index:1001;top:calc(100% + 10px);left:-8px;display:grid;gap:10px;min-width:240px;padding:14px 16px;background:var(--nav);color:var(--navtx);border-radius:12px;box-shadow:0 18px 36px -18px rgba(0,0,0,.5);z-index:60}.act-menu>div a{white-space:nowrap}
.nav a{text-decoration:none;opacity:.85}
.nav a:hover{opacity:1;text-decoration:underline}
.btn{min-height:44px;display:inline-flex;align-items:center;gap:10px;background:var(--acc);color:var(--accTxt);font-weight:700;text-decoration:none;padding:16px 28px;border-radius:999px;font-size:15px;letter-spacing:.02em;transition:transform .25s ease,box-shadow .25s ease,background .25s}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px -12px var(--acc)}
.btn.ghost{background:transparent;color:var(--ink);border:1.5px solid currentColor}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.chip{border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:14px}
.hero{position:relative;z-index:1;padding:clamp(40px,8vw,96px) 0 clamp(40px,6vw,72px);overflow:hidden}
body>*:not(.site-back):not(.site-back-img){position:relative;z-index:1}
section,footer,main{position:relative;z-index:2}
.site-back{position:fixed;z-index:0;top:0;right:0;height:100vh;aspect-ratio:3/4;pointer-events:none;overflow:hidden;opacity:.22}
.site-back::after{content:"";position:absolute;inset:0;background:linear-gradient(to right,var(--bg) 18%,rgba(0,0,0,0) 62%)}
.site-parts{position:fixed;z-index:0;top:56px;right:0;width:min(62vw,980px);height:calc(100vh - 56px);pointer-events:none}
.site-parts::after{content:"";position:absolute;inset:0;background:linear-gradient(to right,var(--bg) 14%,rgba(0,0,0,0) 55%)}
.site-parts .pt{position:absolute;height:auto;display:block;animation:sebflot 10s ease-in-out infinite alternate}
.site-parts .pt-disco_tarde{animation-duration:14s}
.sb-photo{display:block;width:100%;max-width:480px;height:auto;margin-left:auto;aspect-ratio:3/4;object-fit:contain;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}
.fly-photo{position:relative;width:100%;max-width:460px;aspect-ratio:4/5;margin-left:auto}
.fly-photo .ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;box-shadow:0 30px 60px -22px rgba(0,0,0,.65)}
.fly-photo .badge{position:absolute;z-index:4;right:4%;top:4%;width:112px;height:112px;border-radius:50%;display:grid;place-items:center;text-align:center;font-weight:700;letter-spacing:.14em;line-height:1.05;background:var(--acc);color:var(--accTxt);font-size:13px}
.fly-photo .badge b{display:block;font-size:44px;letter-spacing:0;line-height:1}
@media (max-width:820px){.site-parts{display:none}.sb-photo{max-width:100%}}
.site-back-img{position:fixed;z-index:0;right:-6%;bottom:-3%;width:min(56vw,860px);height:auto;opacity:.3;pointer-events:none}
@media (max-width:820px){.site-back{height:auto;width:100vw;top:auto;bottom:0;right:auto;left:0;aspect-ratio:3/4;opacity:.16}.site-back::after{background:linear-gradient(to bottom,var(--bg) 0,rgba(0,0,0,0) 60%)}.site-back-img{display:none}}
.hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(28px,5vw,64px);align-items:center}
.hero-img{border-radius:18px;overflow:hidden;box-shadow:0 30px 60px -28px rgba(0,0,0,.45);animation:float 7s ease-in-out infinite}
.hero-img img{width:100%;height:auto;transform:scale(1.04);transition:transform 1.2s ease}
.hero-img:hover img{transform:scale(1.09)}
.marquee{overflow:hidden;white-space:nowrap;background:var(--acc);color:var(--accTxt);padding:14px 0;font-family:Georgia,serif;font-style:italic;font-size:clamp(18px,2.4vw,26px)}
.marquee div{display:inline-block;padding-left:100%;animation:marq 26s linear infinite}
.marquee span{margin:0 26px}
.split{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:34px}
.box{color:var(--ink);border:1px solid var(--line);border-radius:18px;padding:clamp(20px,3vw,30px);background:var(--card);transition:transform .35s ease,box-shadow .35s ease}
.box:hover{transform:translateY(-6px);box-shadow:0 22px 40px -26px rgba(0,0,0,.45)}
.box h3{font-size:26px;font-style:italic;margin:8px 0 10px}
.meta{font-size:15px;line-height:1.65;opacity:.92}
.tline{position:relative;margin-top:30px;padding-left:28px;border-left:2px solid var(--acc)}
.tline div{position:relative;padding:0 0 26px 10px}
.tline div::before{content:"";position:absolute;left:-37px;top:4px;width:14px;height:14px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 6px var(--bg)}
.tline b{font-family:Georgia,serif;font-weight:400;font-size:22px;display:block}
.buybar{position:sticky;bottom:0;z-index:40;display:none;justify-content:space-between;align-items:center;gap:12px;padding:12px 18px;background:var(--nav);color:var(--navtxt)}
.buybar .btn{padding:12px 20px;font-size:14px}
footer{background:var(--nav);color:var(--navtxt);font-size:14px;padding:34px clamp(18px,4vw,40px);text-align:center;margin-top:60px}
footer a{color:var(--navtxt)}
.js .rv{opacity:0;transform:translateY(12px);transition:opacity .35s ease,transform .35s ease}
.js .rv.in{opacity:1;transform:none}
@keyframes marq{to{transform:translate(-100%,0)}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@keyframes up{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
.hero-copy > *{animation:up .9s ease both}
.hero-copy > *:nth-child(2){animation-delay:.12s}.hero-copy > *:nth-child(3){animation-delay:.24s}.hero-copy > *:nth-child(4){animation-delay:.36s}
@media (max-width:820px){
 .hero-grid{grid-template-columns:1fr}
 .hero-grid>.hero-copy{order:1}
 .hero-grid>.hero-img,.hero-grid>.hero-scene{order:2;margin-top:28px;max-height:300px;overflow:hidden}
 .hero-copy .btn{margin:6px 10px 6px 0}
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

SCENE_CSS = """
.scene-box{position:relative;width:100%;aspect-ratio:1074/620;overflow:visible}
.el{position:absolute;transform:translate3d(calc(var(--mx,0)*var(--dep)*-26px),calc(var(--my,0)*var(--dep)*-18px + var(--sy,0)*var(--dep)*-40px),0);transition:transform .7s cubic-bezier(.2,.7,.2,1);outline:none;cursor:pointer}
.el-in{animation:rise 1s cubic-bezier(.2,.7,.2,1) var(--d) both}
.el-idle{animation:bob calc(5s + var(--dep)*1.6s) ease-in-out infinite alternate;transition:transform .5s ease,filter .5s ease}
.el svg{display:block;width:100%;height:auto;overflow:visible}
.el:hover .el-idle,.el:focus-visible .el-idle{transform:scale(1.08) rotate(-2deg);filter:drop-shadow(0 16px 22px rgba(0,0,0,.28))}
.el:focus-visible{outline:2px dashed var(--acc);outline-offset:6px}
.el.play .el-idle{animation:pulse .9s ease-out}
.el .tag{position:absolute;left:50%;bottom:-6px;transform:translate(-50%,100%) translateY(4px);white-space:nowrap;font-size:12px;letter-spacing:.06em;background:var(--acc);color:var(--accTxt);padding:6px 12px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .3s,transform .3s;font-family:Arial,sans-serif}
.el:hover .tag,.el:focus-visible .tag,.el.play .tag{opacity:1;transform:translate(-50%,100%)}
.el[data-name="disco"]:hover .el-idle{animation-play-state:paused}
@keyframes rise{from{opacity:0;transform:translateY(60px) rotate(-6deg) scale(.92)}to{opacity:1;transform:none}}
@keyframes bob{from{transform:translateY(-6px)}to{transform:translateY(6px)}}
@keyframes pulse{0%{transform:scale(1)}30%{transform:scale(1.12) rotate(-3deg)}60%{transform:scale(.98) rotate(2deg)}100%{transform:scale(1)}}
@keyframes spin{to{transform:rotate(360deg)}}
.logo-card.disc:hover .el-idle,.logo-card.disc:hover svg{animation:spin 6s linear infinite}
.disc svg{transition:transform .6s ease}
.hero-scene{box-shadow:none!important;background:none!important;animation:none!important;overflow:visible!important}
.scene-hint{font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.7;margin-top:10px;font-family:Arial,sans-serif}
@media (prefers-reduced-motion:reduce){.el-in,.el-idle,.el.play .el-idle{animation:none!important}.el{transition:none}}
@media (hover:none){.el .tag{display:none}}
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
.team{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:28px;align-items:stretch}
.team figure{position:relative;z-index:2;margin:0;background:var(--bg);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;transition:transform .35s ease,box-shadow .35s ease}
.team figure:hover{transform:translateY(-6px);box-shadow:0 22px 40px -26px rgba(0,0,0,.45)}
.team img{width:100%;height:340px;object-fit:cover;object-position:center top;transition:transform 1s ease}
.team figure:hover img{transform:scale(1.04)}
.team figcaption{padding:14px 16px 18px;display:flex;flex-direction:column;gap:2px;flex:1}
.team figcaption b{font-family:Georgia,serif;font-weight:400;font-size:20px}
.team figcaption span{font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.92}
@media (max-width:820px){.portrait{grid-template-columns:1fr}}
"""

SCRIPT = """<script>document.documentElement.classList.add('js');
(function(){
 const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
 document.querySelectorAll('.scene-box').forEach(sc=>{
   sc.addEventListener('pointermove',e=>{ if(reduce) return; const r=sc.getBoundingClientRect();
     const mx=((e.clientX-r.left)/r.width)-.5, my=((e.clientY-r.top)/r.height)-.5;
     sc.style.setProperty('--mx',mx.toFixed(3)); sc.style.setProperty('--my',my.toFixed(3)); });
   sc.addEventListener('pointerleave',()=>{ sc.style.setProperty('--mx',0); sc.style.setProperty('--my',0); });
   sc.querySelectorAll('.el').forEach(el=>{
     const go=()=>{ el.classList.remove('play'); void el.offsetWidth; el.classList.add('play');
       const t=document.getElementById('quienes'); if(t && el.dataset.name!=='disco') t.scrollIntoView({behavior:reduce?'auto':'smooth'}); };
     el.addEventListener('click',go);
     el.addEventListener('keydown',e=>{ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); go(); } });
   });
 });
 let ticking=false;
 window.addEventListener('scroll',()=>{ if(ticking||reduce) return; ticking=true;
   requestAnimationFrame(()=>{ const y=Math.min(1,window.scrollY/900);
     document.querySelectorAll('.scene-box').forEach(sc=>sc.style.setProperty('--sy',y.toFixed(3)));
     ticking=false; }); },{passive:true});
})();
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv,.ticket,.logo-card,.prog-link,.ed-card,.ed-row,.box,.ed-stats>div,.bp-sin,.bp-art,.team figure,.tline>a,h2,.kicker').forEach(el=>io.observe(el));</script>"""

THEMES = {
 "encuentro": dict(bg="#FAF8F2", ink="#262B80", acc="#353B94", accTxt="#FAF8F2", nav="#262B80", navtxt="#FAF8F2", card="#FFFFFF", line="#D9DBEA"),
 # Sunset Set: turquesa profundo y verde-agua de Letra CH (sampleado del logotipo)
 "sunset": dict(bg="#0A5A52", ink="#F4F1E4", acc="#2FD3B5", accTxt="#0A5A52", nav="#07443E", navtxt="#F4F1E4", card="#0E6A60", line="#1A7F73"),
 # Viernes · Sebastián Domínguez Quartet: índigo + rosa (línea a color del kit)
 "viernes": dict(bg="#2A143F", ink="#F3E8FB", acc="#E6CCFA", accTxt="#2A143F", nav="#1B0C2A", navtxt="#F3E8FB", card="#3B1F58", line="#5C3D7E"),
 # Música Viva: turquesa profundo + durazno (paleta del kit)
 "musica": dict(bg="#0E2F36", ink="#F4F0E6", acc="#F6A56A", accTxt="#0E2F36", nav="#0A2228", navtxt="#F4F0E6", card="#163E47", line="#24535D"),
 # Master Class: papel crema + ciruela y rosa (paleta del kit)
 "producciones": dict(bg="#0F0E0C", ink="#F3ECDF", acc="#F2A93B", accTxt="#0F0E0C", nav="#0F0E0C", navtxt="#F3ECDF", card="#1A1814", line="rgba(243,236,223,.14)"),
 "estudio": dict(bg="#F6EEDF", ink="#2B1E16", acc="#C96A2B", accTxt="#FFF8EE", nav="#F6EEDF", navtxt="#2B1E16", card="#FFF9F0", line="rgba(43,30,22,.16)"),
 "master": dict(bg="#F4EDE0", ink="#3A2A4A", acc="#9C4A66", accTxt="#FFFFFF", nav="#3A2A4A", navtxt="#F4EDE0", card="#FFFFFF", line="#DCCFD6"),
}

MOTION_CSS = """
.js .ticket,.js .logo-card,.js .prog-link,.js .ed-card,.js .ed-row,.js .box,.js .ed-stats>div,.js .bp-sin,.js .bp-art,.js .team figure,.js .tline>a{opacity:0;transform:translateY(18px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.js .ticket.in,.js .logo-card.in,.js .prog-link.in,.js .ed-card.in,.js .ed-row.in,.js .box.in,.js .ed-stats>div.in,.js .bp-sin.in,.js .bp-art.in,.js .team figure.in,.js .tline>a.in{opacity:1;transform:none}
.js .tickets>.ticket:nth-child(2),.js .logos>.logo-card:nth-child(2),.js .ed-trio>.ed-card:nth-child(2),.js .ed-stats>div:nth-child(2){transition-delay:.1s}
.js .tickets>.ticket:nth-child(3),.js .logos>.logo-card:nth-child(3),.js .ed-trio>.ed-card:nth-child(3),.js .ed-stats>div:nth-child(3){transition-delay:.2s}
.js .tickets>.ticket:nth-child(4),.js .logos>.logo-card:nth-child(4),.js .ed-stats>div:nth-child(4){transition-delay:.3s}
.js .logos>.logo-card:nth-child(n+5){transition-delay:.12s}
@keyframes rzRise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes rzFade{from{opacity:0}to{opacity:1}}
.js .hero h1,.js .bp h1,.js .ed-hero h1{animation:rzRise 1s cubic-bezier(.2,.7,.2,1) both}
.js .kicker,.js .bp-eyebrow{animation:rzFade .9s ease .05s both}
.js .hero .hero-copy>p:not(.kicker),.js .bp-desc{animation:rzRise 1s cubic-bezier(.2,.7,.2,1) .15s both}
.js .prog-link:hover .prog-go,.js .logo-card:hover .lg img{transform:translateY(-2px)}
.js .logo-card .lg img{transition:transform .5s ease}
.js .logo-card:hover .lg img{transform:scale(1.04)}
.btn:hover{transform:translateY(-2px);box-shadow:0 14px 26px -16px rgba(0,0,0,.5)}
.btn:active{transform:translateY(0)}
.js .team figure img{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.js h2{opacity:0;transform:translateY(16px);letter-spacing:.03em;transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1),letter-spacing 1.4s cubic-bezier(.2,.7,.2,1)}
.js h2.in{opacity:1;transform:none;letter-spacing:normal}
h2{position:relative}
h2::after{content:"";display:block;width:0;height:2px;margin-top:14px;background:var(--acc);border-radius:2px;transition:width 1.1s cubic-bezier(.2,.7,.2,1) .35s}
h2.in::after{width:56px}
.js .kicker{position:relative;display:inline-block}
.js .kicker::before{content:"";display:inline-block;vertical-align:middle;width:0;height:1px;margin-right:0;background:var(--acc);transition:width .8s cubic-bezier(.2,.7,.2,1) .1s}
.js .kicker.in::before{width:28px;margin-right:10px}
.js .hero h1,.js .bp h1,.js .ed-hero h1{animation:rzTitle 1.4s cubic-bezier(.2,.7,.2,1) both}
@keyframes rzTitle{0%{opacity:0;transform:translateY(22px);letter-spacing:.06em;filter:blur(6px)}60%{filter:blur(0)}100%{opacity:1;transform:none;letter-spacing:normal;filter:none}}
.js .team figure:hover img{transform:scale(1.04)}
.js .ticket figure img,.js .ticket .qr img{transition:transform .5s ease}
.js .ticket:hover .qr img{transform:scale(1.03)}
"""

MOBILE_CSS = """
@media (max-width:760px){
 .lang-sw{display:inline-flex;margin:0 0 0 auto}
 .lang-sw a{font-size:15px;padding:7px 14px;opacity:1;font-weight:700}
 body{font-size:21px;line-height:1.6}
 p,li{font-size:21px;line-height:1.6}
 .kicker{font-size:14px;letter-spacing:.14em}
 h2{font-size:clamp(30px,8vw,38px)!important;line-height:1.15}
 .btn{font-size:20px;padding:16px 24px}
 .bio,.team figcaption span{font-size:20px!important;line-height:1.55;opacity:1}
 .team figcaption b{font-size:20px}
 .ticket figcaption b{font-size:20px}
 .ticket figcaption span{font-size:20px!important;line-height:1.5}
 .ticket figcaption span[style]{font-size:20px!important;opacity:1!important}
 .tline div{font-size:21px}
 .tline b{font-size:24px}
 .prog-go{font-size:15px}
 .logo-card p{font-size:16px;line-height:1.45}
 .box p,.meta{font-size:20px}
 .ed-card p,.ed-row p{font-size:21px}
 .ed-row h3,.ed-card h3{font-size:24px}
 .bp .bp-desc{font-size:20px!important;line-height:1.6}
 .bp .bp-row span,.bp .bp-field,.bp legend,.bp-help,.bp-hint{font-size:20px!important}
 .bp .bp-price strong{font-size:44px}
 .bp input,.bp textarea{font-size:18px}
 .bp-foot{font-size:16px}
 .prog-art{display:none}
}
"""

FLY_CSS = """
.fly{position:relative;width:100%;max-width:560px;aspect-ratio:4/5;margin-left:auto;isolation:isolate}
.fly .art{position:absolute;inset:0;z-index:0}
.fly .art svg{width:100%;height:100%;display:block}
.fly .ph{position:absolute;z-index:2;object-fit:cover;box-shadow:0 30px 60px -22px rgba(0,0,0,.65)}
.fly .badge{position:absolute;z-index:4;width:112px;height:112px;border-radius:50%;display:grid;place-items:center;text-align:center;font-weight:700;letter-spacing:.14em;line-height:1.05;background:var(--acc);color:var(--accTxt);font-size:13px;box-shadow:0 14px 30px -10px rgba(0,0,0,.5)}
.fly .badge b{display:block;font-size:44px;letter-spacing:0;line-height:1}
.fly-sun .sun{position:absolute;z-index:1;left:12%;top:8%;width:66%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 50% 38%,#FFE7A6 0,#F6B267 55%,#E9785A 100%);box-shadow:0 0 90px 12px rgba(243,198,119,.28)}
.fly-sun .ph{left:14%;top:6%;width:62%;height:90%;border-radius:4px}
.fly-sun .badge{right:4%;top:4%}
.fly-noche{background:radial-gradient(ellipse at 50% 30%,#4A2A7A 0,rgba(42,23,71,0) 65%)}
.fly-noche .ph{left:8%;top:6%;width:84%;height:auto;aspect-ratio:860/600;border-radius:6px}
.fly-noche .art{top:auto;left:auto;right:-3%;bottom:-2%;width:62%;height:auto;aspect-ratio:1}
.fly-noche .badge{left:4%;top:4%}
.lg-light{background:#FFF3E0;border-radius:14px;padding:18px 24px;margin:0 auto;max-width:360px}
.lg-light img{max-height:120px;width:auto;margin:0 auto}
.fly-logo{position:absolute;z-index:3;left:4%;bottom:4%;width:30%;height:auto;max-height:24%;object-fit:contain}
.fly-sebas{max-width:520px;aspect-ratio:3/4;overflow:hidden}
.site-back.fly-sebas{max-width:none;position:fixed;margin:0}
.fly-sun-back{top:56px;height:calc(100vh - 56px);aspect-ratio:auto;width:min(62vw,980px);right:0}
.fly-sun-back{background:none}
.fly-sun-back .ly{height:auto}
.fly-sun-back .ly-02,.fly-sun-back .ly-03,.fly-sun-back .ly-04{animation:sebglow 7s ease-in-out infinite alternate}
.fly-sun-back .ly-05,.fly-sun-back .ly-06,.fly-sun-back .ly-07{animation:sebflot 10s ease-in-out infinite alternate}
.fly-sun-back .ly-03{animation-duration:14s}
.fly-sebas .ly{position:absolute;display:block;pointer-events:none}
.fly-sebas .ly-03,.fly-sebas .ly-04,.fly-sebas .ly-05,.fly-sebas .ly-06,.fly-sebas .ly-07,.fly-sebas .ly-08{animation:sebflot 9s ease-in-out infinite alternate}
.fly-sebas .ly-04{animation-duration:11s}.fly-sebas .ly-05{animation-duration:13s}.fly-sebas .ly-06{animation-duration:15s}
.fly-sebas .ly-02{animation:sebglow 6s ease-in-out infinite alternate}
.fly-sebas .ly-12{animation:sebrise 1.4s cubic-bezier(.2,.7,.2,1) both}
.fly-sebas .seal{position:absolute;z-index:4;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:50%;color:#F0D4FF;font-family:Poppins,Arial,sans-serif;font-weight:700;letter-spacing:.14em;text-align:center;line-height:1.05;font-size:clamp(9px,1.4vw,13px)}
.fly-sebas .seal b{font-size:clamp(26px,4.2vw,40px);letter-spacing:0;line-height:1}
.fly-sebas .fly-logo{left:auto;right:4%;bottom:3%;width:28%}
@keyframes sebflot{from{transform:translateY(-6px)}to{transform:translateY(6px)}}
@keyframes sebglow{from{opacity:.75}to{opacity:1}}
@keyframes sebrise{from{transform:translateY(28px);opacity:0}to{transform:none;opacity:1}}
@media (prefers-reduced-motion:reduce){.fly-sebas .ly{animation:none!important}}
.fly-sun .refl{position:absolute;z-index:1;left:8%;right:8%;bottom:6%;height:30%;background:repeating-linear-gradient(0deg,rgba(243,198,119,.55) 0 3px,transparent 3px 14px);-webkit-mask:linear-gradient(transparent,#000);mask:linear-gradient(transparent,#000)}
@media (max-width:820px){.fly{max-width:100%}}
"""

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
<defs><linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E8A7B"/><stop offset=".6" stop-color="#0A5A52"/><stop offset="1" stop-color="#07443E"/></linearGradient>
<linearGradient id="gsun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FEBD8"/><stop offset="1" stop-color="#1FB8A0"/></linearGradient></defs>
<rect width="300" height="400" fill="url(#gs)"/>
<circle cx="150" cy="190" r="86" fill="url(#gsun)" class="drift"/>
<g fill="#0A5A52">{''.join(f'<rect x="60" y="{y}" width="180" height="{h}"/>' for y,h in [(196,4),(212,3),(226,3),(238,2)])}</g>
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
<text x="150" y="366" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="10" letter-spacing="3" fill="#F1E9F8">CUARTETO EN VIVO · 22 ENE</text></svg>"""

def art_master(t):
    return f"""<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<rect width="300" height="400" fill="#F4EEE2"/>
<g stroke="#0E7C7B" stroke-width="1.5" fill="none">{''.join(f'<path d="M30 {y} Q75 {y-14} 150 {y} T270 {y}"/>' for y in range(120,300,20))}</g>
<circle cx="150" cy="150" r="46" fill="#0E7C7B" class="drift"/>
<text x="150" y="330" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="30" fill="#14262A">Armonía Modal</text>
<text x="150" y="354" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="10" letter-spacing="3" fill="#0E7C7B">MASTER CLASS · ENTRADA LIBRE</text></svg>"""

ART = {"musica": art_musica, "sunset": art_sunset, "sebas": art_sebas, "master": art_master}

# Cada elemento del kit es un SVG independiente, con su propia animación e interacción.
# l,t,w: posición y ancho en % de la escena; d: profundidad de parallax; e: retraso de entrada (s)
SCENE_SPEC = {
 "encuentro": [
   ("disco", "azul_disco_tarde", 25, 14, 52, .25, 0.0, "Encuentro 2027 · el lago al atardecer"),
   ("contrabajo", "azul_contrabajo", 4, 0, 27, .9, .15, "Gilberto Ríos · contrabajo"),
   ("guitarra", "azul_guitarra", 74, 10, 22, .8, .30, "Sebastián Domínguez · guitarra"),
   ("saxofon", "azul_saxofon", 36, 4, 30, 1.2, .10, "Eleazar Soto · saxofón"),
   ("bateria", "azul_bateria", 44, 72, 26, .6, .40, "Pablo Loaiza · batería"),
   ("partitura_A7", "azul_partitura_A7", 0, 80, 16, 1.4, .55, "Acorde A7(♭13)"),
   ("partitura_Db7_Fm11", "azul_partitura_Db7_Fm11", 70, 0, 28, 1.3, .60, "Acordes Db7(♯9 ♭13) · F♯m11(♭5)"),
 ],
 "musica": [
   ("disco", "color_disco_tarde", 25, 14, 52, .25, 0.0, "Música Viva · atardecer"),
   ("contrabajo", "color_contrabajo", 4, 0, 27, .9, .15, "Gilberto Ríos · contrabajo"),
   ("guitarra", "color_guitarra", 74, 10, 22, .8, .30, "Sebastián Domínguez · guitarra"),
   ("saxofon", "color_saxofon", 36, 4, 30, 1.2, .10, "Eleazar Soto · saxofón"),
   ("bateria", "color_bateria", 44, 72, 26, .6, .40, "Pablo Loaiza · batería"),
 ],
 "sunset": [
   ("disco", "color_disco_tarde", 25, 14, 52, .25, 0.0, "The Sunset Set · atardecer"),
   ("contrabajo", "color_contrabajo", 4, 0, 27, .9, .15, "Gilberto Ríos · contrabajo"),
   ("guitarra", "color_guitarra", 74, 10, 22, .8, .30, "Sebastián Domínguez · guitarra"),
   ("saxofon", "color_saxofon", 36, 4, 30, 1.2, .10, "Eleazar Soto · saxofón"),
   ("bateria", "color_bateria", 44, 72, 26, .6, .40, "Pablo Loaiza · batería"),
 ],
 "noche": [
   ("disco", "color_disco_noche", 25, 14, 52, .25, 0.0, "Sebastián Domínguez Quartet · noche"),
   ("guitarra", "color_guitarra", 60, 8, 32, 1.0, .10, "Sebastián Domínguez · guitarra"),
   ("contrabajo", "color_contrabajo", 6, 4, 24, .8, .25, "Gilberto Ríos · contrabajo"),
   ("bateria", "color_bateria", 40, 74, 30, .6, .40, "Pablo Loaiza · batería"),
   ("partitura_Db7_Fm11", "color_partitura_Db7_Fm11", 0, 0, 26, 1.3, .55, "Acordes Db7(♯9 ♭13) · F♯m11(♭5)"),
 ],
 "master": [
   ("saxofon", "color_saxofon", 30, 4, 40, 1.1, .05, "Eleazar Soto · saxofón"),
   ("partitura_acorde", "color_partitura_acorde", 0, 66, 34, 1.3, .35, "Acorde de la Master Class"),
   ("disco", "color_disco_dia", 66, 10, 34, .3, .20, "Master Class · día"),
 ],
}

_el_n = [0]
def scene(key, cls="scene"):
    """Escena con cada instrumento como elemento individual: animación de entrada, flotación, parallax, hover y clic."""
    rows = []
    for name, file, l, t, w, depth, delay, label in SCENE_SPEC[key]:
        _el_n[0] += 1
        svg = kit(f"parts/{file}.svg", label)
        rows.append(f'<div class="el" data-name="{name}" style="left:{l}%;top:{t}%;width:{w}%;--dep:{depth};--d:{delay}s;z-index:{int(depth*4)+1}{";pointer-events:none" if name=="disco" else ""}" tabindex="0" role="button" aria-label="{html.escape(label)}">'
                    f'<div class="el-in"><div class="el-idle">{svg}</div></div><span class="tag">{html.escape(label)}</span></div>')
    return f'<div class="{cls} scene-box" data-scene="{key}">' + "".join(rows) + '</div>'

def vars_(t):
    return ":root{" + ";".join(f"--{k}:{v}" for k, v in t.items()) + "}"

def _lang_switch_href(lang, path):
    # path: ruta en español, p.ej. "/producciones/" -> equivalente en inglés "/en/producciones/"
    if lang == "en":
        return path.replace("/en/", "/", 1) if path.startswith("/en/") else path
    return "/en" + path if path.startswith("/") else path

ACT_MENU_ES = ('<a href="/master-class-2027/">Master Class</a>'
    '<a href="/musica-viva-2027/">Música Viva</a>'
    '<a href="/sunset-set-2027/">The Sunset Set</a>'
    '<a href="/sebastian-dominguez-2027/">Sebastián Domínguez</a>')
ACT_MENU_EN = ('<a href="/en/master-class-2027/">Master Class</a>'
    '<a href="/en/musica-viva-2027/">Música Viva</a>'
    '<a href="/en/sunset-set-2027/">The Sunset Set</a>'
    '<a href="/en/sebastian-dominguez-2027/">Sebastián Domínguez</a>')

def _lang_links(cur):
    # Ruta sin prefijo de idioma, luego se arman ES y EN sin duplicar /en/
    p = cur or "/"
    if p == "/en" or p == "/en/": p = "/"
    elif p.startswith("/en/"): p = p[3:]
    es = p
    en = "/en" + (p if p.startswith("/") else "/" + p)
    return es, en

def nav(lang="es", cur=""):
    if lang == "en":
        links = ('<a href="/en/#programa">Program</a>' + ACT_MENU_EN + '<a href="/en/producciones/">Productions</a>'
                 '<a href="/en/estudio/">Studio</a><a href="/en/#contacto">Contact</a>')
        brand = "4th Encounter · Ajijic 2027"; ahref = "/en/"
        es_link, en_link = _lang_links(cur)
    else:
        links = ('<a href="/#programa">Programa</a>' + ACT_MENU_ES + '<a href="/producciones/">Producciones</a>'
                 '<a href="/estudio/">Estudio</a><a href="/#contacto">Contacto</a>')
        brand = "4º Encuentro · Ajijic 2027"; ahref = "/"
        es_link, en_link = _lang_links(cur)
    sw = (f'<div class="lang-sw" role="group" aria-label="Idioma / Language">'
          f'<a href="{es_link}" hreflang="es"{" class=on" if lang=="es" else ""}>ES</a>'
          f'<a href="{en_link}" hreflang="en"{" class=on" if lang=="en" else ""}>EN</a></div>')
    return f"""<header class="nav"><a class="brand" href="{ahref}">{brand}</a>
<nav>{links}</nav>{sw}</header>"""

def footer(lang="es"):
    if lang == "en":
        return f"""<footer id="contacto">4TH INTERNATIONAL JAZZ MUSICIANS MEETING · AJIJIC, JALISCO<br>
Organized by Rezzonante Producciones · <a href="{WA_STUDIO}">WhatsApp +52 33 5122 1400</a> · rezzonante@gmail.com · <a href="https://www.instagram.com/rezzonante">Instagram</a> · <a href="https://www.facebook.com/rezzonantemusic">Facebook</a> · <a href="/en/aviso-de-privacidad/">Privacy notice</a></footer>"""
    return f"""<footer id="contacto">4º ENCUENTRO INTERNACIONAL DE MÚSICOS DE JAZZ · AJIJIC, JALISCO<br>
Organiza Rezzonante Producciones · <a href="{WA_STUDIO}">WhatsApp +52 33 5122 1400</a> · rezzonante@gmail.com · <a href="https://www.instagram.com/rezzonante">Instagram</a> · <a href="https://www.facebook.com/rezzonantemusic">Facebook</a> · <a href="/aviso-de-privacidad/">Aviso de privacidad</a></footer>"""

LANG_JS = r"""<script>(function(){try{
 var p=location.pathname,isEn=/^\/en(\/|$)/.test(p);
 var es=isEn?(p.replace(/^\/en/,'')||'/'):p;
 var en=isEn?p:(p==='/'?'/en/':'/en'+p);
 var saved=localStorage.getItem('rz-lang');
 var want=saved||((navigator.language||'es').toLowerCase().indexOf('en')===0?'en':'es');
 if(want==='en'&&!isEn)location.replace(en);
 else if(want==='es'&&isEn)location.replace(es);
 document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.lang-sw a');if(a){try{localStorage.setItem('rz-lang',a.getAttribute('hreflang'))}catch(x){}}});
}catch(e){}})();</script>"""

READ_CSS = """
/* ===== Lectura cómoda en todos los dispositivos (público mayor) ===== */
body{line-height:1.6}
p{font-size:clamp(18px,1.6vw,19px)}
.kicker{font-size:14px;letter-spacing:.14em}
.js .kicker.in::before{width:22px}
.nav .brand{font-size:21px}
.nav nav{font-size:16px}
.lang-sw a{font-size:15px;padding:8px 14px;opacity:1}
.btn{font-size:17px;padding:17px 28px;min-height:54px}
.buybar .btn{font-size:17px;padding:13px 22px;min-height:48px}
.buybar label{font-size:16px!important}
select.qty{font-size:18px!important;min-height:44px;padding:6px 10px!important;border-radius:6px}
footer{font-size:16px;line-height:1.9}
.prog-go{font-size:15px}
.tag,span.tag{font-size:14px!important}
.chip{font-size:16px}
.meta{font-size:17px;opacity:1}
.stats span{font-size:16px;opacity:1}
.faq details p{font-size:18px}
.bio{font-size:17px!important;line-height:1.6}
.team figcaption span{font-size:16px}
.ticket figcaption span{font-size:17px!important;line-height:1.5}
.logo-card p{font-size:16px}
/* Producciones y Estudio */
.pz figcaption,.pz .tag,.es .tag,.es figcaption{font-size:15px}
.pz figcaption b,.es figcaption b{font-size:13px!important}
.pz .more,.es .more{font-size:17px!important}
.pz-stats span{font-size:14px!important}
.pz .yrs{font-size:15px}
.pz li,.es li{font-size:17px;line-height:1.55}
.pz-card p,.es-card p,.es-steps p,.es .item p,.pz-build p{font-size:18px!important;line-height:1.6}
.es-inst span{font-size:15px}
.es-faq summary{font-size:20px}
.es-faq p{font-size:18px}
.pz-ed li a,.pz-ed li{font-size:17px}
.pz-ed li b{font-size:15px!important}
.pz-quote p{font-size:15px}
.pz .pz-allies span{font-size:16px}
.rz-snd{min-width:44px;min-height:44px}
/* Páginas de compra: letra grande, controles grandes, alto contraste */
.bp{font-size:19px}
.bp .bp-eyebrow{font-size:15px}
.bp h1{line-height:1.08}
.bp .bp-desc{font-size:21px;line-height:1.55}
.bp .bp-meta{margin-top:20px}
.bp .bp-row{font-size:19px;padding:14px 0}
.bp .bp-row span:first-child{font-weight:700}
.bp .bp-row span:last-child{font-size:19px;opacity:1;text-align:left}
.bp .bp-prices{margin:26px 0 8px}
.bp .bp-price{padding:20px 22px}
.bp .bp-price small{font-size:16px;opacity:1;font-weight:700;text-transform:uppercase;letter-spacing:.08em}
.bp .bp-price strong{font-size:48px}
.bp .bp-price em{font-size:17px}
.bp h2{font-size:clamp(28px,3.4vw,36px)!important;margin:34px 0 14px}
.bp .bp-how{margin:0;padding:0;list-style:none;counter-reset:paso}
.bp .bp-how li{counter-increment:paso;position:relative;padding:4px 0 14px 52px;font-size:19px;line-height:1.5;max-width:none}
.bp .bp-how li::before{content:counter(paso);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--acc);color:var(--accTxt,var(--bg));font-weight:700;font-size:19px}
.bp .bp-policy{font-size:18px;opacity:1;margin:10px 0 0;line-height:1.5}
.bp .bp-field{font-size:19px;font-weight:700;margin:22px 0 0}
.bp-field input{font-size:20px!important;padding:14px 16px;min-height:58px;border-width:2px;margin-top:8px}
.bp-field input::placeholder{color:var(--ink);opacity:.6}
.js .bp h2,.js .bp .bp-sin,.js .bp .bp-art,.js .bp .kicker{opacity:1!important;transform:none!important;letter-spacing:normal}
.bp-consent{display:flex;gap:14px;align-items:flex-start;font-size:17px;line-height:1.5;margin:22px 0 4px;cursor:pointer}
.bp-consent input{width:26px;height:26px;flex:none;margin-top:2px;accent-color:var(--acc)}
.bp .bp-btn,.bp-menu button.bp-btn{font-size:21px!important;min-height:62px;padding:18px;border-radius:8px}
.bp .bp-help,.bp .bp-hint{font-size:18px!important;opacity:1;line-height:1.55}
.bp .bp-notice{font-weight:600}
.bp .bp-err{font-size:19px}
.bp legend,.bp-menu legend{font-size:19px!important;opacity:1;font-weight:700}
.bp-dish{padding:16px;gap:14px}
.bp-dish input{width:24px;height:24px;margin-top:3px}
.bp-dish b{font-size:20px}
.bp-dish small{font-size:17px;opacity:1}
.bp-lang button{font-size:17px;padding:10px 20px;min-height:46px}
.bp .bp-foot{font-size:16px;opacity:1}
.bp .bp-back{font-size:17px}
.bp .bp-helpwa{margin:26px 0 0;font-size:19px}
.bp .bp-helpwa a{color:var(--acc);font-weight:700;text-underline-offset:4px}
.bp-conf-t{font-size:26px!important}
.bp-conf-code{font-size:38px!important}
.tb-sel{font-size:18px}
/* Encuentro: video horizontal a lo ancho, datos debajo */
.pz .pz-ed{grid-template-columns:1fr}
.pz .pz-ed .ed-img{aspect-ratio:16/9;min-height:0;height:auto}
.pz .pz-ed .ed-img video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pz .pz-ed .ed-txt{display:grid;grid-template-columns:1fr 1.15fr;column-gap:clamp(28px,5vw,64px);align-items:start}
.pz .pz-ed .ed-txt>*{grid-column:1}
.pz .pz-ed .ed-txt ul{grid-column:2;grid-row:1 / span 3;margin-top:6px}
.pz .pz-ed .ed-txt .btn{grid-column:2;grid-row:4;justify-self:start}
@media (max-width:760px){
 p,li{font-size:19px}
 .pz p:not(.kicker),.es p:not(.kicker){font-size:19px}
 .pz-stats span{font-size:14px!important;letter-spacing:.08em!important}
 .btn{font-size:19px;padding:16px 24px}
 .buybar{padding:12px 14px}
 .buybar .serif{font-size:18px}
 .buybar .btn{font-size:17px;padding:12px 18px}
 footer{font-size:16px}
 .bp .bp-desc{font-size:20px!important}
 .bp .bp-row span{font-size:19px!important}
 .bp .bp-field{font-size:19px!important}
 .bp .bp-help,.bp .bp-hint{font-size:18px!important}
 .bp .bp-price strong{font-size:48px}
 .bp .bp-row{flex-direction:column;gap:2px}
 .pz .pz-ed .ed-txt{display:block}
}
"""

OG_DIM = '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'

def page(title, theme, body, buybar="", desc="", image="/assets/rz-wordmark.png", jsonld=None, extra="", lang="es", cur="/"):
    T = THEMES[theme]
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Rezzonante</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)} · Rezzonante"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="https://rezzonante.com{image}">{OG_DIM if image.startswith("/assets/site/og-") else ""}<meta property="og:type" content="website">
<meta name="theme-color" content="{T['nav']}">
<link rel="preconnect" href="https://mpago.la">
{ld}
{LANG_JS}
<style>{vars_(T)}{BASE}{ART_CSS}{LOGO_CSS}{SCENE_CSS}{FLY_CSS}{MOTION_CSS}{MOBILE_CSS}{extra}{READ_CSS}</style></head><body>
<a class="skip" href="#contenido">{"Skip to content" if lang=="en" else "Saltar al contenido"}</a>
{nav(lang, cur)}
<main id="contenido">{body}</main>
{buybar}
{footer(lang)}
{SCRIPT}
</body></html>"""

EVENTS = [
 dict(slug="musica-viva-2027", theme="encuentro", start="2027-01-20T18:00-06:00", end="2027-01-20T21:00-06:00", venue="La Puerta Azul", street="Boulevard de Jin Xi 46", price_num=250, kicker="Miércoles 20 · Enero 2027", t="Música Viva",
      meta="6:00 pm · La Puerta Azul<br>Boulevard de Jin Xi 46, Ajijic", price="Entrada $250 MXN",
      lineup=["Sebastián Domínguez · guitarra","Pablo Loaiza · batería","Gilberto Ríos · contrabajo y bajo eléctrico","Eleazar Soto · saxofón"],
      tag="Música original, una sola noche, irrepetible.", mp=MP_MUSICA, flyer="flyer-musica-viva.jpg",
      cta="Comprar boletos", extra="Venta de boletos en Mia's Boutique y en línea · Informes · WhatsApp 33 51 22 14 00"),
 dict(slug="sunset-set-2027", theme="sunset", start="2027-01-21T18:00-06:00", end="2027-01-21T21:00-06:00", venue="Letra CH", street="Carr. Jocotepec-Chapala 645, Piedra Barrenada", price_num=700, kicker="Jueves 21 · Enero 2027", t="The Sunset Set",
      meta="Cena 5:00 pm · Concierto 6:00 pm<br>Letra CH · San Juan Cosalá", price="$700 MXN · incluye cena y concierto",
      lineup=["Eleazar Soto Quartet","Cena de gala","Concierto en vivo"],
      tag="One night, one sunset, never repeated. Aforo limitado.", mp=MP_SUNSET, flyer="flyer-sunset-set.jpg",
      cta="Comprar boletos", extra="Boletos en La Letra CH y en línea · Reserva tu mesa al 33 51 22 14 00 · Asientos limitados"),
 dict(slug="sebastian-dominguez-2027", theme="viernes", start="2027-01-22T16:30-06:00", end="2027-01-22T20:30-06:00", venue="4to Sentido Restaurant", street="Chulavista 89, San Antonio Tlayacapan", price_num=700, kicker="Viernes 22 · Enero 2027", t="Sebastián Domínguez Quartet",
      meta="Cena 4:30 pm · Concierto 5:30 pm<br>4to Sentido Restaurant · Chulavista 89, San Antonio Tlayacapan", price="$700 MXN · incluye entrada, plato fuerte y concierto · bebidas aparte",
      lineup=["Sebastián Domínguez · guitarra","Pablo Loaiza · batería","Gilberto Ríos · contrabajo y bajo eléctrico","Eleazar Soto · saxofón"],
      tag="Una sola noche, irrepetible.", mp=MP_SEBAS, flyer="flyer-sebastian.jpg",
      cta="Comprar boletos", extra="Reservaciones y boletos en 4to Sentido · 33 51 22 14 00"),
 dict(slug="master-class-2027", theme="encuentro", start="2027-01-19T16:00-06:00", end="2027-01-19T18:00-06:00", venue="La Puerta Azul", street="Boulevard de Jin Xi 46", price_num=0, kicker="Martes 19 · Enero 2027", t="Master Class · Armonía Modal",
      meta="4:00 pm – 6:00 pm · La Puerta Azul<br>Boulevard de Jin Xi 46, Ajijic", price="Entrada libre · confirma tu lugar",
      lineup=["Impartida por Sebastián Domínguez"],
      tag="Herramientas para la construcción de un pensamiento libre en la composición e interpretación.", mp=None, flyer=None,
      cta="Confirmar lugar por WhatsApp", extra=""),
]


# ---------- Páginas de evento tipo cartel (Sunset Set y Sebastián Domínguez) ----------
PZ_CSS = """
body>.pz-stage.pz-stage{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden;contain:paint}
.pz-stage .pz-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center}
.pz-stage::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--bg) 0%,color-mix(in srgb,var(--bg) 70%,transparent) 42%,transparent 72%)}
.pz-hero.plain{grid-template-columns:1fr;max-width:860px}
.pz-hero{position:relative;z-index:2;min-height:100vh;display:grid;grid-template-columns:1.1fr .9fr;align-items:center;gap:clamp(24px,4vw,64px);max-width:1280px;margin:0 auto;padding:clamp(110px,16vh,150px) clamp(20px,5vw,72px) clamp(60px,8vh,90px)}
.pz-kicker{font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:var(--acc);font-weight:700;margin:0}
.pz-h1{font-family:Georgia,"Times New Roman",serif;font-style:italic;font-weight:400;font-size:clamp(56px,9vw,132px);line-height:.92;margin:16px 0 6px;color:var(--ink);letter-spacing:-.01em}
.pz-sub{font-size:clamp(12px,1.5vw,17px);letter-spacing:.38em;text-transform:uppercase;font-weight:600;color:var(--ink);margin:0}
.pz-tag{margin:20px 0 0;font-size:clamp(12px,1.4vw,16px);color:var(--acc);letter-spacing:.2em;text-transform:uppercase;font-weight:700}
.pz-facts{margin:26px 0 0;display:grid;gap:8px;font-size:clamp(15px,1.4vw,18px);line-height:1.45}
.pz-facts b{color:var(--acc);font-weight:700}
.pz-price{display:flex;align-items:flex-end;gap:18px;margin-top:26px;flex-wrap:wrap}
.pz-price strong{font-family:Georgia,serif;font-weight:400;font-size:clamp(56px,7vw,96px);line-height:1;color:var(--acc)}
.pz-price span{font-size:14px;line-height:1.45;max-width:260px;opacity:.92}
.pz-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px;align-items:center}
.pz-cta .btn.ghost{margin-left:0}
.pz-note{font-size:14px;opacity:.85;margin-top:16px;line-height:1.5}
.pz-visual{position:relative;justify-self:center;width:min(100%,500px);aspect-ratio:3/4}
.pz-photo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2;-webkit-mask-image:radial-gradient(ellipse 50% 54% at 50% 42%,#000 58%,transparent 100%);mask-image:radial-gradient(ellipse 50% 54% at 50% 42%,#000 58%,transparent 100%)}
.pz-sun{position:absolute;left:12%;top:6%;width:76%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 50% 38%,#FFE7A6 0,#F6B267 55%,#E9785A 100%);box-shadow:0 0 110px 18px rgba(243,198,119,.30);z-index:1;animation:pzglow 7s ease-in-out infinite alternate}
.pz-scene{position:relative;width:100%;aspect-ratio:3/4;overflow:hidden;border-radius:999px 999px 16px 16px;border:1px solid var(--acc);background:linear-gradient(180deg,#14524A 0%,#0D3B33 62%,#082A25 100%);z-index:1}
.pz-scene .ly{display:block;pointer-events:none}
.pz-refl{position:absolute;left:24%;width:52%;top:57%;height:30%;z-index:1;background:repeating-linear-gradient(0deg,rgba(243,198,119,.6) 0 3px,transparent 3px 14px);-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 35%,#000 40%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 35%,#000 40%,transparent 100%)}
.pz-scene .ly-02{animation:sebglow 7s ease-in-out infinite alternate}
.pz-scene .ly-03{animation:sebglow 9s ease-in-out infinite alternate}
@keyframes sebglow{from{opacity:.85}to{opacity:1}}
.sun-vis .pz-logo{top:-2%;left:-2%;bottom:auto;width:min(34%,190px)}
.sun-vis .pz-photo-card{right:-4%;bottom:6%;width:40%}
.pz-photo-card{position:absolute;right:0;bottom:2%;width:44%;margin:0;z-index:3;border:1px solid var(--acc);background:var(--bg);box-shadow:0 26px 50px -22px rgba(0,0,0,.6)}
.pz-photo-card img{display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover}
.pz-photo-color img{aspect-ratio:600/1000;object-fit:contain;background:#0D3B33}
.pz-seal{position:absolute;right:0;top:2%;z-index:3;width:min(34%,168px);aspect-ratio:1;border-radius:50%;border:2px solid var(--acc);display:flex;flex-direction:column;align-items:center;justify-content:center;background:var(--nav);color:var(--ink);font-weight:700;letter-spacing:.18em;font-size:12px;line-height:1.15;text-align:center}
.pz-seal b{font-family:Georgia,serif;font-weight:400;font-size:clamp(40px,5vw,60px);letter-spacing:0;line-height:1;color:var(--acc)}
.pz-logo{position:absolute;left:-2%;bottom:-3%;z-index:3;width:min(44%,240px);background:#FFF3E0;border-radius:16px;padding:14px 18px;box-shadow:0 20px 40px -20px rgba(0,0,0,.5)}
.pz-logo img{width:100%;height:auto;display:block}
.pz-sec{position:relative;z-index:2;max-width:1100px;margin:0 auto;padding:clamp(44px,6vw,84px) clamp(20px,5vw,72px)}
.pz-panel{position:relative;z-index:2;background:var(--bg);border-top:1px solid var(--line);max-width:none;padding:0}
.pz-wrap{max-width:1100px;margin:0 auto;padding:clamp(44px,6vw,84px) clamp(20px,5vw,72px)}
.pz-sec h2{font-family:Georgia,serif;font-weight:400;font-size:clamp(30px,4vw,52px);margin:10px 0 0;color:var(--ink)}
.pz-program{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:28px}
.pz-card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px}
.pz-card b{display:block;font-family:Georgia,serif;font-weight:400;font-size:clamp(22px,2.4vw,30px);color:var(--ink)}
.pz-card span{display:block;margin-top:8px;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);font-weight:700}
.pz-card p{margin:10px 0 0;font-size:15px;line-height:1.5;opacity:.92}
.pz-org{display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin-top:26px}
.pz-org .lg-light{margin:0;max-width:280px}
.pz-org p{margin:0;font-size:15px;opacity:.9}
.pz-faq{margin-top:24px}
@keyframes pzglow{from{opacity:.82;transform:scale(1)}to{opacity:1;transform:scale(1.03)}}
@keyframes pzrise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
.pz-in{animation:pzrise 1.1s cubic-bezier(.2,.7,.2,1) both}
.pz-in.d2{animation-delay:.12s}.pz-in.d3{animation-delay:.24s}.pz-in.d4{animation-delay:.36s}
@media (max-width:820px){
 .pz-hero{grid-template-columns:1fr;min-height:auto;padding-top:110px}
 .pz-visual{width:min(78%,360px)}
 body>.pz-stage.pz-stage{opacity:.28}
}
@media (prefers-reduced-motion:reduce){.pz-in,.pz-sun,.pz-stage .pz-bg{animation:none!important}}
"""

POSTER = {
  "sunset-set-2027": dict(
    stage="sunset", plain=True, kicker="Letra CH presenta · Música Viva 2027",
    h1="The Sunset Set", sub="Eleazar Soto Quartet",
    tag="One night · One sunset · Never repeated",
    facts=[("Jueves 21 de enero", "Cena 5:00 pm · Concierto 6:00 pm"), ("Letra CH · Carr. Jocotepec-Chapala 645, San Juan Cosalá", "Asientos limitados")],
    price="$700", price_note="MXN · incluye cena y concierto",
    buy_note="Boletos en La Letra CH y en línea · Asientos limitados",
    phone="33 51 22 14 00", phone_href="tel:+523351221400",
    photo="/assets/photos/eleazar-color.jpg", photo_alt="Eleazar Soto con saxofón",
    seal=None, sun=True, logo=("/assets/kit/letra_ch_claro.png", "Letra CH"),
    program=[("Cena de gala", "5:00 pm", "Cena incluida con tu boleto."), ("Concierto en vivo", "6:00 pm", "Eleazar Soto Quartet, en vivo, una sola noche.")],
    org_label="Sede: Letra CH", org_text="Letra CH · Carr. Jocotepec-Chapala 645, Piedra Barrenada, San Juan Cosalá 45820, Jalisco, México. Reserva tu mesa al 33 51 22 14 00.",
    faq_buy="Compra solo en rezzonante.com o boletos físicos en Letra CH, San Juan Cosalá.",
  ),
  "sebastian-dominguez-2027": dict(
    stage="sebas", plain=True, kicker="Música Viva · 4º Encuentro · Ajijic 2027",
    h1="Sebastián Domínguez", sub="Quartet", tag_wa="¡Bienvenido al Viernes 22 · Sebastián Domínguez Quartet!", tag_wa_en="Welcome to Friday 22 · Sebastián Domínguez Quartet!",
    tag="One night only · Never repeated",
    facts=[("Viernes 22 de enero", "Cena 4:30 pm · Concierto 5:30 pm"), ("4to Sentido Restaurant", "Chulavista 89, San Antonio Tlayacapan")],
    price="$700", price_note="MXN · incluye entrada, plato fuerte y concierto · bebidas aparte",
    buy_note="Reservaciones y boletos en 4to Sentido · 33 51 22 14 00",
    phone="33 51 22 14 00", phone_href="tel:+523351221400",
    photo="/assets/kit/sebastian/web/12_retrato_Sebastian_Dominguez.webp", photo_alt="Sebastián Domínguez con guitarra",
    seal=("VIERNES", "22", "ENERO"), sun=False, logo=("/assets/kit/sebastian/logo_4to_Sentido_lila.png", "4to Sentido Restaurant"),
    program=[("Cena", "4:30 pm", "Entrada y plato fuerte incluidos con tu boleto."), ("Concierto", "5:30 pm", "Sebastián Domínguez Quartet en vivo.")],
    org_label="Sede: 4to Sentido Restaurant", org_text="Chulavista 89, San Antonio Tlayacapan, Ajijic, Jalisco.",
    faq_buy="Compra solo en rezzonante.com o boletos físicos en 4to Sentido, Tlayacapan.",
  ),
}
POSTER["musica-viva-2027"] = dict(
    stage="none", plain=True, kicker="La Puerta Azul · 4º Encuentro · Ajijic 2027",
    h1="Música Viva", tag_wa="¡Bienvenido a Música Viva 2027!", tag_wa_en="Welcome to Música Viva 2027!", sub="Sebastián Domínguez · Pablo Loaiza · Gilberto Ríos · Eleazar Soto",
    tag="Música original · Una sola noche · Irrepetible",
    facts=[("Miércoles 20 de enero · 6:00 pm", "La Puerta Azul · Boulevard de Jin Xi 46, Ajijic")],
    price="$250", price_note="MXN · entrada",
    buy_note="Venta de boletos en Mia's Boutique y en línea",
    phone="33 51 22 14 00", phone_href="https://wa.me/523351221400",
    photo="", photo_alt="", seal=None, sun=False, logo=("/assets/kit/puerta_azul_azul_completo.png", "La Puerta Azul"),
    program=[], org_label="", org_text="", faq_buy="Compra solo en rezzonante.com o boletos físicos en Mía's Boutique.",
)
POSTER["master-class-2027"] = dict(
    stage="none", plain=True, free=True, kicker="La Puerta Azul · 4º Encuentro · Ajijic 2027",
    h1="Master Class", tag_wa="¡Bienvenido a la Master Class de Armonía Modal!", tag_wa_en="Welcome to the Armonía Modal Master Class!", sub="Armonía Modal · Sebastián Domínguez",
    tag="Herramientas para la construcción de un pensamiento libre en la composición e interpretación.",
    facts=[("Martes 19 de enero", "4:00 pm – 6:00 pm"), ("La Puerta Azul", "Boulevard de Jin Xi 46, Ajijic")],
    price="Gratis", price_note="entrada libre · cupo limitado",
    buy_note="Confirma tu lugar por WhatsApp",
    phone="33 51 22 14 00", phone_href="https://wa.me/523351221400",
    photo="", photo_alt="", seal=None, sun=False, logo=("/assets/kit/puerta_azul_azul_completo.png", "La Puerta Azul"),
    program=[], org_label="", org_text="", faq_buy="Confirma tu lugar escribiendo por WhatsApp al 33 51 22 14 00.",
)
POSTER_MEMBERS = {
  "sebastian-dominguez-2027": [("Sebastián Domínguez", "Guitarra"), ("Pablo Loaiza", "Batería"), ("Gilberto Ríos", "Contrabajo y bajo eléctrico"), ("Eleazar Soto", "Saxofón")],
  "sunset-set-2027": [("Eleazar Soto", "Saxofón · Quartet")],
  "musica-viva-2027": [("Sebastián Domínguez", "Guitarra · México"), ("Pablo Loaiza", "Batería · Costa Rica"), ("Gilberto Ríos", "Contrabajo y bajo eléctrico · México"), ("Eleazar Soto", "Saxofón · México")],
}

def poster_page(e):
    P = POSTER[e["slug"]]
    t = e["theme"]
    if P["stage"] == "sunset":
        stage = '<div class="pz-stage" aria-hidden="true" style="background:linear-gradient(180deg,#0D3B33 0%,#0A312A 70%,#082A25 100%)"></div>'
    else:
        stage = ('<div class="pz-stage" aria-hidden="true">'
                 '<img class="pz-bg" src="/assets/kit/sebastian/web/FONDO_completo_sin_retrato_1200x1600.webp" alt="">'
                 '</div>')
    sun = ""
    if P.get("plain"):
        stage = ""
    elif P["sun"]:
        _layers = [("02",173,-73,1014,907),("03",398,98,564,564),("04",319,19,722,722),("05",0,640,1200,72),("06",0,690,1200,52),("08",10,640,360,262),("09",15,780,287,183)]
        _lay = "".join(f'<img class="ly ly-{k}" src="/assets/kit/sunset/elements/{k}.webp" alt="" aria-hidden="true" loading="lazy" style="position:absolute;left:{x/12:.3f}%;top:{y/16:.3f}%;width:{w/12:.3f}%;height:{h/16:.3f}%">' for k,x,y,w,h in _layers)
        sun = ('<div class="pz-scene" aria-hidden="true"><div class="pz-refl" aria-hidden="true"></div>' + _lay + '</div>'
               '<figure class="pz-photo-card pz-photo-color"><img src="/assets/photos/eleazar-color.jpg" alt="Eleazar Soto con saxofón" loading="lazy"></figure>')
    seal = ""
    if P["seal"]:
        d, n, m = P["seal"]
        seal = f'<div class="pz-seal" aria-hidden="true">{d}<b>{n}</b>{m}</div>'
    lg_src, lg_alt = P["logo"]
    logo = f'<div class="pz-logo"><img src="{lg_src}" alt="{html.escape(lg_alt)}" loading="lazy"></div>'
    facts = "".join(f"<div><b>{html.escape(a)}</b><br>{html.escape(b)}</div>" for a, b in P["facts"])
    program = "".join(f'<div class="pz-card"><span>{html.escape(h)}</span><b>{html.escape(n)}</b><p>{html.escape(d)}</p></div>' for n, h, d in P["program"])
    members = "".join(f'<div class="pz-card"><b>{html.escape(n)}</b><span>{html.escape(r)}</span></div>' for n, r in POSTER_MEMBERS[e["slug"]])
    href = e["mp"] or WA_FLYER
    lineup_title = "Quiénes tocan" if e["slug"] == "sebastian-dominguez-2027" else "Programa de la noche"
    visual_html = "" if P.get("plain") else (
        '<div class="pz-visual pz-in d2' + (' sun-vis' if P['sun'] else '') + '" style="' + ('aspect-ratio:auto;width:min(100%,480px)' if P['sun'] else '') + '">'
        + (sun if P["sun"] else '<img class="pz-photo" src="' + P["photo"] + '" alt="' + html.escape(P["photo_alt"]) + '">')
        + seal + logo + '</div>')
    body = f"""
{stage}
<section class="pz-hero{' plain' if P.get('plain') else ''}">
 <div class="pz-copy">
  <p class="pz-kicker pz-in">{html.escape(P["kicker"])}</p>
  <h1 class="pz-h1 pz-in d2">{html.escape(P["h1"])}</h1>
  <p class="pz-sub pz-in d2">{html.escape(P["sub"])}</p>
  <p class="pz-tag pz-in d3">{html.escape(P["tag"])}</p>
  <div class="pz-facts pz-in d3">{facts}</div>
  <div class="pz-price pz-in d4"><strong>{P["price"]}</strong><span>{html.escape(P["price_note"])}</span></div>
  <div class="pz-cta pz-in d4">
    <a class="btn" href="{href}">{html.escape(e["cta"])} →</a>
    <a class="btn ghost" href="{P["phone_href"]}">{html.escape(P["phone"])}</a>
  </div>
  <p class="pz-note pz-in d4">{html.escape(P["buy_note"])}</p>
 </div>
 {visual_html}
</section>
<div class="marquee"><div>{" <span>✦</span> ".join(html.escape(x) for x in e["lineup"])} <span>✦</span> {html.escape(e["t"])}</div></div>
<section class="pz-panel rv"><div class="pz-wrap"><p class="kicker">Lineup</p><h2>{lineup_title}</h2><div class="pz-program">{members}</div></div></section>
<section class="pz-panel rv"><div class="pz-wrap"><p class="kicker">Programa</p><h2>Horarios</h2><div class="pz-program">{program}</div></div></section>
<section class="pz-panel rv"><div class="pz-wrap"><p class="kicker">Organiza</p><div class="pz-org"><div class="lg lg-light"><img src="{lg_src}" alt="{html.escape(lg_alt)}" loading="lazy"></div><p>{html.escape(P["org_label"])}<br>{html.escape(P["org_text"])}</p></div></div></section>
<section class="pz-panel rv"><div class="pz-wrap"><p class="kicker">Preguntas frecuentes</p><h2>Antes de llegar</h2>
<div class="faq pz-faq">
<details><summary>¿Cómo compro boletos?</summary><p>{html.escape(P["faq_buy"])}</p></details>
<details><summary>¿Dónde es el evento?</summary><p>{html.escape(e["venue"])}, {html.escape(e["street"])}, Ajijic, Jalisco.</p></details>
<details><summary>¿Hay estacionamiento o llegada en transporte?</summary><p>Consulta la dirección en el mapa de Google antes de salir; te recomendamos llegar 20 minutos antes del inicio.</p></details>
</div></div></section>
<section class="pz-panel rv"><div class="pz-wrap" style="padding-bottom:50px"><p class="kicker">Parte del Encuentro</p><h2>4º Encuentro Internacional de Músicos de Jazz</h2>
<p style="max-width:640px;line-height:1.6">Cuatro días de jazz en Ajijic, del 19 al 22 de enero de 2027. <a href="/">Ver el programa completo →</a></p></div></section>
"""
    # Landing de compra: sin horarios repetidos ni secciones del Encuentro; solo compra, datos y regreso al Encuentro
    import re as _re
    body = _re.sub(r'<section class="pz-panel rv"><div class="pz-wrap"[^>]*><p class="kicker">(Programa|Organiza|Parte del Encuentro)</p>.*?</div></section>\n', '', body, flags=_re.S)
    body += '<section class="pz-panel"><div class="pz-wrap" style="padding-top:36px;padding-bottom:36px"><a class="btn ghost" href="/">← Volver al Encuentro · 19–22 enero 2027</a></div></section>\n'
    ev = {"@context":"https://schema.org","@type":"MusicEvent","name": e["t"], "startDate": e["start"], "endDate": e["end"],
          "eventStatus":"https://schema.org/EventScheduled","eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
          "location":{"@type":"Place","name":e["venue"],"address":{"@type":"PostalAddress","streetAddress":e["street"],"addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"}},
          "performer":[{"@type":"Person","name":n.split(" · ")[0]} for n in e["lineup"]],
          "organizer":{"@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/"},
          "image":["https://rezzonante.com/assets/rz-wordmark.png"]}
    if e["mp"]:
        ev["offers"]={"@type":"Offer","url":e["mp"],"price":e["price_num"],"priceCurrency":"MXN","availability":"https://schema.org/InStock","validFrom":"2026-12-19"}
    buy = f'<div class="buybar"><span class="serif">{html.escape(e["t"])}</span><a class="btn" href="{href}">{html.escape(e["cta"])}</a></div>'
    return page(e["t"], t, body, buy, desc=e["tag"], image="/assets/site/og-encuentro-es.jpg", jsonld=ev, extra=PZ_CSS)


BUY_CSS = """
.bp .bp-policy{font-size:15px;line-height:1.5;margin:14px 0 0;max-width:60ch;opacity:.85}
.bp .bp-artist{margin:28px 0}.bp .bp-artist ul{padding-left:20px;line-height:1.6}
.bp .bp-sin{margin:24px 0}.bp .bp-sin p{font-size:18px;line-height:1.6;max-width:60ch}
.bio{font-size:15px;line-height:1.5;margin:8px 0 0;opacity:.9}
.bp .bp-desc{font-size:18px;line-height:1.6;margin:18px 0 6px;max-width:60ch}
.bp{background:var(--bg);color:var(--ink);min-height:100vh;padding:clamp(96px,12vh,120px) clamp(20px,5vw,40px) 72px}
.bp-in{max-width:590px;margin:0 auto}
.bp .bp-eyebrow{font-size:15px;color:var(--acc);margin:0}
.bp h1{font-family:Georgia,"Times New Roman",serif;font-weight:400;font-size:clamp(40px,6.4vw,58px);line-height:1.04;margin:14px 0 0;color:var(--ink)}
.bp .bp-meta{margin:22px 0 0;font-size:16px;line-height:1.7}
.bp .bp-meta b{font-weight:600}
.bp .bp-meta a{color:var(--acc)}
.bp .bp-meta .bp-doors{color:var(--ink);opacity:.78}
.bp hr{border:0;border-top:1px solid var(--line);margin:30px 0}
.bp h2{font-family:Georgia,serif;font-weight:400;font-size:26px;margin:0 0 14px;color:var(--ink)}
.bp .bp-row{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-top:1px solid var(--line);font-size:16px}
.bp .bp-row:last-child{border-bottom:1px solid var(--line)}
.bp .bp-row span:last-child{color:var(--ink);opacity:.78;font-size:15px;text-align:right}
.bp .bp-row{flex-wrap:wrap}
.bp .bp-prices{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.bp .bp-price{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:18px}
.bp .bp-price.on{border-color:var(--acc)}
.bp .bp-price small{display:block;font-size:13px;color:var(--ink);opacity:.78}
.bp .bp-price strong{display:block;font-family:Georgia,serif;font-weight:400;font-size:36px;margin:6px 0 4px}
.bp .bp-price em{display:block;font-style:normal;font-size:13px;color:var(--acc)}
.bp .bp-step{display:flex;gap:12px;align-items:center;margin:0 0 14px}
.bp .bp-num{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--acc);color:var(--bg);font-size:13px;font-weight:700;flex:none}
.bp .bp-step h2{margin:0}
.bp .bp-btn{min-height:44px;display:block;text-align:center;background:var(--acc);color:var(--bg);font-weight:700;padding:16px;border-radius:4px;text-decoration:none;font-size:16px}
.bp .bp-hint{text-align:center;color:var(--acc);font-size:13px;margin:10px 0 0}
.bp .bp-qr{margin:22px 0 0;text-align:center}
.bp .bp-qr img{width:180px;max-width:60%;height:auto;background:#fff;padding:12px;display:block;margin:0 auto}
.bp .bp-qr figcaption{margin-top:10px;font-size:14px;opacity:.78}
.bp .bp-bank{margin:22px 0 0;border:1px solid var(--line);background:var(--card);border-radius:4px;padding:6px 16px}
.bp .bp-bank .bp-row{font-size:15px}
.bp .bp-bank-title{margin:18px 0 0;text-align:center;font-size:14px;opacity:.78}
.bp-lang{display:flex;gap:8px;margin:0 0 18px}.bp-lang button{border:1px solid var(--line);background:transparent;color:inherit;border-radius:999px;padding:8px 16px;font:inherit;font-size:14px;cursor:pointer}.bp-lang button.on{background:var(--acc);color:var(--accTxt);border-color:var(--acc)}.bp-menu[hidden]{display:none}
.bp-menu fieldset{border:0;padding:0;margin:0}
.bp-menu legend{font-size:15px;opacity:.85;margin:0 0 12px;padding:0}
.bp-dish{display:flex;gap:12px;align-items:flex-start;border:1px solid var(--line);background:var(--card);border-radius:4px;padding:14px;margin:0 0 10px;cursor:pointer}
.bp-dish input{margin-top:6px;accent-color:var(--acc);flex:none}
.bp-dish b{display:block;font-family:Georgia,serif;font-weight:400;font-size:18px}
.bp-dish small{display:block;font-size:14px;opacity:.78;margin-top:4px;line-height:1.45}
.bp-field{display:block;font-size:14px;margin:16px 0 0}
.bp-field input{display:block;width:100%;margin-top:6px;padding:12px;background:var(--card);border:1px solid var(--line);color:var(--ink);border-radius:4px;font:inherit}
.bp-menu button.bp-btn{width:100%;margin-top:18px;border:0;cursor:pointer;font:inherit;font-weight:700}
.bp .bp-help{margin:18px 0 0;font-size:15px;line-height:1.6;color:var(--ink);opacity:.78}
.bp .bp-help a{color:var(--acc)}
.bp .bp-foot{margin-top:48px;padding-top:22px;border-top:1px solid var(--line);font-size:14px;line-height:1.7;color:var(--ink);opacity:.78}
.bp .bp-foot a{color:var(--acc)}
.bp .bp-back{display:inline-block;margin-top:18px;color:var(--acc);font-size:15px}
.bp [hidden]{display:none!important}
.bp .bp-err{margin:12px 0 0;font-size:15px;color:var(--acc);font-weight:600}
.bp .bp-tipo{margin-top:18px}
@media (max-width:520px){.bp .bp-prices{grid-template-columns:1fr}}
"""

BUY_QR = {
  "musica-viva-2027": ("/assets/qr/qr-musica-viva.svg", "Música Viva"),
  "sunset-set-2027": ("/assets/qr/qr-sunset-set.svg", "The Sunset Set"),
  "sebastian-dominguez-2027": ("/assets/qr/qr-sebastian-dominguez.svg", "Sebastián Domínguez"),
  "master-class-2027": ("/assets/qr/qr-master-class.svg", "Master Class"),
}

SUNSET_MENU = [
  ("Salmón cítrico", "Fresco salmón marinado en salsa de limón y naranja."),
  ("Salmón parmesano & espinacas asadas", "Salmón servido sobre un espejo de salsa cremosa."),
  ("Camarones al limón", "Bañados en salsa cremosa de limón con alcaparras."),
  ("Camarones fritos al coco", "Empanizados con coco rayado y servidos con salsa especial."),
  ("Chuleta whiskey", "Flameada con whiskey y manzana asada."),
  ("Pollo pesto", "Pechuga al grill con nuestro pesto hecho en casa."),
]

# Endpoint de Google Apps Script (ver apps-script/Code.gs). Pegar aquí la URL
# de "Implementar > Aplicación web" cuando esté publicada. Mientras esté vacía,
# el formulario solo abre WhatsApp.
SUNSET_ENDPOINT = "https://rezzonante-registro.eleazarsoto-data.workers.dev/"

# 4to Sentido: entrada fija (sopa de champiñón) y un plato fuerte a elegir por persona
SEBAS_MENU = [
    ("Pollo relleno de espinaca y mozzarella", "Bañado en salsa de chipotle."),
    ("Filete de res con salsa de pimientas", ""),
    ("Medallón de atún en salsa cítrica", ""),
]

SUNSET_MENU_EN = {
  "Salmón cítrico": ("Citrus salmon", "Fresh salmon marinated in lemon and orange sauce."),
  "Salmón parmesano & espinacas asadas": ("Parmesan salmon & roasted spinach", "Salmon served over a creamy sauce base."),
  "Camarones al limón": ("Lemon shrimp", "Coated in creamy lemon sauce with capers."),
  "Camarones fritos al coco": ("Coconut fried shrimp", "Breaded in shredded coconut and served with our special sauce."),
  "Chuleta whiskey": ("Whiskey pork chop", "Flambéed with whiskey and baked apple."),
  "Pollo pesto": ("Pesto chicken", "Grilled chicken breast with our homemade pesto."),
}

SEBAS_MENU_EN = [
  ("Chicken stuffed with spinach and mozzarella", "Topped with chipotle sauce."),
  ("Beef fillet with peppercorn sauce", ""),
  ("Tuna medallion in citrus sauce", ""),
]

MENU_T = {
  "es": dict(dish_legend="1. Toca el platillo que quieres", sunset_legend="1. Toca el platillo que quieres",
             people_legend="2. ¿Cuántas personas son?", people_label="Número de personas",
             btn_sunset="2. Pedir mi platillo por WhatsApp", btn_sebas="3. Confirmar por WhatsApp",
             err_dish="Primero toca el platillo que quieres.", err_people="Escribe cuántas personas son.",
             help_sunset="Se abrirá WhatsApp con tu platillo ya escrito. Solo pulsa enviar. Te pediremos tu nombre y, si tienes boleto impreso, su folio.",
             help_sebas="Cada persona necesita su boleto pagado. Quien pague varios boletos puede elegir la mesa del grupo por WhatsApp."),
  "en": dict(dish_legend="1. Tap the dish you want", sunset_legend="1. Tap the dish you want",
             people_legend="2. How many people are coming?", people_label="Number of people",
             btn_sunset="2. Order my dish on WhatsApp", btn_sebas="3. Confirm on WhatsApp",
             err_dish="First, tap the dish you want.", err_people="Enter how many people are coming.",
             help_sunset="WhatsApp will open with your dish already written. Just press send. We will ask for your name and, if you have a printed ticket, its folio.",
             help_sebas="Each person needs their own paid ticket. Whoever pays for several tickets can choose the group's table on WhatsApp."),
}


EVENT_CODE = {"sunset-set-2027": "SUN", "sebastian-dominguez-2027": "SDQ", "musica-viva-2027": "MUS", "master-class-2027": "MCL"}
ORDER_TXT = {
 "sunset-set-2027": {
   "es": dict(head="¡Bienvenido a The Sunset Set! Hola, quiero mi boleto para The Sunset Set (jueves 21 de enero). ", tail=""),
   "en": dict(head="Welcome to The Sunset Set! Hi, I would like my ticket for The Sunset Set (Thursday, January 21). ", tail="")},
 "sebastian-dominguez-2027": {
   "es": dict(head="¡Bienvenido al Viernes 22 · Sebastián Domínguez Quartet! Hola, quiero confirmar mi lugar en 4to Sentido (viernes 22 de enero) para {n} persona(s). ", tail=""),
   "en": dict(head="Welcome to Friday 22 · Sebastián Domínguez Quartet! Hi, I would like to confirm my spot at 4to Sentido (Friday, January 22) for {n} person(s). ", tail="")},
 "musica-viva-2027": {
   "es": dict(head="¡Bienvenido a Música Viva 2027! Hola, quiero mi boleto para {n} persona(s) (miércoles 20 de enero). ", tail=""),
   "en": dict(head="Welcome to Música Viva 2027! Hi, I would like tickets for {n} person(s) (Wednesday, January 20). ", tail="")},
 "master-class-2027": {
   "es": dict(head="¡Bienvenido a la Master Class de Armonía Modal! Hola, quiero confirmar mi lugar para {n} persona(s) (martes 19 de enero). ", tail=""),
   "en": dict(head="Welcome to the Armonía Modal Master Class! Hi, I would like to confirm my spot for {n} person(s) (Tuesday, January 19). ", tail="")},
}
UI_TXT = {
 "es": dict(name="Tu nombre completo", people="¿Cuántas personas?", dish="Elige tu platillo", table="¿Con quién quieres sentarte? (opcional)",
            pay="¿Cómo vas a pagar?", pays=[("Mercado Pago", "Mercado Pago"), ("En taquilla", "En taquilla")],
            btn_free="Confirmar mi lugar", btn="Continuar al pago", sending="Enviando…",
            help="Después verás tu código de pedido y el botón para pagar.", help_free="Después verás tu código de confirmación.",
            errName="Escribe tu nombre para continuar.", errDish="Elige un platillo.", errPay="Elige cómo vas a pagar.",
            name_lbl="Mi nombre es ", folio_lbl="Folio: ", dish_lbl="Mi platillo es: ", table_lbl="Prefiero sentarme con: ", pay_lbl="Pago: "),
 "en": dict(name="Your full name", people="How many people?", dish="Choose your dish", table="Who would you like to sit with? (optional)",
            pay="How will you pay?", pays=[("Mercado Pago", "Mercado Pago"), ("En taquilla", "At the door")],
            btn_free="Confirm my spot", btn="Continue to payment", sending="Sending…",
            help="Next you will see your order code and the button to pay.", help_free="Next you will see your confirmation code.",
            errName="Please write your name to continue.", errDish="Choose a dish.", errPay="Choose how you will pay.",
            name_lbl="My name is ", folio_lbl="Folio: ", dish_lbl="My dish is: ", table_lbl="I'd prefer to sit with: ", pay_lbl="Payment: "),
}

def _dish_items(kind):
    if kind == "sunset":
        return [(n, SUNSET_MENU_EN[n][0], SUNSET_MENU_EN[n][1]) for n, _ in SUNSET_MENU]
    return [(a, a2, b2) for (a, _), (a2, b2) in zip(SEBAS_MENU, SEBAS_MENU_EN)]

def _dishes(kind, lang):
    out = []
    for es_name, en_name, en_desc in _dish_items(kind):
        if lang == "es":
            label, desc = (es_name, dict(SUNSET_MENU).get(es_name, "") if kind == "sunset" else dict(SEBAS_MENU)[es_name])
        else:
            label, desc = en_name, en_desc
        small = f'<small>{html.escape(desc)}</small>' if desc else ''
        out.append(f'<label class="bp-dish"><input type="radio" name="platillo" value="{html.escape(es_name)}"><span><b>{html.escape(label)}</b>{small}</span></label>')
    return "".join(out)

WAIT_TITLE = {"sunset-set-2027": "The Sunset Set", "sebastian-dominguez-2027": "Sebastián Domínguez Quartet", "musica-viva-2027": "Música Viva 2027", "master-class-2027": "Master Class"}
SOLD_OUT = set()  # slugs de conciertos agotados; ejemplo: {"sunset-set-2027"}

# Croquis real de 4to Sentido (Horacio): 14 mesas, 56 lugares. (id, cx, cy, forma, sillas)
SEBAS_TABLES = [
    ("A2", 240, 170, "r", 3), ("M7", 356, 170, "d", 4), ("M8", 472, 170, "d", 4), ("M9", 588, 170, "r", 6),
    ("M10", 704, 170, "d", 4), ("M11", 820, 170, "d", 4), ("M12", 936, 170, "d", 4),
    ("A1", 240, 430, "r", 2), ("M6", 356, 430, "r", 4), ("M5", 472, 430, "d", 4), ("M4", 588, 430, "r", 6),
    ("M3", 704, 430, "d", 4), ("M2", 820, 430, "d", 4), ("M1", 936, 430, "d", 4),
]
RECT_W = {2: 70, 3: 80, 4: 88, 6: 104}

def _table_svg(tid, x, y, kind, seats, es):
    word = "Mesa " if es else "Table "
    cap = (f"{seats} lugares" if es else f"{seats} seats")
    g = [f'<g class="tb" role="button" tabindex="0" aria-label="{word}{tid}, {cap}" data-mesa="{word}{tid}" data-cap="{cap}">',
         f'<circle class="hit" cx="{x}" cy="{y}" r="56"/>']
    if kind == "d":
        h = 46
        for dx, dy in ((-33, -33), (33, -33), (33, 33), (-33, 33)):
            g.append(f'<circle class="ch" cx="{x+dx}" cy="{y+dy}" r="8"/>')
        g.append(f'<polygon class="sh" points="{x},{y-h} {x+h},{y} {x},{y+h} {x-h},{y}"/>')
    else:
        w, hh = RECT_W[seats], 52
        top, bot = (seats + 1) // 2, seats // 2
        for n_, cy_ in ((top, y - hh/2 - 15), (bot, y + hh/2 + 15)):
            for i in range(n_):
                cx = x - w/2 + w*(i+0.5)/n_
                g.append(f'<circle class="ch" cx="{cx:.0f}" cy="{cy_:.0f}" r="8"/>')
        g.append(f'<rect class="sh" x="{x-w/2:.0f}" y="{y-hh/2:.0f}" width="{w}" height="{hh}" rx="6"/>')
    g.append(f'<text x="{x}" y="{y+(9 if len(tid) > 2 else 11)}" text-anchor="middle" class="tn{' t3' if len(tid) > 2 else ''}">{tid}</text></g>')
    return "".join(g)

def table_map_html(lang):
    es = lang == "es"
    zones = ('<rect x="520" y="14" width="220" height="58" rx="6" class="stg"/>'
             f'<text x="630" y="52" text-anchor="middle" class="stt">{"Escenario" if es else "Stage"}</text>'
             '<rect x="180" y="596" width="396" height="56" rx="6" class="zn"/>'
             f'<text x="378" y="632" text-anchor="middle" class="znt">{"Barra" if es else "Bar"}</text>'
             '<rect x="584" y="596" width="396" height="56" rx="6" class="zn"/>'
             f'<text x="782" y="632" text-anchor="middle" class="znt">{"Cocina" if es else "Kitchen"}</text>'
             '<rect x="1010" y="230" width="96" height="270" rx="6" class="zn"/>'
             f'<text x="1058" y="374" text-anchor="middle" class="znt" transform="rotate(-90 1058 365)">{"Entrada" if es else "Entrance"}</text>')
    tables = "".join(_table_svg(*t, es) for t in SEBAS_TABLES)
    svg = ('<svg class="tmap" viewBox="170 0 950 670" role="img" aria-label="' + ("Mapa de mesas de 4to Sentido" if es else "4to Sentido table map") + '">'
           + zones + tables + '</svg>')
    label = "Elige tu mesa (opcional)" if es else "Choose your table (optional)"
    none = "Ninguna todavía" if es else "None yet"
    pre = "Mesa elegida: " if es else "Chosen table: "
    help_ = ("Toca una mesa para elegirla. Toca de nuevo para quitarla. Los puntos son los lugares de cada mesa."
             if es else "Tap a table to choose it. Tap again to clear it. The dots are each table's seats.")
    return (f'<fieldset><legend>{label}</legend>{svg}'
            f'<input type="hidden" name="mesa" value=""><p class="tb-sel" data-pre="{pre}" data-none="{none}">{none}</p>'
            f'<p class="bp-help">{help_}</p></fieldset>')

TABLE_CSS = ("<style>.tmap{width:100%;max-width:600px;display:block;margin:10px 0 6px}"
             ".tmap .stg{fill:none;stroke:currentColor;stroke-opacity:.6;stroke-width:2;stroke-dasharray:8 6}"
             ".tmap .stt{fill:currentColor;font-size:26px;letter-spacing:.14em;text-transform:uppercase;opacity:.85}"
             ".tmap .zn{fill:currentColor;fill-opacity:.06;stroke:currentColor;stroke-opacity:.35;stroke-width:2}"
             ".tmap .znt{fill:currentColor;font-size:24px;letter-spacing:.14em;text-transform:uppercase;opacity:.7}"
             ".tmap .tb{cursor:pointer;color:currentColor;outline:none}"
             ".tmap .tb .hit{fill:transparent}"
             ".tmap .tb .sh{fill:none;stroke:currentColor;stroke-width:3;transition:all .2s}"
             ".tmap .tb .ch{fill:currentColor;fill-opacity:.45;transition:all .2s}"
             ".tmap .tb .tn{fill:currentColor;font-size:31px;letter-spacing:-.02em;font-family:Georgia,serif;font-weight:700}"
             ".tmap .tb .tn.t3{font-size:25px}"
             ".tmap .tb:hover .sh,.tmap .tb:focus .sh{fill:currentColor;fill-opacity:.15}"
             ".tmap .tb.on .sh{fill:currentColor;fill-opacity:.9}.tmap .tb.on .ch{fill-opacity:.95}.tmap .tb.on .tn{fill:var(--tb-on,#2A143F)}"
             ".tb-sel{margin:4px 0 0;font-weight:600}</style>")

PRECIO_BOLETO = {"sunset-set-2027": 700, "sebastian-dominguez-2027": 700, "musica-viva-2027": 250}

NOTICE_TXT = {
    "es": "Tu boleto llega a tu correo cuando se confirma el pago. Si no lo ves, revisa la carpeta de spam.",
    "en": "Your ticket arrives by email once your payment is confirmed. If you don't see it, check your spam folder.",
}
NOTICE_FREE = {
    "es": "Tu confirmación llega a tu correo. Si no la ves, revisa la carpeta de spam.",
    "en": "Your confirmation arrives by email. If you don't see it, check your spam folder.",
}

def order_form(slug, lang, dishes_html="", table=False, people=True, pay=False, free=False, hidden=False, waitlist=False, perdish=False, folios=False):
    U = UI_TXT[lang]; O = ORDER_TXT[slug][lang]
    head = (f"Hola, quiero anotarme en la lista de espera de {WAIT_TITLE[slug]}. Somos {{n}} persona(s). " if lang == "es"
            else f"Hi, I would like to join the waitlist for {WAIT_TITLE[slug]}. We are {{n}} person(s). ") if waitlist else O["head"]
    cfg = dict(code=EVENT_CODE[slug], ev=slug, idioma=lang, free=bool(free), dish=bool(dishes_html), pay=pay,
               estado=("Lista de espera" if waitlist else "Pendiente de confirmar"),
               wa="https://wa.me/523351221400", head=head, tail=("" if waitlist else O["tail"]), name=U["name_lbl"], folio=U["folio_lbl"], perdish=bool(perdish and dishes_html), folios=False,
               folioTxt=("Boleto " if lang == "es" else "Ticket "), errFolio=("Escribe un folio válido del 001 al 200 para cada boleto, sin repetir." if lang == "es" else "Enter a valid ticket number from 001 to 200 for each ticket, without repeats."),
               dishTxt=U["dish_lbl"], table=(("Mesa elegida: " if lang == "es" else "Chosen table: ") if slug == "sebastian-dominguez-2027" else U["table_lbl"]), payTxt=U["pay_lbl"], sending=U["sending"],
               errName=U["errName"], errDish=U["errDish"], errPay=U["errPay"], errMail=("Escribe un correo electrónico válido." if lang == "es" else "Enter a valid email address."), precio=(PRECIO_BOLETO.get(slug, 0) if folios else 0), errWa=("Escribe un número de WhatsApp de 10 dígitos." if lang == "es" else "Enter a 10-digit WhatsApp number."), )
    cfg_attr = html.escape(json.dumps(cfg, ensure_ascii=False), quote=True)
    parts = [f'<fieldset><label class="bp-field">{U["name"]}<input name="nombre" type="text" maxlength="80" autocomplete="name"></label></fieldset>']
    if people:
        parts.append(f'<fieldset><label class="bp-field">{U["people"]}<input name="personas" type="number" min="1" max="20" value="1" inputmode="numeric"></label></fieldset>')
    if folios:
        em_lbl, em_ph = ("Tu correo electrónico (ahí te llega el boleto)", "tu@correo.com") if lang == "es" else ("Your email (your ticket is sent here)", "you@email.com")
        parts.append(f'<fieldset><label class="bp-field">{em_lbl}<input name="correo" type="email" maxlength="120" autocomplete="email" inputmode="email" placeholder="{em_ph}"></label></fieldset>')
        wa_lbl = "Tu WhatsApp (10 dígitos)" if lang == "es" else "Your WhatsApp (10 digits)"
        parts.append(f'<fieldset><label class="bp-field">{wa_lbl}<input name="whatsapp" type="tel" maxlength="20" autocomplete="tel" inputmode="tel" placeholder="33 1234 5678"></label></fieldset>')
        consent = ("Quiero recibir avisos de próximos conciertos por correo y WhatsApp. Puedo darme de baja cuando quiera. <a href='/aviso-de-privacidad/' target='_blank' rel='noopener'>Aviso de privacidad</a>." if lang == "es"
                   else "Send me news about upcoming concerts by email and WhatsApp. I can unsubscribe at any time. <a href='/en/aviso-de-privacidad/' target='_blank' rel='noopener'>Privacy notice</a>.")
        parts.append(f'<fieldset><label class="bp-consent"><input type="checkbox" name="acepta" value="si"><span>{consent}</span></label></fieldset>')
    if perdish and dishes_html and slug == "sebastian-dominguez-2027":
        parts.append('<p class="bp-help">' + ("Todos empiezan con <b>sopa de champiñón</b> de entrada. Elige el plato fuerte de cada persona." if lang == "es"
                     else "Everyone starts with <b>mushroom soup</b>. Choose each guest's main course.") + '</p>')
    if perdish and dishes_html:
        persona, dish_lbl = ("Persona", U["dish"]) if lang == "es" else ("Guest", U["dish"])
        parts.append(f'<div class="bp-perdish" data-persona="{persona}" data-dish-label="{html.escape(dish_lbl)}"><template class="bp-dtpl">{dishes_html}</template><div class="bp-slots"></div></div>')
    elif dishes_html:
        parts.append(f'<fieldset><legend>{U["dish"]}</legend>{dishes_html}</fieldset>')
    if table and slug == "sebastian-dominguez-2027":
        parts.append(table_map_html(lang))
    elif table:
        parts.append(f'<fieldset><label class="bp-field">{U["table"]}<input name="mesa" type="text" maxlength="120"></label></fieldset>')
    if pay:
        parts.append('<fieldset><legend>' + U["pay"] + '</legend>' + "".join(
            f'<label class="bp-dish"><input type="radio" name="pago" value="{v}"><span><b>{l}</b></span></label>' for v, l in U["pays"]) + '</fieldset>')
    btn_txt = U["btn_free"] if free else U["btn"]
    if waitlist:
        btn_txt = "Anotarme en la lista de espera" if lang == "es" else "Join the waitlist"
    notice = f'<p class="bp-help bp-notice">{(NOTICE_FREE if free else NOTICE_TXT)[lang]}</p>' if folios else ""
    hid = " hidden" if hidden else ""
    return (f'<form class="bp-menu bp-reg" id="formulario-{lang}" data-lang="{lang}" data-cfg="{cfg_attr}" novalidate{hid}>' + "".join(parts)
            + notice + f'<p class="bp-err" role="alert" hidden></p><button class="bp-btn" type="button">{btn_txt}</button>'
            + f'<p class="bp-help">{U["help_free"] if free else U["help"]}</p></form>')

ORDER_JS = ('(function(){var END=' + json.dumps(SUNSET_ENDPOINT) + ';'
 'function mostrarConf(f,C,folio,msg,u){var es=C.idioma==="es";f.hidden=true;'
 'if(!document.getElementById("bpconf-css")){var st=document.createElement("style");st.id="bpconf-css";st.textContent=".bp-conf{margin:18px 0}.bp-conf-t{font-size:22px;font-weight:700;margin:0 0 8px}.bp-conf-code{font-size:34px;font-weight:700;letter-spacing:.06em;margin:4px 0 12px}.bp-conf .bp-btn{display:block;text-align:center;text-decoration:none;margin-top:12px}";document.head.appendChild(st);}'
 'var box=document.createElement("div");box.className="bp-conf";'
 'var h=document.createElement("p");h.className="bp-conf-t";h.textContent=C.free?(es?"¡Listo! Tu lugar está registrado":"Done! Your spot is registered"):(es?"Tu pedido está registrado":"Your order is registered");'
 'var c=document.createElement("p");c.className="bp-conf-code";c.textContent=folio;'
 'var t=document.createElement("p");t.className="bp-help";t.textContent=C.free?(es?"Guarda este código. Te enviaremos tu confirmación a tu correo.":"Save this code. We will send your confirmation to your email."):(es?"Guarda este código. Toca «Pagar ahora». Cuando se confirme tu pago, te llega tu boleto al correo.":"Save this code. Tap “Pay now”. Once your payment is confirmed, your ticket arrives by email.");'
 'box.appendChild(h);box.appendChild(c);box.appendChild(t);'
 'if(u){var a=document.createElement("a");a.className="bp-btn";a.href=u;a.target="_blank";a.rel="noopener";a.textContent=es?"Pagar ahora":"Pay now";box.appendChild(a);}'
 'var w=document.createElement("a");w.className="bp-btn";w.target="_blank";w.rel="noopener";w.href=C.wa+"?text="+encodeURIComponent(msg);w.textContent=es?"Escribirnos por WhatsApp":"Message us on WhatsApp";box.appendChild(w);'
 'f.parentNode.insertBefore(box,f.nextSibling);}'
 'function fo(c){return "RZ-"+c+"-"+Date.now().toString(36).slice(-4).toUpperCase()+Math.random().toString(36).slice(2,5).toUpperCase();}'
 'Array.prototype.forEach.call(document.querySelectorAll("form.bp-reg"),function(f){'
 'var C=JSON.parse(f.getAttribute("data-cfg"));var btn=f.querySelector("button.bp-btn");var err=f.querySelector(".bp-err");'
 'btn.addEventListener("click",function(){err.hidden=true;'
 'var nombre=f.querySelector("input[name=nombre]").value.trim();'
 'var pe=f.querySelector("input[name=personas]");var pers=pe?parseInt(pe.value,10):1;if(!pers||pers<1)pers=1;if(pers>20)pers=20;'
 'var dish=f.querySelector("input[name=platillo]:checked");var pay=f.querySelector("input[name=pago]:checked");'
 'var dishVal=dish?dish.value:"";var folioVal="";if(C.folios){var fl=[],seen={},bad=false;for(var j=1;j<=pers;j++){var fi=f.querySelector("input[name=folio_"+j+"]");var fv=fi?fi.value.trim():"";if(!/^\\d{1,3}$/.test(fv)){bad=true;break;}var fn=parseInt(fv,10);if(fn<1||fn>200||seen[fn]){bad=true;break;}seen[fn]=true;var tipo=fn<=100?(C.idioma==="es"?"físico":"physical"):(C.idioma==="es"?"en línea":"online");var fz=("00"+fn).slice(-3);fl.push(j+") "+fz+" ("+tipo+")");}if(bad){err.textContent=C.errFolio;err.hidden=false;return;}folioVal=fl.join("; ");}'
 'if(C.perdish){var parts=[],miss=false;for(var i=1;i<=pers;i++){var c=f.querySelector("input[name=platillo_"+i+"]:checked");if(!c){miss=true;break;}parts.push(i+") "+c.value);}if(miss){err.textContent=C.errDish;err.hidden=false;return;}dishVal=parts.join("; ");}'
 'var mesaEl=f.querySelector("input[name=mesa]");var mesa=mesaEl?mesaEl.value.trim():"";'
 'if(!nombre){err.textContent=C.errName;err.hidden=false;return;}'
 'if(C.dish&&!C.perdish&&!dish){err.textContent=C.errDish;err.hidden=false;return;}'
 'if(C.pay&&!pay){err.textContent=C.errPay;err.hidden=false;return;}'
 'var coEl=f.querySelector("input[name=correo]");var correo=coEl?coEl.value.trim():"";if(C.folios&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(correo)){err.textContent=C.errMail;err.hidden=false;return;}'
 'var waEl=f.querySelector("input[name=whatsapp]");var wa=waEl?waEl.value.replace(/\\D/g,""):"";if(wa.length===12&&wa.indexOf("52")===0)wa=wa.slice(2);if(waEl&&wa.length!==10){err.textContent=C.errWa;err.hidden=false;return;}'
 'var acEl=f.querySelector("input[name=acepta]");var acepta=acEl&&acEl.checked?"si":"no";'
 'var folio=fo(C.code);'
 'var UP=new URLSearchParams(window.location.search);var origen=(UP.get("utm_source")||"directo")+(UP.get("utm_campaign")?"/"+UP.get("utm_campaign"):"");var q=new URLSearchParams({evento:C.ev,folio:folio,nombre:nombre,personas:String(pers),boletos:folioVal,platillo:dishVal,mesa:mesa,pago:pay?pay.value:"",idioma:C.idioma,estado:C.estado,origen:origen,correo:correo,whatsapp:wa,acepta:acepta});'
 'var sent=false;var go=function(u){if(!sent){sent=true;mostrarConf(f,C,folio,msg,u||"");}};'
 'var fallo=function(m){clearTimeout(tmo);sent=false;btn.disabled=false;btn.textContent=btnTxt;err.textContent=m;err.hidden=false;};'
 'fetch(END+"?"+q.toString(),{keepalive:true}).then(function(r){return r.json();}).then(function(j){if(!j||j.ok===false){var em=String(j&&j.error||"");fallo(em.indexOf("WhatsApp")>=0?C.errWa:(C.idioma==="es"?"No pudimos registrar tu pedido. Intenta de nuevo o escríbenos por WhatsApp.":"We could not register your order. Please try again or message us on WhatsApp."));return;}clearTimeout(tmo);go(j.pagoUrl);},function(){fallo(C.idioma==="es"?"No pudimos registrar tu pedido. Intenta de nuevo o escríbenos por WhatsApp.":"We could not register your order. Please try again or message us on WhatsApp.");});'
 'var btnTxt=btn.textContent;btn.disabled=true;btn.textContent=C.sending;'
 'var msg=C.head.replace("{n}",String(pers))+C.name+nombre+". "+C.folio+folio+". "+(C.folios?C.folioTxt+folioVal+". ":"")+(C.dish&&dishVal?C.dishTxt+dishVal+". ":"")+(mesa?C.table+mesa+" ("+pers+" persona(s)). ":"")+(C.pay&&pay?C.payTxt+pay.value+". ":"")+C.tail;'
 'var tmo=setTimeout(function(){go("");},12000);'
 '});});})();')

TABLE_JS = ('(function(){function pick(t){var f=t.closest("form");if(!f)return;var inp=f.querySelector("input[name=mesa]");'
 'var cur=f.querySelector(".tb.on");if(cur===t){t.classList.remove("on");t.setAttribute("aria-pressed","false");inp.value="";}'
 'else{if(cur){cur.classList.remove("on");cur.setAttribute("aria-pressed","false");}t.classList.add("on");t.setAttribute("aria-pressed","true");inp.value=t.getAttribute("data-mesa");}'
 'var sel=f.querySelector(".tb-sel");if(sel){sel.textContent=inp.value?sel.getAttribute("data-pre")+inp.value+(t.classList.contains("on")&&t.getAttribute("data-cap")?" · "+t.getAttribute("data-cap"):""):sel.getAttribute("data-none");}}'
 'document.addEventListener("click",function(e){var t=e.target.closest&&e.target.closest(".tb");if(t)pick(t);});'
 'document.addEventListener("keydown",function(e){if(e.key!=="Enter"&&e.key!==" ")return;var t=e.target.closest&&e.target.closest(".tb");if(t){e.preventDefault();pick(t);}});})();')

PERDISH_JS = ('(function(){function sync(f){var pe=f.querySelector("input[name=personas]");var box=f.querySelector(".bp-perdish");if(!pe||!box)return;'
 'var n=parseInt(pe.value,10);if(!n||n<1)n=1;if(n>20)n=20;var slots=box.querySelector(".bp-slots");var tpl=box.querySelector("template.bp-dtpl").innerHTML;'
 'var cur=slots.children.length;'
 'for(var i=cur+1;i<=n;i++){var fs=document.createElement("fieldset");fs.innerHTML="<legend>"+box.getAttribute("data-persona")+" "+i+" · "+box.getAttribute("data-dish-label")+"</legend>"+tpl.split(\'name="platillo"\').join(\'name="platillo_\'+i+\'"\').split(\'name="folio"\').join(\'name="folio_\'+i+\'"\');slots.appendChild(fs);}'
 'while(slots.children.length>n){slots.removeChild(slots.lastElementChild);}}'
 'Array.prototype.forEach.call(document.querySelectorAll("form.bp-reg"),function(f){var pe=f.querySelector("input[name=personas]");if(!pe||!f.querySelector(".bp-perdish"))return;'
 'sync(f);pe.addEventListener("input",function(){sync(f);});pe.addEventListener("change",function(){sync(f);});});})();')

QTY_READ_JS = ("(function(){var n=parseInt(new URLSearchParams(window.location.search).get('boletos'),10);"
  "if(n>=1&&n<=20){var p=document.querySelector('form.bp-reg input[name=personas]');if(p){p.value=n;p.dispatchEvent(new Event('input'));}}})();")

def order_script():
    return '<script>' + ORDER_JS + '</script><script>' + TABLE_JS + '</script><script>' + PERDISH_JS + '</script><script>' + QTY_READ_JS + '</script>'

def reg_form_html(slug, lang, **kw):
    return order_form(slug, lang, **kw) + order_script()

def menus_html(kind, wa_base, lang="es"):
    slug = "sunset-set-2027" if kind == "sunset" else "sebastian-dominguez-2027"
    switch = ('<div class="bp-lang" role="group" aria-label="Idioma / Language">'
              '<button type="button" data-set="en"' + (' class="on"' if lang == "en" else '') + '>English</button>'
              '<button type="button" data-set="es"' + (' class="on"' if lang == "es" else '') + '>Español</button></div>')
    forms = "".join(order_form(slug, l, dishes_html=_dishes(kind, l), table=(kind == "sebas"), people=True, perdish=True, folios=True, hidden=(l != lang)) for l in ("es", "en"))
    show = ('<script>(function(){var sw=document.querySelectorAll(".bp-lang button");'
            'function show(l){Array.prototype.forEach.call(document.querySelectorAll("form.bp-menu"),function(f){f.hidden=f.getAttribute("data-lang")!==l;});'
            'Array.prototype.forEach.call(sw,function(b){b.classList.toggle("on",b.getAttribute("data-set")===l);});}'
            'Array.prototype.forEach.call(sw,function(b){b.addEventListener("click",function(){show(b.getAttribute("data-set"));});});'
            'show("' + lang + '");})();</script>')
    return forms + show + order_script()  # sin selector de idioma: el ES/EN del encabezado cambia toda la página

def sunset_menu_html(wa_base, lang="es"):
    return menus_html("sunset", wa_base, lang)

def sebas_menu_html(wa_base, lang="es"):
    return menus_html("sebas", wa_base, lang)

BP_DESC = {
 "es": {
  "master-class-2027": "Una clase abierta para pensar con libertad la composición y la interpretación.",
  "musica-viva-2027": "Un concierto de música original, creada y tocada aquí, en La Puerta Azul.",
  "sunset-set-2027": "Jazz al atardecer, con cena y concierto frente al Lago de Chapala.",
  "sebastian-dominguez-2027": "Cena y concierto del Sebastián Domínguez Quartet en 4to Sentido.",
 },
 "en": {
  "master-class-2027": "An open class on thinking freely about composition and performance.",
  "musica-viva-2027": "A concert of original music, created and performed here at La Puerta Azul.",
  "sunset-set-2027": "Jazz at sunset, with dinner and concert facing Lake Chapala.",
  "sebastian-dominguez-2027": "Dinner and concert with the Sebastián Domínguez Quartet at 4to Sentido.",
 },
}

def _qty_options():
    return "".join('<option value="%d">%d</option>' % (i, i) for i in range(1, 21))

def _buybar(title, label, lang="es"):
    lbl = "Boletos" if lang == "es" else "Tickets"
    js = "var p=document.querySelector('form.bp-reg input[name=personas]');if(p){p.value=this.value;p.dispatchEvent(new Event('input'));}"
    sel = ('<label style="font-size:14px">' + lbl + ' <select class="qty" aria-label="' + lbl + '" onchange="' + js + '" '
           'style="font-size:15px;padding:6px 8px;margin-left:4px">' + _qty_options() + '</select></label>')
    return ('<div class="buybar"><span class="serif">' + html.escape(title) + '</span>'
            '<span style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">' + sel + '<a class="btn" href="#paso-1">' + label + '</a></span></div>')

PAPER_AT = {"musica-viva-2027": "Mía's Boutique, Ajijic", "sunset-set-2027": "Letra CH, San Juan Cosalá", "sebastian-dominguez-2027": "4to Sentido, Tlayacapan"}

def how_block(slug, lang, free=False):
    """Pasos claros y breves para comprar (o confirmar) el boleto."""
    es = lang == "es"
    if free:
        steps = (["Escribe tus datos en el formulario de abajo.", "Toca el botón «Confirmar mi lugar».", "Recibe tu confirmación en tu correo."] if es else
                 ["Fill in your details in the form below.", "Tap the “Confirm my spot” button.", "Get your confirmation by email."])
        title = "Así confirmas tu lugar" if es else "How to confirm your spot"
    else:
        steps = (["Escribe tus datos en el formulario de abajo.", "Toca «Continuar al pago» y paga con tarjeta o transferencia.", "Recibe tu boleto con código QR en tu correo."] if es else
                 ["Fill in your details in the form below.", "Tap “Continue to payment” and pay by card or bank transfer.", "Get your ticket with a QR code by email."])
        title = "Así compras tu boleto" if es else "How to buy your ticket"
    ol = "".join(f"<li>{html.escape(x)}</li>" for x in steps)
    extra = ""
    if not free:
        paper = PAPER_AT.get(slug)
        pol = ("<b>Sin reembolsos.</b> Puedes cambiar el nombre del asistente hasta 48 horas antes." if es else
               "<b>No refunds.</b> You can change the attendee's name up to 48 hours before.")
        extra = f'<p class="bp-policy">{pol}</p>'
        if paper:
            extra += f'<p class="bp-policy">' + (f"¿Prefieres boleto en papel? Cómpralo en {html.escape(paper)}." if es else f"Prefer a paper ticket? Buy it at {html.escape(paper)}.") + '</p>'
    return f'<h2>{title}</h2><ol class="bp-how">{ol}</ol>{extra}'

def help_line(lang):
    es = lang == "es"
    t = "¿Necesitas ayuda? Escríbenos por WhatsApp" if es else "Need help? Message us on WhatsApp"
    return f'<p class="bp-helpwa"><a href="https://wa.me/523351221400" target="_blank" rel="noopener">{t}: 33 5122 1400</a></p>'

def og_img(slug, lang):
    k = {"sunset-set-2027": "sunset", "sebastian-dominguez-2027": "sebastian"}.get(slug, "encuentro")
    return f"/assets/site/og-{k}-{lang}.jpg"

def buy_page(e):
    P = POSTER[e["slug"]]
    href = e["mp"] or WA_FLYER
    t = e["theme"]
    DESC = BP_DESC["es"][e["slug"]]
    meta_rows = "".join(f'<div class="bp-row"><span>{html.escape(a)}</span><span>{html.escape(b)}</span></div>' for a, b in P["facts"])
    ev = {"@context":"https://schema.org","@type":"MusicEvent","name": e["t"], "startDate": e["start"], "endDate": e["end"],
          "eventStatus":"https://schema.org/EventScheduled","eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
          "location":{"@type":"Place","name":e["venue"],"address":{"@type":"PostalAddress","streetAddress":e["street"],"addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"}},
          "organizer":{"@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/"}}
    if e["mp"]:
        ev["offers"]={"@type":"Offer","url":e["mp"],"price":e["price_num"],"priceCurrency":"MXN","availability":"https://schema.org/InStock","validFrom":"2026-12-19"}

    if P.get("free"):
        free_form = reg_form_html(e["slug"], "es", people=True, free=True, folios=True)
        wa_text = P.get("tag_wa", "¡Bienvenido!") + " Hola, quiero confirmar mi lugar en la " + P["h1"] + " (19 de enero, La Puerta Azul)."
        wa_href = P["phone_href"] + "?text=" + __import__("urllib.parse").parse.quote(wa_text)
        ev["@type"] = "EducationEvent"
        body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(P["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(P["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "es")}
 <div class="bp-meta">{meta_rows}</div>
 <div class="bp-prices">
  <div class="bp-price on"><small>Entrada</small><strong>{html.escape(P["price"])}</strong><em>{html.escape(P["price_note"])}</em></div>
 </div>
 {how_block(e["slug"], "es", free=True)}
 <hr>
 <h2 id="paso-1">Tus datos</h2>
 {free_form}
 {help_line("es")}
 <div class="bp-foot">
  Una producción de Rezzonante Producciones · 4º Encuentro Internacional de Músicos de Jazz 2027<br>
  <a href="mailto:rezzonante@gmail.com">rezzonante@gmail.com</a> · <a href="{P["phone_href"]}">{html.escape(P["phone"])}</a>
  <br><a class="bp-back" href="/">← Volver al Encuentro · 19–22 enero 2027</a>
 </div>
</div></main>
"""
        return page(e["t"], t, body, _buybar(e["t"], "Confirmar mi lugar"), desc=BP_DESC["es"][e["slug"]], image=og_img(e["slug"], "es"), jsonld=ev, extra=BUY_CSS, cur=f"/{e['slug']}/")

    price_title = "Boleto" if e["slug"] != "musica-viva-2027" else "Entrada"
    if P["program"]:
        horario = "".join(f'<div class="bp-row"><span>{html.escape(n)}</span><span>{html.escape(h)}</span></div>' for n, h, _ in P["program"])
    else:
        horario = '<div class="bp-row"><span>Inicio</span><span>6:00 pm</span></div>'
    if e["slug"] == "sunset-set-2027":
        step2_html = ('<h2 id="paso-1">Tus datos y tu platillo</h2>'
                      + sunset_menu_html("https://wa.me/523351221400"))
    elif e["slug"] == "sebastian-dominguez-2027":
        step2_html = ('<h2 id="paso-1">Tus datos, tu platillo y tu mesa</h2>'
                      + sebas_menu_html("https://wa.me/523351221400"))
    else:
        step2_html = ('<h2 id="paso-1">Tus datos</h2>'
                      + reg_form_html(e["slug"], "es", people=True, folios=(e["slug"] == "musica-viva-2027")))
    body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(P["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(P["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "es")}
 <div class="bp-meta">{meta_rows}</div>
 <div class="bp-prices">
  <div class="bp-price on"><small>{price_title}</small><strong>{html.escape(P["price"])}</strong><em>{html.escape(P["price_note"])}</em></div>
 </div>
 {how_block(e["slug"], "es")}
 <hr>
 {step2_html}
 {help_line("es")}
 <div class="bp-foot">
  Una producción de Rezzonante Producciones · 4º Encuentro Internacional de Músicos de Jazz 2027<br>
  <a href="mailto:rezzonante@gmail.com">rezzonante@gmail.com</a> · <a href="{P["phone_href"]}">{html.escape(P["phone"])}</a>
  <br><a class="bp-back" href="/">← Volver al Encuentro · 19–22 enero 2027</a>
 </div>
</div></main>
"""
    return page(e["t"], t, body, _buybar(e["t"], "Comprar boletos"), desc=BP_DESC["es"][e["slug"]], image=og_img(e["slug"], "es"), jsonld=ev, extra=BUY_CSS, cur=f"/{e['slug']}/")

EN_EVENT = {
 "musica-viva-2027": dict(
   kicker="La Puerta Azul · 4th Encounter · Ajijic 2027", sub="Sebastián Domínguez · Pablo Loaiza · Gilberto Ríos · Eleazar Soto",
   tag="Original music · One night only · Never repeated",
   facts=[("Wednesday, January 20 · 6:00 pm", "La Puerta Azul · Boulevard de Jin Xi 46, Ajijic")],
   price_title="Admission", price="$250", price_note="MXN · admission",
   buy_note="Tickets at Mia's Boutique and online", faq_buy="Buy only at rezzonante.com or physical tickets at Mía's Boutique.",
   program=[], start_line="Start 6:00 pm", cta="Buy tickets",
   wa_en="Welcome to Música Viva 2027!", wa_phrase="Música Viva 2027"),
 "sunset-set-2027": dict(
   kicker="Letra CH presents · Música Viva 2027", sub="Eleazar Soto Quartet",
   tag="One night · One sunset · Never repeated",
   facts=[("Thursday, January 21", "Dinner 5:00 pm · Concert 6:00 pm"), ("Letra CH · Carr. Jocotepec-Chapala 645, San Juan Cosalá", "Limited seating")],
   price_title="Ticket", price="$700", price_note="MXN · includes dinner and concert",
   buy_note="Tickets at La Letra CH and online · Limited seating",
   faq_buy="Buy only at rezzonante.com or physical tickets at Letra CH, San Juan Cosalá.",
   program=[("Gala dinner", "5:00 pm", "Dinner included with your ticket."), ("Live concert", "6:00 pm", "Eleazar Soto Quartet, live, one night only.")],
   start_line="", cta="Buy tickets", wa_en="Welcome to The Sunset Set!", wa_phrase="The Sunset Set (Thursday, January 21)"),
 "sebastian-dominguez-2027": dict(
   kicker="Música Viva · 4th Encounter · Ajijic 2027", sub="Quartet",
   tag="One night only · Never repeated",
   facts=[("Friday, January 22", "Dinner 4:30 pm · Concert 5:30 pm"), ("4to Sentido Restaurant", "Chulavista 89, San Antonio Tlayacapan")],
   price_title="Ticket", price="$700", price_note="MXN · includes starter, main course and the concert · drinks not included",
   buy_note="Reservations and tickets at 4to Sentido · 33 51 22 14 00",
   faq_buy="Buy only at rezzonante.com or physical tickets at 4to Sentido, Tlayacapan.",
   program=[("Dinner", "4:30 pm", "Starter and main course included with your ticket."), ("Concert", "5:30 pm", "Sebastián Domínguez Quartet, live.")],
   start_line="", cta="Buy tickets", wa_en="Welcome to Friday 22 · Sebastián Domínguez Quartet!", wa_phrase="4to Sentido, Friday, January 22"),
 "master-class-2027": dict(
   kicker="La Puerta Azul · 4th Encounter · Ajijic 2027", sub="Armonía Modal · Sebastián Domínguez",
   tag="Tools for building free thinking in composition and interpretation.",
   facts=[("Tuesday, January 19", "4:00 pm – 6:00 pm"), ("La Puerta Azul", "Boulevard de Jin Xi 46, Ajijic")],
   price_title="Admission", price="Free", price_note="free admission · limited spots",
   buy_note="Confirm your spot on WhatsApp", faq_buy="Confirm your spot by WhatsApp at 33 51 22 14 00.",
   program=[], start_line="", cta="Confirm my spot", wa_en="Welcome to the Armonía Modal Master Class!", wa_phrase="the Armonía Modal Master Class"),
}

VENUE_BLOCK = {
  "es": "Mientras el sol se despide sobre San Antonio Tlayacapan, el Sebastián Domínguez Quartet convierte la tarde en una conversación de jazz. Cada frase se despliega con calma, del primer acorde a la última nota. La cena acompaña el concierto en 4to Sentido, Chulavista 89.",
  "en": "As the sun sinks over San Antonio Tlayacapan, the Sebastián Domínguez Quartet turns the evening into a conversation in jazz. Every phrase unfolds slowly, from the first chord to the last note, while dinner is served at 4to Sentido, Chulavista 89. Come for the music, stay for the sunset.",
}

def venue_block(slug, lang):
    return ""

def buy_page_en(e):
    P = POSTER[e["slug"]]
    E = EN_EVENT[e["slug"]]
    import urllib.parse as _up
    t = e["theme"]
    href = e["mp"] or WA_FLYER
    DESC = BP_DESC["en"][e["slug"]]
    meta_rows = "".join(f'<div class="bp-row"><span>{html.escape(a)}</span><span>{html.escape(b)}</span></div>' for a, b in E["facts"])
    ev = {"@context":"https://schema.org","@type":"MusicEvent","name": e["t"], "startDate": e["start"], "endDate": e["end"],
          "eventStatus":"https://schema.org/EventScheduled","eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
          "location":{"@type":"Place","name":e["venue"],"address":{"@type":"PostalAddress","streetAddress":e["street"],"addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"}},
          "organizer":{"@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/en/"}}
    if e["mp"]:
        ev["offers"]={"@type":"Offer","url":e["mp"],"price":e["price_num"],"priceCurrency":"MXN","availability":"https://schema.org/InStock","validFrom":"2026-12-19"}
    back = '<div class="bp-foot">A production of Rezzonante Producciones · 4th International Jazz Musicians Meeting 2027<br><a href="mailto:rezzonante@gmail.com">rezzonante@gmail.com</a> · <a href="' + P["phone_href"] + '">' + html.escape(P["phone"]) + '</a><br><a class="bp-back" href="/en/">← Back to the Encounter · January 19–22, 2027</a></div>'
    wa_base = P["phone_href"]

    if P.get("free"):
        free_form = reg_form_html(e["slug"], "en", people=True, free=True, folios=True)
        wa_text = E["wa_en"] + " Hi, I'd like to confirm my spot at " + E["wa_phrase"] + " (January 19, La Puerta Azul)."
        wa_href = wa_base + "?text=" + _up.quote(wa_text)
        wa_es = P.get("tag_wa", "¡Bienvenido!") + " Hola, quiero confirmar mi lugar en la " + P["h1"] + " (19 de enero, La Puerta Azul)."
        wa_href_es = wa_base + "?text=" + _up.quote(wa_es)
        ev["@type"] = "EducationEvent"
        body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(E["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(E["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "en")}
 <div class="bp-meta">{meta_rows}</div>
 <div class="bp-prices"><div class="bp-price on"><small>Admission</small><strong>{html.escape(E["price"])}</strong><em>{html.escape(E["price_note"])}</em></div></div>
 {how_block(e["slug"], "en", free=True)}
 <hr>
 <h2 id="paso-1">Your details</h2>
 {free_form}
 {help_line("en")}
 {back}
</div></main>
"""
        return page(e["t"], t, body, _buybar(e["t"], "Confirm my spot", lang="en"), desc=BP_DESC["en"][e["slug"]], image=og_img(e["slug"], "en"), jsonld=ev, extra=BUY_CSS, lang="en", cur=f"/{e['slug']}/")

    price_title = E["price_title"]
    if E["program"]:
        horario = "".join(f'<div class="bp-row"><span>{html.escape(n)}</span><span>{html.escape(h)}</span></div>' for n, h, _ in E["program"])
    else:
        horario = f'<div class="bp-row"><span>Start</span><span>6:00 pm</span></div>'
    if e["slug"] == "sunset-set-2027":
        step2_html = ('<h2 id="paso-1">Your details and your dish</h2>'
                      + sunset_menu_html("https://wa.me/523351221400", lang="en"))
    elif e["slug"] == "sebastian-dominguez-2027":
        step2_html = ('<h2 id="paso-1">Your details, your dish and your table</h2>'
                      + sebas_menu_html("https://wa.me/523351221400", lang="en"))
    else:
        step2_html = ('<h2 id="paso-1">Your details</h2>'
                      + reg_form_html(e["slug"], "en", people=True, folios=(e["slug"] == "musica-viva-2027")))
    body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(E["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(E["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "en")}
 <div class="bp-meta">{meta_rows}</div>
 <div class="bp-prices">
  <div class="bp-price on"><small>{price_title}</small><strong>{html.escape(E["price"])}</strong><em>{html.escape(E["price_note"])}</em></div>
 </div>
 {how_block(e["slug"], "en")}
 <hr>
 {step2_html}
 {help_line("en")}
 {back}
</div></main>
"""
    return page(e["t"], t, body, _buybar(e["t"], "Buy tickets", lang="en"), desc=BP_DESC["en"][e["slug"]], image=og_img(e["slug"], "en"), jsonld=ev, extra=BUY_CSS, lang="en", cur=f"/{e['slug']}/")

def event_page(e):
    if e["slug"] in POSTER:
        return buy_page(e)
    t = e["theme"]
    scene_key = {"musica-viva-2027":"encuentro","sunset-set-2027":"sunset","sebastian-dominguez-2027":"noche","master-class-2027":"master"}[e["slug"]]
    img = f'<div class="hero-img hero-scene">{scene(scene_key)}</div>'
    back = ""
    if e["slug"] == "sunset-set-2027":
        back = '<img class="site-back-img" src="/assets/kit/sunset/back.webp" alt="" aria-hidden="true" loading="lazy">'
    if e["slug"] == "sunset-set-2027":
        # Lienzo del cartel 1200x1600: posición x, y, ancho, alto de cada elemento suelto
        _sun = [
          ("02", 173, -73, 1014, 907), ("03", 398, 98, 564, 564),
          ("04", 319, 19, 722, 722), ("05", 0, 640, 1200, 72), ("06", 0, 690, 1200, 52),
          ("07", 0, 715, 1200, 324), ("08", 10, 640, 360, 262), ("09", 15, 780, 287, 183),
        ]
        parts = []
        for k, x, y, w, h in _sun:
            parts.append(f'<img class="ly ly-{k}" src="/assets/kit/sunset/elements/{k}.webp" alt="" aria-hidden="true" loading="lazy" style="left:{x/12:.3f}%;top:{y/16:.3f}%;width:{w/12:.3f}%;height:{h/16:.3f}%">')
        back = '<div class="site-back fly-sebas fly-sun-back" aria-hidden="true">' + "".join(parts) + '</div>'
        img = ('<div class="hero-img"><img class="sb-photo" src="/assets/kit/sunset/elements/13.webp" '
               'alt="Eleazar Soto con saxofón" loading="lazy"></div>')
    if e["slug"] == "sebastian-dominguez-2027":
        import json as _j
        _pos = _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets/kit/sebastian/_posiciones.json"), encoding="utf-8"))
        parts = []
        for name, (x1, y1, x2, y2) in _pos.items():
            if name.startswith("12_"):
                continue
            parts.append(f'<img class="ly ly-{name[:2]}" src="/assets/kit/sebastian/web/{name}.webp" alt="" aria-hidden="true" loading="lazy" style="left:{x1/12:.3f}%;top:{y1/16:.3f}%;width:{(x2-x1)/12:.3f}%;height:{(y2-y1)/16:.3f}%">')
        sx1, sy1, sx2, sy2 = _pos["13_sello_fecha_circulo"]
        seal = (f'<div class="seal" style="left:{sx1/12:.3f}%;top:{sy1/16:.3f}%;width:{(sx2-sx1)/12:.3f}%;height:{(sy2-sy1)/16:.3f}%">'
                '<span>VIERNES</span><b>22</b><span>ENERO</span></div>')
        photo = '<img class="sb-photo" src="/assets/kit/sebastian/web/12_retrato_Sebastian_Dominguez.webp" alt="Sebastián Domínguez con guitarra" loading="lazy">'
        img = f'<div class="hero-img">{photo}</div>'
        back = ('<div class="site-back fly-sebas" aria-hidden="true">'
                + "".join(parts) + seal +
                '<img class="fly-logo" src="/assets/kit/sebastian/logo_4to_Sentido_lila.png" alt="" loading="lazy">'
                '</div>')
    href = e["mp"] or WA_FLYER
    cta_label = e["cta"]
    e.setdefault("faq_buy", "Usa el botón de compra y continúa con el pago." if e["mp"] else "Confirma tu lugar escribiendo por WhatsApp; la entrada es libre.")
    buy = f'<a class="btn" href="{href}">{cta_label} →</a>'
    bar = f'<div class="buybar"><span class="serif">{html.escape(e["t"])}</span><a class="btn" href="{href}">{cta_label}</a></div>'
    lineup = "".join(f"<span class='chip'>{html.escape(x)}</span>" for x in e["lineup"])
    extra = f'<p class="small" style="margin-top:14px;opacity:.8;font-size:14px">{e["extra"]}</p>' if e["extra"] else ""
    portrait = ""
    org_map = {
      "musica-viva-2027": ('/assets/kit/puerta_azul_azul_completo.png', 'Sede: La Puerta Azul'),
      "sebastian-dominguez-2027": ('/assets/kit/sebastian/logo_4to_Sentido_lila.png', 'Sede: 4to Sentido Restaurant'),
      "sunset-set-2027": ('/assets/kit/letra_ch_claro.png', 'Sede: Letra CH'),
      "master-class-2027": ('/assets/kit/puerta_azul_azul_completo.png', 'Sede: La Puerta Azul'),
    }
    src, label = org_map[e["slug"]]
    org = f'<a class="logo-card" href="/producciones/"><div class="lg lg-light"><img src="{src}" alt="{html.escape(label)}" loading="lazy"></div><p>{html.escape(label)}</p></a>'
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
<section class="wrap rv" style="padding-top:clamp(40px,6vw,80px);padding-bottom:0"><p class="kicker">Lineup</p><h2>Quiénes tocan</h2><div class="chips">{lineup}</div></section>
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
    body = back + body
    return page(e["t"], t, body, bar, desc=e["tag"], image="/assets/site/og-encuentro-es.jpg", jsonld=ev)

TICKET_CSS = """
.tickets{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:22px;margin-top:26px}
.ticket{margin:0;background:#fff;color:#111;border-radius:16px;padding:20px;text-align:center}
.ticket a.qr{display:block}
.ticket img{width:100%;max-width:200px;height:auto;display:block;margin:0 auto}
.ticket figcaption{margin-top:14px;display:grid;gap:6px}
.ticket figcaption b{font-size:18px}
.ticket figcaption span{font-size:14px;opacity:.75}
.ticket .btn{margin-top:10px;justify-self:center}
"""
TICKET_T = {
 "es": dict(kicker="Boletos", h2="Compra por evento", p="Escanea el código o pulsa la tarjeta para ir a la página de compra de cada concierto.", cta="Ver y comprar →", free="Gratis", cta_free="Ver y confirmar →", alt="Código QR:"),
 "en": dict(kicker="Tickets", h2="Buy by event", p="Scan the code or tap a card to open each event's ticket page.", cta="View and buy →", free="Free", cta_free="View and confirm →", alt="QR code:"),
}
TICKET_INFO = {
 "es": {"musica-viva-2027": ("Música Viva", "20 ene · $250 MXN"), "sunset-set-2027": ("The Sunset Set", "21 ene · $700 MXN"),
        "sebastian-dominguez-2027": ("Sebastián Domínguez Quartet", "22 ene · $700 MXN"), "master-class-2027": ("Master Class · Armonía Modal", "19 ene · Gratis")},
 "en": {"musica-viva-2027": ("Música Viva", "Jan 20 · $250 MXN"), "sunset-set-2027": ("The Sunset Set", "Jan 21 · $700 MXN"),
        "sebastian-dominguez-2027": ("Sebastián Domínguez Quartet", "Jan 22 · $700 MXN"), "master-class-2027": ("Master Class · Armonía Modal", "Jan 19 · Free")},
}
TICKET_DESC = {"es": {"master-class-2027": "Una clase para músicos sobre pensar con libertad la composición y la interpretación.", "musica-viva-2027": "Un concierto de música original, creada y tocada aquí, en La Puerta Azul.", "sunset-set-2027": "Jazz al atardecer, con cena y concierto frente al lago, en Letra CH.", "sebastian-dominguez-2027": "Cena y concierto del Sebastián Domínguez Quartet en 4to Sentido."}, "en": {"master-class-2027": "An open class on thinking freely about composition, improvisation and performance for musicians.", "musica-viva-2027": "A concert of original music, created and performed here at La Puerta Azul.", "sunset-set-2027": "Jazz at sunset, with dinner and concert facing Lake Chapala, at Letra CH.", "sebastian-dominguez-2027": "Dinner and concert with the Sebastián Domínguez Quartet at 4to Sentido."}}

def tickets_html(lang):
    T = TICKET_T[lang]; base = "/en" if lang == "en" else ""
    cards = []
    for slug in ["master-class-2027", "musica-viva-2027", "sunset-set-2027", "sebastian-dominguez-2027"]:
        qr, _ = BUY_QR[slug]
        name, when = TICKET_INFO[lang][slug]
        cta = T["cta_free"] if slug == "master-class-2027" else T["cta"]
        if slug == "master-class-2027":
            buy_btn = f'<a class="btn" href="{base}/{slug}/">{cta}</a>'
        else:
            lbl = "Boletos" if lang == "es" else "Tickets"
            js = "var a=this.closest('figcaption').querySelector('a.btn');a.href=a.getAttribute('data-base')+'?boletos='+this.value+'#paso-1';"
            buy_btn = ('<label style="display:block;margin:0 0 10px;font-size:15px">' + lbl + ' <select class="qty" aria-label="' + lbl + '" onchange="' + js + '" '
                       'style="font-size:15px;padding:6px 8px;margin-left:4px">' + _qty_options() + '</select></label>'
                       f'<a class="btn" data-base="{base}/{slug}/" href="{base}/{slug}/?boletos=1#paso-1">{cta}</a>')
        cards.append(f'<figure class="ticket"><a class="qr" href="{base}/{slug}/"><img src="{qr}" alt="{T["alt"]} {html.escape(name)}" loading="lazy" width="200" height="200"></a>'
                     f'<figcaption><b>{html.escape(name)}</b><span>{when}</span><span style="display:block;margin:8px 0 12px;opacity:.9;font-size:15px;line-height:1.5;height:6.5em">{html.escape(TICKET_DESC[lang][slug])}</span>{buy_btn}</figcaption></figure>')
    return (f'<section class="wrap rv" id="boletos" style="padding-top:30px;padding-bottom:30px"><p class="kicker">{T["kicker"]}</p><h2>{T["h2"]}</h2>'
            f'<p>{T["p"]}</p><div class="tickets">' + "".join(cards) + '</div></section>')

def home():
    cards = "".join(f"""<a class="box rv" href="/{e["slug"]}/" style="text-decoration:none;display:block">
<p class="kicker">{e["kicker"]}</p><h3>{html.escape(e["t"])}</h3><p class="meta">{e["meta"]}</p></a>""" for e in EVENTS if False)
    body = f"""
<section class="hero" aria-labelledby="t-home"><div class="wrap hero-grid">
 <div class="hero-copy">
  <p class="kicker">Ajijic · Jalisco · 19 – 22 enero 2027</p>
  <h1 id="t-home" style="margin-top:14px">Encuentro Internacional de Músicos de Jazz</h1>
  <p style="margin-top:18px">Cuatro noches de jazz junto al Lago de Chapala: una master class, tres conciertos y una sola semana de música viva.</p>
  <div style="margin-top:26px"><a class="btn" href="#programa">Ver programa →</a> <a class="btn ghost" href="/producciones/" style="margin-left:0">Producciones</a></div>
 </div>
 <div class="hero-img hero-scene">{scene("encuentro")}</div>
</div></section>
<div class="marquee"><div><a href="/master-class-2027/">Master Class</a> <span>✦</span> <a href="/musica-viva-2027/">Música Viva</a> <span>✦</span> <a href="/sunset-set-2027/">The Sunset Set</a> <span>✦</span> <a href="/sebastian-dominguez-2027/">Sebastián Domínguez Quartet</a> <span>✦</span> Sesión de grabación <span>✦</span></div></div>
<section class="wrap rv" aria-label="Cifras"><div class="stats">
<div><b>139</b><span>conciertos producidos</span></div><div><b>25+</b><span>años enseñando música</span></div><div><b>16</b><span>países en el escenario</span></div><div><b>6</b><span>temporadas de El Lago Suena</span></div></div></section>
<section id="quienes" class="wrap rv" style="padding-top:clamp(40px,6vw,70px);padding-bottom:10px"><p class="kicker">Lineup</p><h2>Quiénes tocan</h2>
<div class="team">
 <figure><img src="/assets/photos/gilberto-rios.jpg" alt="Gilberto Ríos tocando el contrabajo" loading="lazy" width="800" height="533"><figcaption><b>Gilberto Ríos</b><span>Contrabajo y bajo eléctrico</span></figcaption></figure>
 <figure><img src="/assets/photos/pablo-loaiza.jpg" alt="Pablo Loaiza en la batería" loading="lazy" width="800" height="533"><figcaption><b>Pablo Loaiza</b><span>Batería</span></figcaption></figure>
 <figure><img src="/assets/photos/sebastian-dominguez.jpg" alt="Sebastián Domínguez con su guitarra" loading="lazy" width="800" height="622"><figcaption><b>Sebastián Domínguez</b><span>Guitarra</span></figcaption></figure>
 <figure><img src="/assets/photos/eleazar-soto.jpg" alt="Eleazar Soto con su saxofón" loading="lazy" width="800" height="800"><figcaption><b>Eleazar Soto</b><span>Saxofón</span></figcaption></figure>
</div></section>
<section id="programa" class="wrap rv" style="padding-top:clamp(48px,7vw,90px);padding-bottom:20px"><p class="kicker">Programa</p><h2>Cuatro días</h2>
<div class="tline">
 <a class="prog-link" href="/master-class-2027/"><div><b>Martes 19 de enero</b>Master Class «Armonía Modal» con Sebastián Domínguez · 4:00–6:00 pm · entrada libre</div><span class="prog-go">Ver actividad →</span></a>
 <a class="prog-link" href="/musica-viva-2027/"><div><b>Miércoles 20 de enero</b>Música Viva · 6:00 pm · La Puerta Azul</div><span class="prog-go">Ver actividad →</span></a>
 <a class="prog-link" href="/sunset-set-2027/"><div><b>Jueves 21 de enero</b>The Sunset Set · cena 5:00 pm · concierto 6:00 pm · Letra CH, San Juan Cosalá</div><span class="prog-go">Ver actividad →</span></a>
 <a class="prog-link" href="/sebastian-dominguez-2027/"><div><b>Viernes 22 de enero</b>Sebastián Domínguez Quartet · cena 4:30 pm · concierto 5:30 pm · 4to Sentido</div><span class="prog-go">Ver actividad →</span></a>
</div></section>
{tickets_html("es")}
<section class="wrap rv" style="padding-top:30px;padding-bottom:60px"><p class="kicker">Aliados y proyectos</p><h2>Quiénes nos acompañan</h2>
<div class="logos">
 <a class="logo-card" href="/producciones/"><div class="lg"><img src="/assets/site/ciclo-jazz-2026.png" alt="Ciclo Internacional de Jazz El Lago Suena 2026" loading="lazy"></div><p>Historia · El Lago Suena 2026</p></a>
 <a class="logo-card" href="/producciones/"><div class="lg"><img src="/assets/site/juntos-lago-suene.png" alt="Juntos hacemos que el Lago suene" loading="lazy"></div><p>Juntos hacemos que el Lago suene</p></a>
 <a class="logo-card" href="/producciones/"><div class="lg"><img src="/assets/site/speakeasy.png" alt="Lakeside Speakeasy" loading="lazy"></div><p>Lakeside Speakeasy</p></a>
</div></section>
"""
    body = ('' + body)
    body = prog_art(body)
    return page("Encuentro Internacional de Músicos de Jazz 2027", "encuentro", body, image="/assets/site/og-encuentro-es.jpg", extra=PZ_CSS+TICKET_CSS+TEAM_BIO_CSS, desc="Cuatro noches de jazz en Ajijic, Jalisco, del 19 al 22 de enero de 2027.", jsonld={"@context":"https://schema.org","@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/","address":{"@type":"PostalAddress","addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"},"email":"rezzonante@gmail.com"})

def home_en():
    body = f"""
<section class="hero" aria-labelledby="t-home"><div class="wrap hero-grid">
 <div class="hero-copy">
  <p class="kicker">Ajijic · Jalisco · January 19 – 22, 2027</p>
  <h1 id="t-home" style="margin-top:14px">International Jazz Musicians Meeting</h1>
  <p style="margin-top:18px">Four nights of jazz by Lake Chapala: a master class, three concerts and one week of live music.</p>
  <div style="margin-top:26px"><a class="btn" href="#programa">See the program →</a> <a class="btn ghost" href="/en/producciones/" style="margin-left:0">Productions</a></div>
 </div>
 <div class="hero-img hero-scene">{scene("encuentro")}</div>
</div></section>
<div class="marquee"><div><a href="/en/master-class-2027/">Master Class</a> <span>✦</span> <a href="/en/musica-viva-2027/">Música Viva</a> <span>✦</span> <a href="/en/sunset-set-2027/">The Sunset Set</a> <span>✦</span> <a href="/en/sebastian-dominguez-2027/">Sebastián Domínguez Quartet</a> <span>✦</span> Recording Session <span>✦</span></div></div>
<section id="quienes" class="wrap rv" style="padding-top:clamp(40px,6vw,70px);padding-bottom:10px"><p class="kicker">Lineup</p><h2>Who plays</h2>
<div class="team">
 <figure><img src="/assets/photos/gilberto-rios.jpg" alt="Gilberto Ríos playing the double bass" loading="lazy" width="800" height="533"><figcaption><b>Gilberto Ríos</b><span>Double bass and electric bass</span></figcaption></figure>
 <figure><img src="/assets/photos/pablo-loaiza.jpg" alt="Pablo Loaiza on drums" loading="lazy" width="800" height="533"><figcaption><b>Pablo Loaiza</b><span>Drums</span></figcaption></figure>
 <figure><img src="/assets/photos/sebastian-dominguez.jpg" alt="Sebastián Domínguez with his guitar" loading="lazy" width="800" height="622"><figcaption><b>Sebastián Domínguez</b><span>Guitar</span></figcaption></figure>
 <figure><img src="/assets/photos/eleazar-soto.jpg" alt="Eleazar Soto with his saxophone" loading="lazy" width="800" height="800"><figcaption><b>Eleazar Soto</b><span>Saxophone</span></figcaption></figure>
</div></section>
<section id="programa" class="wrap rv" style="padding-top:clamp(48px,7vw,90px);padding-bottom:20px"><p class="kicker">Program</p><h2>Four days</h2>
<div class="tline">
 <a class="prog-link" href="/en/master-class-2027/"><div><b>Tuesday, January 19Master Class «Armonía Modal» with Sebastián Domínguez · 4:00–6:00 pm · free entry</div><span class="prog-go">View event →</span></a>
 <a class="prog-link" href="/en/musica-viva-2027/"><div><b>Wednesday, January 20Música Viva · 6:00 pm · La Puerta Azul</div><span class="prog-go">View event →</span></a>
 <a class="prog-link" href="/en/sunset-set-2027/"><div><b>Thursday, January 21The Sunset Set · dinner 5:00 pm · concert 6:00 pm · Letra CH, San Juan Cosalá</div><span class="prog-go">View event →</span></a>
 <a class="prog-link" href="/en/sebastian-dominguez-2027/"><div><b>Friday, January 22Sebastián Domínguez Quartet · dinner 4:30 pm · concert 5:30 pm · 4to Sentido</div><span class="prog-go">View event →</span></a>
</div></section>
{tickets_html("en")}
<section class="wrap rv" style="padding-top:30px;padding-bottom:60px"><p class="kicker">Partners and projects</p><h2>Who supports us</h2>
<div class="logos">
 <a class="logo-card" href="/en/producciones/"><div class="lg"><img src="/assets/site/ciclo-jazz-2026.png" alt="International Jazz Cycle El Lago Suena 2026" loading="lazy"></div><p>History · El Lago Suena 2026</p></a>
 <a class="logo-card" href="/en/producciones/"><div class="lg"><img src="/assets/site/juntos-lago-suene.png" alt="Together we make the lake sound" loading="lazy"></div><p>Together we make the lake sound</p></a>
 <a class="logo-card" href="/en/producciones/"><div class="lg"><img src="/assets/site/speakeasy.png" alt="Lakeside Speakeasy" loading="lazy"></div><p>Lakeside Speakeasy</p></a>
</div></section>
"""
    body = ('' + body)
    body = prog_art(body)
    return page("International Jazz Musicians Meeting 2027", "encuentro", body, image="/assets/site/og-encuentro-en.jpg", extra=PZ_CSS+TICKET_CSS+TEAM_BIO_CSS,
                desc="Four nights of jazz in Ajijic, Jalisco, January 19 to 22, 2027.", lang="en", cur="/",
                jsonld={"@context":"https://schema.org","@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/en/","address":{"@type":"PostalAddress","addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"},"email":"rezzonante@gmail.com"})

def soldout_page(text, slug, lang):
    if slug not in SOLD_OUT:
        return text
    if lang == "es":
        head = "Agotado · Lista de espera"
        intro = "Este concierto ya está agotado. Anótate en la lista de espera y te avisamos por WhatsApp si se libera un lugar."
        label = "Lista de espera"
    else:
        head = "Sold out · Waitlist"
        intro = "This concert is sold out. Join the waitlist and we will message you on WhatsApp if a spot opens up."
        label = "Join the waitlist"
    block = (f'<div class="bp-step" id="paso-1"><span class="bp-num">1</span><h2>{head}</h2></div>'
             f'<p class="bp-desc">{intro}</p>' + reg_form_html(slug, lang, people=True, waitlist=True) + '\n <hr>\n ')
    text = re.sub(r'<div class="bp-step" id="paso-1">.*?(?=<div class="bp-foot">)', lambda m: block, text, flags=re.S)
    text = text.replace('>Comprar boletos</a>', f'>{label}</a>').replace('>Confirm my spot</a>', f'>{label}</a>').replace('>Buy tickets</a>', f'>{label}</a>')
    return text

ARTIST_BIO = {
 "sebastian-dominguez-2027": {
  "es": dict(name="Sebastián Domínguez", role="Guitarra",
    intro="Guitarrista de jazz y compositor de la Ciudad de México, formado en Barcelona. Esta noche trae su experiencia internacional a 4to Sentido.",
    items=["Estudió guitarra de jazz en la ESMUC, en Barcelona.",
           "Ha tocado en Barcelona, Madrid, São Paulo y Panamá, y en JazzMx 2025."]),
  "en": dict(name="Sebastián Domínguez", role="Guitar",
    intro="Jazz guitarist and composer from Mexico City, trained in Barcelona. Tonight he brings his international experience to 4to Sentido.",
    items=["Studied jazz guitar at ESMUC in Barcelona.",
           "Has played in Barcelona, Madrid, São Paulo and Panama, and at JazzMx 2025."]),
 },
 "musica-viva-2027": {
  "es": dict(name="Pablo Loaiza", role="Batería",
    intro="Baterista, compositor y docente costarricense, radicado en la Ciudad de México.",
    items=["Lidera el Pablo Loaiza Trío y Cuarteto."]),
  "en": dict(name="Pablo Loaiza", role="Drums",
    intro="Drummer, composer and educator from Costa Rica, based in Mexico City.",
    items=["Leads the Pablo Loaiza Trio and Quartet."]),
 }
}

EXTRA_BIO = {
 ("musica-viva-2027", "es2"): [dict(name="Gilberto Ríos", role="Contrabajo y bajo eléctrico",
    intro="Bajista y compositor de la Ribera de Chapala, activo en jazz, jazz flamenco y fusión.",
    items=["Publicó el álbum El Paisajista, grabado en Loft Studio, Ajijic."])],
 ("musica-viva-2027", "es"): [dict(name="Eleazar Soto", role="Saxofón · compositor",
    intro="Saxofonista, compositor y productor en la Ribera de Chapala desde 2014.",
    items=["Desde 2017 impulsa Rezzonante Producciones, incluido El Lago Suena."])],
 ("musica-viva-2027", "en2"): [dict(name="Gilberto Ríos", role="Double bass and electric bass",
    intro="Bassist and composer from the Chapala Lakeshore, working in jazz, flamenco jazz and fusion.",
    items=["Released the album El Paisajista, recorded at Loft Studio in Ajijic."])],
 ("musica-viva-2027", "en"): [dict(name="Eleazar Soto", role="Saxophone · composer",
    intro="Saxophonist, composer and producer on the Chapala Lakeshore since 2014.",
    items=["Since 2017 he has driven Rezzonante Producciones, including El Lago Suena."])],

}

def artist_block(slug, lang):
    bios = []
    if slug == "musica-viva-2027":
        bios.append(ARTIST_BIO["sebastian-dominguez-2027"][lang])
    b = ARTIST_BIO.get(slug, {}).get(lang)
    if b:
        bios.append(b)
    bios += EXTRA_BIO.get((slug, lang + "2"), []) + EXTRA_BIO.get((slug, lang), [])
    if not bios:
        return ""
    title = "Semblanzas y trayectoria" if (lang == "es" and len(bios) > 1) else ("Semblanza y trayectoria" if lang == "es" else ("Biographies and career" if len(bios) > 1 else "Biography and career"))
    parts = []
    for bio in bios:
        lis = "".join(f"<li>{html.escape(i)}</li>" for i in bio["items"])
        parts.append(f'<div class="bio-item" style="margin:0 0 30px;padding:0 0 26px;border-bottom:1px solid rgba(255,255,255,.18)"><h3>{html.escape(bio["name"])} · {html.escape(bio["role"])}</h3><p>{html.escape(bio["intro"])}</p><ul>{lis}</ul></div>')
    return f'<section class="bp-artist"><h2>{title}</h2>' + "".join(parts) + '</section>\n'

TEAM_BIO_CSS = ".team figcaption .bio{font-size:14px;line-height:1.55;letter-spacing:0;text-transform:none;opacity:.85;margin:8px 0 0;font-family:inherit}#quienes{position:relative;z-index:3;background:var(--bg);box-shadow:0 0 0 100vmax var(--bg);clip-path:inset(0 -100vmax)}#programa{position:relative}.prog-art{position:absolute;right:-48px;top:50%;transform:translateY(-18%);width:40%;z-index:0;opacity:.9}.prog-art .scene-box{width:100%}#programa>*:not(.prog-art){position:relative;z-index:1}#programa .tline{max-width:54%}#programa .prog-link{max-width:100%;padding-bottom:40px}#programa .prog-link div{padding:0 0 4px 10px}#programa .prog-go{display:block;margin:0;padding-left:10px}.logos .logo-card .lg{height:130px;display:flex;align-items:center;justify-content:center;padding:0 16px}.logos .logo-card .lg img{max-width:82%;max-height:100px;width:auto;height:auto;object-fit:contain}.logos .logo-card .lg img{filter:brightness(0)}.ticket{display:flex;flex-direction:column}.ticket figcaption{flex:1;display:flex;flex-direction:column;align-items:center}.ticket figcaption b{height:2.6em;display:flex;align-items:center;justify-content:center}.ticket figcaption .btn{margin-top:auto}@media (max-width:900px){#programa .tline{max-width:100%}.prog-art{opacity:.22;width:70%;right:-30%;top:auto;bottom:0;transform:none}}"

SYNOPSIS = {
 "master-class-2027": {"es": "Una clase abierta para músicos y estudiantes de la Ribera de Chapala sobre cómo construir un pensamiento libre en la composición y la interpretación.",
                        "en": "An open class for musicians and music students from the Chapala Lakeshore on how to build free thinking in composition and performance."},
 "musica-viva-2027": {"es": "Concierto de música original con Sebastián Domínguez (guitarra), Pablo Loaiza (batería), Gilberto Ríos (contrabajo y bajo eléctrico) y Eleazar Soto (saxofón). En La Puerta Azul, en Ajijic, escucharás melodías que nacen de nuestra comunidad, con la libertad creativa de la improvisación.",
                       "en": "A concert of original music with Sebastián Domínguez (guitar), Pablo Loaiza (drums), Gilberto Ríos (double bass and electric bass) and Eleazar Soto (saxophone). At La Puerta Azul in Ajijic, you will hear melodies born in our community, shaped by the creative freedom of improvisation."},
 "sunset-set-2027": {"es": "Concierto de jazz al atardecer en Letra CH, San Juan Cosalá, frente al Lago de Chapala, con Eleazar Soto (saxofón), Sebastián Domínguez (guitarra), Pablo Loaiza (batería) y Gilberto Ríos (contrabajo y bajo eléctrico): swing, baladas y cena concierto. Una noche para quedarse hasta el final.",
                       "en": "A jazz concert at sunset at Letra CH in San Juan Cosalá, facing Lake Chapala, with Eleazar Soto (saxophone), Sebastián Domínguez (guitar), Pablo Loaiza (drums) and Gilberto Ríos (double bass and electric bass): swing, ballads and dinner concert. A night to stay for until the end."},
 "sebastian-dominguez-2027": {"es": "Cuarteto de jazz con Sebastián Domínguez (guitarra), Pablo Loaiza (batería), Gilberto Ríos (contrabajo y bajo eléctrico) y Eleazar Soto (saxofón). Arreglos vibrantes y momentos de sorpresa, con cena y concierto en 4to Sentido, en San Antonio Tlayacapan.",
                       "en": "A jazz quartet with Sebastián Domínguez (guitar), Pablo Loaiza (drums), Gilberto Ríos (double bass and electric bass) and Eleazar Soto (saxophone). Vibrant arrangements and surprises, with dinner and concert at 4to Sentido in San Antonio Tlayacapan."},
}

def synopsis_block(slug, lang):
    t = SYNOPSIS.get(slug, {}).get(lang)
    if not t:
        return ""
    title = "Sinopsis" if lang == "es" else "Synopsis"
    return f'<section class="bp-sin"><h2>{title}</h2><p>{html.escape(t)}</p></section>\n'

HOME_INTRO = {
    ("Sebastián Domínguez", "es"): "Guitarrista, compositor y docente de la Ciudad de México, con una obra que se centra en la armonía modal. Ha liderado los proyectos Retornos y Síntesis, y es autor del Libro de Armonía Modal. Su trayectoria se desarrolla en México y en el extranjero, comparte escenario con músicos de distintos países y participa en el álbum El Instante Azul junto a sus compañeros de banda.",
    ("Sebastián Domínguez", "en"): "Guitarist, composer and educator from Mexico City, with a body of work deeply centered on modal harmony. He has led the projects Retornos and Síntesis, and he is the author of the Libro de Armonía Modal. His international career path takes him to stages in several countries and at major festivals, and he appears on the album El Instante Azul alongside his fellow musicians on tour and in the studio.",
    ("Pablo Loaiza", "es"): "Baterista, compositor y docente costarricense, radicado en la Ciudad de México. Lidera el Pablo Loaiza Trío y Cuarteto, y forma parte de Los Pablos. Publicó Unicornios Violeta, grabado en Animalito Récords con músicos como Emilio Reyna, Aarón Cruz y Todd Clouser. Su música mezcla ritmo, melodía e improvisación en México y Costa Rica. Participa en el álbum El Instante Azul.",
    ("Pablo Loaiza", "en"): "Drummer, composer and educator from Costa Rica, based in Mexico City. He leads the Pablo Loaiza Trio and Quartet and belongs to Los Pablos. He has released the album Unicornios Violeta, recorded at Animalito Récords with musicians such as Emilio Reyna, Aarón Cruz and Todd Clouser. His music blends rhythm, melody and improvisation in Mexico and Costa Rica. He also appears on the album El Instante Azul.",
    ("Eleazar Soto", "es"): "Saxofonista, compositor y productor. Por más de ocho años ha producido conciertos, encuentros y festivales en la Ribera de Chapala, con artistas de 16 países. Ha participado en la grabación de cuatro producciones con composiciones propias, y su trabajo une la creación musical con la producción cultural de la Ribera de Chapala. Participa en el álbum colectivo El Instante Azul.",
    ("Eleazar Soto", "en"): "Saxophonist, composer and producer. For over eight years he has produced concerts, gatherings and festivals on the Chapala Lakeshore, with artists from 16 countries across the world. He has taken part in recording 4 full productions with his own compositions, and his work joins musical creation with the cultural life of the Chapala Lakeshore. He also appears on the collective album El Instante Azul.",
    ("Gilberto Ríos", "es"): "Bajista, contrabajista y compositor de la Ribera de Chapala, con trabajo en jazz, jazz flamenco y fusión. Compone y produce su propia música: publicó el álbum El Paisajista, grabado en Loft Studio, Ajijic, con Tzintzuni Varela, Eleazar Soto, Christian Jiménez y Guillermo Núñez. Lidera el Gil Rios 4tet, con temas como «Dista un pensamiento», y participa en El Instante Azul.",
    ("Gilberto Ríos", "en"): "Bassist, double bassist and composer from the Chapala Lakeshore, working in jazz, flamenco jazz and fusion. He composes and produces his own music: he released the album El Paisajista, recorded at Loft Studio in Ajijic with Tzintzuni Varela, Eleazar Soto, Christian Jiménez and Guillermo Núñez. He leads the Gil Rios 4tet, with tracks such as “Dista un pensamiento,” and appears on El Instante Azul.",
}

def prog_art(body):
    body = re.sub(r'<section class="wrap rv" aria-label="Cifras">.*?</section>\n?', '', body, flags=re.S)
    m = re.search(r'<section id="programa"[^>]*>', body)
    if m:
        body = body[:m.end()] + '<div class="prog-art hero-scene" aria-hidden="true">' + scene("encuentro") + '</div>' + body[m.end():]
    return body


def _intro_for(name, lang):
    if (name, lang) in HOME_INTRO:
        return HOME_INTRO[(name, lang)]
    pairs = []
    pairs += [ARTIST_BIO.get("sebastian-dominguez-2027", {}).get(lang)]
    pairs += EXTRA_BIO.get(("musica-viva-2027", lang), []) + EXTRA_BIO.get(("musica-viva-2027", lang + "2"), [])
    pairs += ARTIST_BIO.get("musica-viva-2027", {}).get(lang) and [ARTIST_BIO["musica-viva-2027"][lang]] or []
    for b in pairs:
        if b and b["name"] == name:
            return b["intro"]
    return ""

ALLIES_CARDS = {
 "es": [
  ("/assets/kit/puerta_azul_azul_completo.png", "La Puerta Azul", "Sede · Música Viva y Master Class"),
  ("/assets/kit/letra_ch_color.png", "Letra CH", "Sede · The Sunset Set, San Juan Cosalá"),
  ("/assets/kit/sebastian/logo_4to_Sentido_lila.png", "4to Sentido", "Sede · Sebastián Domínguez Quartet"),
  ("/assets/kit/sonido_ideal.png", "Sonido ideal", "Sonido para el Encuentro"),
  ("/assets/kit/lakeside_news_azul.png", "Lakeside NEWS", "Patrocinador"),
  ("/assets/site/ciclo-jazz-2026.png", "Ciclo Internacional de Jazz El Lago Suena 2026", "Historia · El Lago Suena 2026"),
  ("/assets/site/juntos-lago-suene.png", "Juntos hacemos que el Lago suene", "Juntos hacemos que el Lago suene"),
  ("/assets/site/speakeasy.png", "Lakeside Speakeasy", "Lakeside Speakeasy"),
 ],
}
ALLIES_CARDS["en"] = [
  ("/assets/kit/puerta_azul_azul_completo.png", "La Puerta Azul", "Venue · Música Viva and Master Class"),
  ("/assets/kit/letra_ch_color.png", "Letra CH", "Venue · The Sunset Set, San Juan Cosalá"),
  ("/assets/kit/sebastian/logo_4to_Sentido_lila.png", "4to Sentido", "Venue · Sebastián Domínguez Quartet"),
  ("/assets/kit/sonido_ideal.png", "Sonido ideal", "Sound for the Encounter"),
  ("/assets/kit/lakeside_news_azul.png", "Lakeside NEWS", "Sponsor"),
  ("/assets/site/ciclo-jazz-2026.png", "International Jazz Cycle El Lago Suena 2026", "History · El Lago Suena 2026"),
  ("/assets/site/juntos-lago-suene.png", "Juntos hacemos que el Lago suene", "Juntos hacemos que el Lago suene"),
  ("/assets/site/speakeasy.png", "Lakeside Speakeasy", "Lakeside Speakeasy"),
]

def allies_html(lang):
    cards = []
    for src, name, label in ALLIES_CARDS[lang]:
        if src:
            lg = f'<img src="{src}" alt="{html.escape(name)}" loading="lazy">'
        else:
            lg = f'<span style="font-family:Georgia,serif;font-size:26px;line-height:1.1">{html.escape(name)}</span>'
        cards.append(f'<div class="logo-card"><div class="lg">{lg}</div><p>{html.escape(label)}</p></div>')
    return '<div class="logos">' + "".join(cards) + '</div>'

def replace_allies(text, lang):
    kicker = "Aliados y proyectos" if lang == "es" else "Partners and projects"
    pat = re.compile(r'(<p class="kicker">' + kicker + r'</p><h2>[^<]*</h2>\n)<div class="logos">.*?</div></section>', re.S)
    new, k = pat.subn(lambda m: m.group(1) + allies_html(lang) + '</section>', text, count=1)
    assert k == 1, kicker
    return new

def buy_allies(slug, lang):
    org = {"musica-viva-2027": 0, "master-class-2027": 0, "sunset-set-2027": 1, "sebastian-dominguez-2027": 2}[slug]
    sede = ALLIES_CARDS[lang][org]
    lab = ("Sede: " if lang == "es" else "Venue: ") + sede[1]
    imgstyle = ' style="max-width:150px"' if slug == "sunset-set-2027" else ''
    src = "/assets/kit/letra_ch_claro.png" if slug == "sunset-set-2027" else sede[0]   # versión clara sobre fondo verde
    venue = f'<div class="logos" style="margin-top:18px"><div class="logo-card"><div class="lg"><img src="{src}" alt="{html.escape(sede[1])}" loading="lazy"{imgstyle}></div><p>{html.escape(lab)}</p></div></div>'
    return venue

TEAM_ORDER = ["Sebastián Domínguez", "Pablo Loaiza", "Gilberto Ríos", "Eleazar Soto"]

def reorder_team(text):
    m = re.search(r'(<div class="team"[^>]*>)(.*?)(</div>)', text, re.S)
    if not m:
        return text
    figs = re.findall(r'<figure>.*?</figure>', m.group(2), re.S)
    def key(f):
        for i, name in enumerate(TEAM_ORDER):
            if f"<b>{name}</b>" in f:
                return i
        return len(TEAM_ORDER)
    figs.sort(key=key)
    return text[:m.start(2)] + "".join(figs) + text[m.end(2):]

def home_bios(text, lang):
    for name in ["Sebastián Domínguez", "Pablo Loaiza", "Eleazar Soto", "Gilberto Ríos"]:
        intro = _intro_for(name, lang)
        if not intro:
            continue
        pat = re.compile(r'(<figure><img [^>]*>)<figcaption><b>' + re.escape(name) + r'</b><span>([^<]*)</span></figcaption>')
        text = pat.sub(lambda m: m.group(1) + f'<figcaption><b>{name}</b><span>{m.group(2)}</span><p class="bio">{html.escape(intro)}</p></figcaption>', text)
    return text


def finish_page(text, slug, lang):
    if slug in ("sunset-set-2027", "sebastian-dominguez-2027", "musica-viva-2027", "master-class-2027"):
        # Páginas de compra: sin menú ni enlaces que desvíen; el logo lleva a la página principal y se conserva el cambio de idioma
        text = re.sub(r'<nav>.*?</nav>', '', text, count=1, flags=re.S)
        text = re.sub(r' · <a href="/(en/)?aviso-de-privacidad/">[^<]*</a>', '', text)
        home = "/" if lang == "es" else "/en/"
        text = re.sub(r'<a class="brand" href="[^"]*">(.*?)</a>', lambda m: f'<a class="brand" href="{home}">{m.group(1)}</a>', text, count=1)
        text = re.sub(r'<a class="bp-back" href="[^"]*">[^<]*</a>', '', text)
    if slug == "master-class-2027":
        text = re.sub(r'<p class="bp-help">(Compra solo en rezzonante\.com|Buy only at rezzonante\.com)[^<]*</p>\n?', '', text)
    text = soldout_page(text, slug, lang)
    sb = synopsis_block(slug, lang)
    vb = ""
    if slug == "sebastian-dominguez-2027":
        vb = f'<section class="bp-sin"><p class="kicker">{"El lugar" if lang == "es" else "The venue"}</p><p>{html.escape(VENUE_BLOCK[lang])}</p></section>'
    below = (sb or "") + vb
    if '<main class="bp">' in text:
        # logos en negro solo en páginas claras; en las oscuras (Sunset, 4to Sentido) se ven en su color claro
        logo_css = 'filter:brightness(0)' if slug in ("musica-viva-2027", "master-class-2027") else 'filter:none'
        text = text.replace('<main class="bp">', '<style>.logos .logo-card .lg img{' + logo_css + '}</style><main class="bp">', 1)
    if slug == "musica-viva-2027" and '<main class="bp">' in text:
        if lang == "es": text = text.replace('<p class="bp-eyebrow">La Puerta Azul · 4º Encuentro · Ajijic 2027</p>', '<p class="bp-eyebrow" style="font-size:17px;font-weight:700;letter-spacing:.06em;text-transform:uppercase">Concierto · La Puerta Azul · 4º Encuentro · Ajijic 2027</p>', 1)
        if lang == "en":
            text = text.replace('<p class="bp-eyebrow">La Puerta Azul · 4th Encounter · Ajijic 2027</p>', '<p class="bp-eyebrow" style="font-size:17px;font-weight:700;letter-spacing:.06em;text-transform:uppercase">Concert · La Puerta Azul · 4th Encounter · Ajijic 2027</p>', 1)
            text = text.replace('<h1>Música Viva<br>', '<h1>Concert: Música Viva<br><span style="display:block;font-size:.5em;line-height:1.3;margin-top:12px;opacity:.85">', 1)
        else:
            text = text.replace('<h1>Música Viva<br>', '<h1>Concierto Música Viva<br><span style="display:block;font-size:.5em;line-height:1.3;margin-top:12px;opacity:.85">', 1)
        text = text.replace('Eleazar Soto</h1>', 'Eleazar Soto</span></h1>', 1)
    if slug == "sebastian-dominguez-2027" and '<main class="bp">' in text:
        text = text.replace('<main class="bp">', TABLE_CSS + '<style>.bp .bp-desc{font-size:20px;line-height:1.65}.bp .bp-row span{font-size:17px}.bp .bp-help,.bp .bp-hint{font-size:16px;opacity:1}.bp .bp-foot{font-size:15px;opacity:.95}.bp h2{font-size:28px}.bp .bp-field,.bp legend{font-size:17px}.bp .bp-price strong{font-size:44px}</style><main class="bp">', 1)
        text = text.replace('Elige tu platillo y tu mesa', 'Elige tu mesa').replace('Choose your dish and table', 'Choose your table')
        seal = ('<p class="lc-word" style="margin:0 0 20px;line-height:1;color:#E6CCFA">'
                '<span style="font-family:Georgia,serif;font-style:italic;font-size:clamp(44px,7vw,76px)">4to</span> '
                '<span style="font-family:Georgia,serif;font-weight:700;letter-spacing:.14em;font-size:clamp(34px,5vw,56px);color:#F3E8FB">SENTIDO</span>'
                '<span style="display:block;margin-top:8px;font-size:13px;letter-spacing:.3em;text-transform:uppercase;opacity:.85;color:#F3E8FB">' + ("Restaurant · San Antonio Tlayacapan" if lang == "es" else "Restaurant · San Antonio Tlayacapan") + '</span></p>')
        text = text.replace('<p class="bp-eyebrow">Música Viva · 4º Encuentro · Ajijic 2027</p>', seal + '<p class="bp-eyebrow">4º Encuentro · Ajijic 2027</p>', 1)
        text = text.replace('<p class="bp-eyebrow">Música Viva · 4th Encounter · Ajijic 2027</p>', seal + '<p class="bp-eyebrow">4th Encounter · Ajijic 2027</p>', 1)
        text = text.replace('<p class="bp-eyebrow">4to Sentido Restaurant · 4º Encuentro · Ajijic 2027</p>', seal + '<p class="bp-eyebrow">4º Encuentro · Ajijic 2027</p>', 1)
        text = text.replace('<p class="bp-eyebrow">4to Sentido Restaurant · 4th Encounter · Ajijic 2027</p>', seal + '<p class="bp-eyebrow">4th Encounter · Ajijic 2027</p>', 1)
    if slug == "sunset-set-2027":
        word = ('<p class="lc-word" style="margin:0 0 20px;line-height:1;color:#2FD3B5">'
                '<span style="font-family:Georgia,serif;font-style:italic;font-size:clamp(44px,7vw,76px)">letra</span> '
                '<span style="font-family:Georgia,serif;font-weight:700;letter-spacing:.14em;font-size:clamp(34px,5vw,56px);color:#F4F1E4">CH</span>'
                '<span style="display:block;margin-top:8px;font-size:13px;letter-spacing:.3em;text-transform:uppercase;opacity:.85;color:#F4F1E4">Cosalá · Jalisco</span></p>')
        text = text.replace('<p class="bp-eyebrow">', word + '<p class="bp-eyebrow">', 1)
        text = text.replace('<p class="bp-desc">', '<p class="bp-desc" style="font-size:18px">', 1)
    if '<div class="bp-foot">' in text:
        text = text.replace('<div class="bp-foot">', buy_allies(slug, lang) + '<div class="bp-foot">', 1)
    blk = artist_block(slug, lang)
    if below or blk:
        text = text.replace('<div class="bp-foot">', below + (blk or "") + '<div class="bp-foot">', 1)
    return text

PROD_CSS = """.ed-hero{padding:clamp(40px,7vw,80px) 0 20px}.ed-hero h1{font-size:clamp(34px,5vw,60px);line-height:1.05;max-width:18ch}
.ed-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0;margin:36px 0 10px;border-top:1px solid var(--line)}
.ed-stats>div{padding:22px 18px 4px 0}.ed-stats b{display:block;font-family:Georgia,serif;font-weight:400;font-size:clamp(34px,4.6vw,52px);line-height:1}
.ed-stats span{font-size:13px;letter-spacing:.12em;text-transform:uppercase;opacity:.8}
.ed-next{display:grid;grid-template-columns:auto 1fr auto;gap:22px;align-items:center;margin:34px 0;padding:24px 26px;border:1px solid var(--line);border-radius:18px;background:var(--bg)}
.ed-next .dt{font-family:Georgia,serif;font-size:44px;line-height:1}.ed-next h3{font-family:Georgia,serif;font-weight:400;font-size:22px;margin:0 0 6px}.ed-next p{margin:0;opacity:.85}
.ed-ledger{margin-top:20px}.ed-row{display:grid;grid-template-columns:minmax(160px,1fr) 2fr auto;gap:18px;padding:20px 0;border-top:1px solid var(--line);align-items:baseline}
.ed-row:last-child{border-bottom:1px solid var(--line)}.ed-row h3{font-family:Georgia,serif;font-weight:400;font-size:22px;margin:0}.ed-row .yrs{font-size:13px;letter-spacing:.08em;opacity:.75;margin-top:4px}
.ed-row p{margin:0;opacity:.88}.ed-row .n{font-family:Georgia,serif;font-size:32px;white-space:nowrap}
.ed-two{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:20px}.ed-card{padding:26px;border:1px solid var(--line);border-radius:18px;background:var(--bg)}
.ed-card h3{font-family:Georgia,serif;font-weight:400;font-size:24px;margin:0 0 10px}.ed-card ul{padding-left:18px;margin:12px 0 0}.ed-card li{margin:6px 0}
.ed-trio{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;margin-top:20px}.ed-trio .ed-card p{margin:0 0 14px;opacity:.9}
.ed-contact{margin-top:34px;padding:26px;border-radius:18px;background:var(--navbg,#252B80);color:#fff}.ed-contact a{color:#fff}
@media (max-width:760px){.ed-next{grid-template-columns:1fr}.ed-row{grid-template-columns:1fr}.ed-two{grid-template-columns:1fr}}
"""

def _ed_wa(lang):
    return "https://wa.me/523351221400"

PROD2_CSS = """
.pz{--pz-ink:#1A1814;--pz-gold:#F2A93B}
.pz-hero{position:relative;min-height:min(88vh,820px);display:flex;align-items:flex-end;color:#FAF8F2;overflow:hidden;background:#0F0E0C}
.pz-hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 40%;filter:saturate(1.05) contrast(1.05)}
.pz-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,14,12,.35) 0%,rgba(15,14,12,.45) 45%,rgba(15,14,12,.96) 100%)}
.pz-hero .wrap{position:relative;z-index:2;width:100%;padding-bottom:clamp(40px,7vw,80px)}
.pz-hero .kicker{color:var(--pz-gold)}
.pz-hero h1{font-size:clamp(54px,9vw,128px);line-height:.92;max-width:12ch;font-weight:800;margin:14px 0 20px;color:#FAF8F2}
.pz-hero p.lead{font-size:clamp(17px,1.9vw,21px);max-width:54ch;opacity:.95}
.pz-hero .btn{background:var(--acc);color:#0F0E0C}.pz-hero .btn.ghost{background:transparent;color:#FAF8F2;border-color:rgba(250,248,242,.7)}
.pz-ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.pz-stats{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--line)}
.pz-stats>div{padding:30px 20px 26px 0;border-right:1px solid var(--line)}.pz-stats>div:last-child{border-right:0}
.pz-stats b{display:block;font-family:"Bricolage Grotesque",sans-serif;font-weight:800;font-variation-settings:"wdth" 80;letter-spacing:-.03em;font-size:clamp(48px,6.4vw,84px);line-height:1;color:var(--acc)}
.pz-stats span{display:block;margin-top:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;opacity:.8}
.pz-sec{padding:clamp(56px,8vw,104px) 0 0}
.pz-sec>.wrap>h2{max-width:22ch}
.pz-intro{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,5vw,64px);align-items:end}
.pz-intro p{opacity:.9}
.pz-ed{display:grid;grid-template-columns:1.1fr 1fr;gap:0;border-radius:22px;overflow:hidden;background:var(--pz-ink);border:1px solid var(--line);color:#FAF8F2;margin-top:28px}
.pz-ed .ed-img{position:relative;min-height:340px;margin:0;border-radius:0;aspect-ratio:auto}.pz-ed .ed-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pz-ed .ed-txt{padding:clamp(28px,4vw,48px)}
.pz-ed .num{font-family:"Bricolage Grotesque",sans-serif;font-weight:800;font-variation-settings:"wdth" 75;letter-spacing:-.04em;font-size:clamp(84px,10vw,140px);line-height:.85;color:var(--pz-gold)}
.pz-ed h3{font-size:clamp(26px,3vw,36px);line-height:1.1;margin:8px 0 14px}
.pz-ed ul{list-style:none;margin:18px 0 26px;border-top:1px solid rgba(250,248,242,.25)}
.pz-ed li{display:grid;grid-template-columns:92px 1fr;gap:12px;padding:12px 0;border-bottom:1px solid rgba(250,248,242,.25);font-size:15px}
.pz-ed li b{letter-spacing:.12em;font-size:12px;text-transform:uppercase;color:var(--pz-gold);padding-top:3px}
.pz-ed li a{color:#FAF8F2}
.pz-ed .btn{background:var(--acc);color:#0F0E0C}
.pz-gal{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:clamp(120px,14vw,190px);gap:12px;margin-top:30px}
.pz-gal figure{position:relative;overflow:hidden;border-radius:14px;margin:0;background:#0F0E0C}
.pz-gal img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s ease}
.pz-gal figure:hover img{transform:scale(1.04)}
.pz-gal figcaption{position:absolute;left:0;right:0;bottom:0;padding:28px 16px 12px;font-size:13px;color:#FAF8F2;background:linear-gradient(transparent,rgba(15,14,12,.9))}
.pz-gal .g1{grid-column:span 4;grid-row:span 2}.pz-gal .g2{grid-column:span 2;grid-row:span 2}
.pz-gal .g6{grid-column:1/-1;grid-row:span 3}.pz-gal .g6 img{object-position:50% 70%}.pz-gal .g3{grid-column:span 2;grid-row:span 2}.pz-gal .g4{grid-column:span 2;grid-row:span 2}.pz-gal .g5{grid-column:span 2;grid-row:span 2}
.pz-fmt{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin-top:30px}
.pz-card{display:flex;flex-direction:column;gap:10px;padding:28px;border:1px solid var(--line);border-radius:18px;background:var(--card,#fff)}
.pz-card .tag{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--acc);font-weight:700}
.pz-card h3{font-size:28px;line-height:1}
.pz-card p{font-size:16px;opacity:.88;margin:0}
.pz-card .more{margin-top:auto;padding-top:8px;font-size:14px;font-weight:700;text-decoration:underline;text-underline-offset:4px}
.pz-card .logo{height:54px;width:auto;object-fit:contain;object-position:left;margin-bottom:6px;filter:invert(1)}
.pz-quote{margin:clamp(56px,8vw,104px) 0 0;padding:clamp(48px,7vw,96px) 0;background:var(--acc);color:#0F0E0C;text-align:center}
.pz-quote blockquote{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-size:clamp(40px,6.4vw,88px);line-height:1;max-width:18ch;margin:0 auto;letter-spacing:-.01em}
.pz-quote p{margin:18px auto 0;font-size:13px;letter-spacing:.18em;text-transform:uppercase;opacity:.8;max-width:none}
.pz-led .ed-row h3{font-size:22px}
.pz-build{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:30px}
.pz-build .pz-card{background:transparent}
.pz-tiers{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:30px}
.pz-tiers .pz-card ul{padding-left:18px;margin:6px 0 0;font-size:15px}.pz-tiers .pz-card li{margin:5px 0}
.pz-tiers .pz-card.hl{background:var(--acc);color:#0F0E0C;border-color:var(--acc)}.pz-tiers .pz-card.hl .tag{color:#0F0E0C}
.pz-allies{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.pz-allies span{border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:14px}
.pz-club{display:grid;grid-template-columns:1fr 1.1fr;gap:0;border-radius:22px;overflow:hidden;margin-top:30px;border:1px solid var(--line);background:var(--card,#fff)}
.pz-club .ci{position:relative;min-height:320px}.pz-club .ci img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pz-club .ct{padding:clamp(28px,4vw,48px)}
.pz-club ul{padding-left:18px;margin:12px 0 22px}.pz-club li{margin:6px 0}
.pz-end{margin:clamp(56px,8vw,104px) 0 60px;padding:clamp(34px,6vw,72px);border-radius:22px;background:var(--acc);color:#0F0E0C}
.pz-end h2{color:#0F0E0C;max-width:16ch}.pz-end h2::after{background:#0F0E0C}.pz-end a{color:#0F0E0C}.pz-end .btn{background:#0F0E0C;color:#F3ECDF}
@media (max-width:860px){.pz-stats{grid-template-columns:1fr 1fr}.pz-stats>div:nth-child(2){border-right:0}.pz-stats>div{padding-left:0}
.pz-intro,.pz-ed,.pz-club,.pz-tiers{grid-template-columns:1fr}.pz-ed .ed-img,.pz-club .ci{min-height:240px}
.pz-gal{grid-template-columns:1fr 1fr;grid-auto-rows:150px}.pz-gal .g1,.pz-gal .g6{grid-column:span 2}.pz-gal .g2,.pz-gal .g3,.pz-gal .g4,.pz-gal .g5{grid-column:span 1;grid-row:span 1}}
.pz-quote p{color:#0F0E0C}.pz-led .ed-row h3,.pz-led .ed-row .n{font-family:"Bricolage Grotesque",sans-serif;font-weight:700;font-variation-settings:"wdth" 82;letter-spacing:-.02em}.pz-led .ed-row .n{color:var(--acc);font-size:44px}
.pz .pz-gal{display:block;columns:3 300px;column-gap:14px;margin-top:30px}
.pz .pz-gal figure{break-inside:avoid;margin:0 0 14px;display:block;border-radius:14px;overflow:hidden;position:relative}
.pz .pz-gal img{width:100%;height:auto;display:block}
.pz-gal-k{margin-top:56px}
.pz-quote{position:relative;overflow:hidden;background:#0F0E0C url(/assets/producciones/atardecer-lago.webp) center 42%/cover no-repeat!important;color:#F3ECDF!important;padding:clamp(120px,16vw,220px) 0!important}
.pz-quote::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,14,12,.55),rgba(15,14,12,.35) 45%,rgba(15,14,12,.8))}
.pz-quote .wrap{position:relative}.pz-quote blockquote{color:#F3ECDF}.pz-quote p{color:#F2A93B!important}
@media (max-width:860px){.pz .pz-gal{columns:2 150px;column-gap:10px}.pz .pz-gal figure{margin-bottom:10px}.pz .pz-gal figcaption{display:none}}
"""

FONTS_FACE = """
@font-face{font-family:"Bricolage Grotesque";src:url(/assets/fonts/BricolageGrotesque.woff2) format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap}
@font-face{font-family:"Instrument Sans";src:url(/assets/fonts/InstrumentSans.woff2) format("woff2");font-weight:400 700;font-stretch:75% 100%;font-display:swap}
@font-face{font-family:"Instrument Serif";src:url(/assets/fonts/InstrumentSerif-Regular.woff2) format("woff2");font-style:normal;font-display:swap}
@font-face{font-family:"Instrument Serif";src:url(/assets/fonts/InstrumentSerif-Italic.woff2) format("woff2");font-style:italic;font-display:swap}
@font-face{font-family:"Fraunces";src:url(/assets/fonts/Fraunces.woff2) format("woff2");font-weight:100 900;font-style:normal;font-display:swap}
@font-face{font-family:"Fraunces";src:url(/assets/fonts/Fraunces-Italic.woff2) format("woff2");font-weight:100 900;font-style:italic;font-display:swap}
@font-face{font-family:"Figtree";src:url(/assets/fonts/Figtree.woff2) format("woff2");font-weight:300 900;font-display:swap}
"""

MEDIA_CSS = """
.pz-hero>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 45%}
.pz-vfeat{position:relative;margin-top:30px;border-radius:22px;overflow:hidden;background:#000;border:1px solid var(--line)}
.pz-vfeat video{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#000}
.pz-vfeat .cap{display:flex;justify-content:space-between;gap:16px;align-items:baseline;padding:18px 22px;background:var(--card)}
.pz-vfeat .cap b{font-family:"Bricolage Grotesque",sans-serif;font-weight:700;font-size:22px;letter-spacing:-.01em}
.pz-vfeat .cap span{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--acc)}
.pz-reels{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px}
.rz-v{position:relative;border-radius:18px;overflow:hidden;background:#000;aspect-ratio:4/5}
.rz-v video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.rz-v .tag{position:absolute;left:0;right:0;bottom:0;padding:40px 16px 14px;background:linear-gradient(transparent,rgba(15,14,12,.92));color:#F3ECDF;font-size:14px;line-height:1.35}
.rz-v .tag b{display:block;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#F2A93B;margin-bottom:4px}
.rz-snd{position:absolute;top:12px;right:12px;z-index:3;width:40px;height:40px;border-radius:50%;border:0;background:rgba(15,14,12,.65);color:#F3ECDF;font-size:17px;cursor:pointer;display:grid;place-items:center;backdrop-filter:blur(6px)}
.rz-snd:hover{background:rgba(242,169,59,.9);color:#0F0E0C}
@media (max-width:860px){.pz-reels{grid-template-columns:1fr 1fr}.pz-vfeat .cap{flex-direction:column}}
"""
VIDEO_JS = r'''<script>(function(){var vs=document.querySelectorAll("video[data-auto]");if(!("IntersectionObserver" in window)){vs.forEach(function(v){v.play&&v.play().catch(function(){})});return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){var p=v.play();p&&p.catch(function(){})}else if(!v.dataset.keep){v.pause()}})},{threshold:.35});vs.forEach(function(v){io.observe(v)});
document.querySelectorAll(".rz-snd").forEach(function(b){b.addEventListener("click",function(){var v=b.parentNode.querySelector("video");document.querySelectorAll(".rz-v video").forEach(function(o){if(o!==v){o.muted=true;var ob=o.parentNode.querySelector(".rz-snd");ob&&(ob.textContent="🔇")}});v.muted=!v.muted;v.dataset.keep=v.muted?"":"1";b.textContent=v.muted?"🔇":"🔊";b.setAttribute("aria-label",v.muted?b.dataset.on:b.dataset.off);if(!v.muted){v.currentTime=0;v.play()}})})})();</script>'''

PROD_TYPE = """
body{font-family:"Instrument Sans","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3,.pz h3{font-family:"Bricolage Grotesque","Helvetica Neue",Arial,sans-serif;font-style:normal;font-weight:700;font-variation-settings:"wdth" 82,"opsz" 60;letter-spacing:-.025em;line-height:.98}
h2{font-size:clamp(34px,5vw,64px)}
.js h2,.js h2.in{letter-spacing:-.025em}
.pz em,.pz .it{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.01em;color:var(--acc)}
.kicker{font-family:"Instrument Sans",sans-serif;font-weight:600;letter-spacing:.24em}
.nav{border-bottom:1px solid rgba(243,236,223,.12)}
.nav .brand img{height:30px;width:auto;filter:invert(1);display:block}
footer{border-top:1px solid rgba(243,236,223,.12);letter-spacing:.06em}
"""

EST_TYPE = """
body{font-family:"Figtree","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Fraunces",Georgia,serif;font-weight:500;font-variation-settings:"SOFT" 100,"WONK" 1,"opsz" 96;letter-spacing:-.02em;line-height:1}
h1{font-weight:600}
.js h2,.js h2.in{letter-spacing:-.02em}
.es h1 em,.es h2 em{font-style:italic;font-weight:400;color:var(--t)}
.kicker{font-family:"Figtree",sans-serif;font-weight:700;letter-spacing:.2em}
.nav{border-bottom:1.5px solid rgba(43,30,22,.16)}
.nav .brand img{height:30px;width:auto;display:block}
.nav nav a:hover{color:#C96A2B}
.lang-sw a{border-color:rgba(43,30,22,.35)}.lang-sw a.on{background:rgba(201,106,43,.15)}
footer{background:#2B1E16;color:#F6EEDF}footer a{color:#F6EEDF}
"""

def rebrand(text, kind, lang):
    es = lang == "es"
    b = "" if es else "/en"
    logo = {"prod": ("/assets/site/rz-producciones.png" if es else "/assets/site/rz-production.png", "Rezzonante Producciones" if es else "Rezzonante Production", f"{b}/producciones/"),
            "est": ("/assets/site/rz-estudio.png" if es else "/assets/site/rz-studio.png", "Rezzonante Estudio" if es else "Rezzonante Studio", f"{b}/estudio/")}[kind]
    text = re.sub(r'<a class="brand" href="[^"]*">.*?</a>', f'<a class="brand" href="{logo[2]}"><img src="{logo[0]}" alt="{logo[1]}"></a>', text, count=1, flags=re.S)
    links = (f'<a href="{b}/">' + ("Encuentro 2027" if es else "Encounter 2027") + '</a>'
             f'<a href="{b}/producciones/">' + ("Producciones" if es else "Productions") + '</a>'
             f'<a href="{b}/estudio/">' + ("Estudio" if es else "Studio") + '</a>'
             '<a href="#contacto">' + ("Contacto" if es else "Contact") + '</a>')
    text = re.sub(r'<nav>.*?</nav>', f'<nav>{links}</nav>', text, count=1, flags=re.S)
    if kind == "prod":
        top = "REZZONANTE PRODUCCIONES · RIBERA DE CHAPALA · DESDE 2017" if es else "REZZONANTE PRODUCCIONES · LAKE CHAPALA · SINCE 2017"
    else:
        top = "REZZONANTE ESTUDIO · CLASES Y TALLERES · AJIJIC, JALISCO" if es else "REZZONANTE STUDIO · LESSONS AND WORKSHOPS · AJIJIC, JALISCO"
    priv = "Aviso de privacidad" if es else "Privacy notice"
    ft = (f'<footer id="contacto">{top}<br><a href="https://wa.me/523351221400">WhatsApp +52 33 5122 1400</a> · rezzonante@gmail.com · '
          f'<a href="https://www.instagram.com/rezzonante">Instagram</a> · <a href="https://www.facebook.com/rezzonantemusic">Facebook</a> · <a href="{b}/aviso-de-privacidad/">{priv}</a></footer>')
    text = re.sub(r'<footer id="contacto">.*?</footer>', ft, text, count=1, flags=re.S)
    return text


def prod_body(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    P = "/assets/producciones/"
    base = "" if es else "/en"
    stats = [("139", L("conciertos desde 2017", "concerts since 2017")),
             ("16", L("países en el escenario", "countries on stage")),
             ("8", L("temporadas de El Lago Suena", "seasons of El Lago Suena")),
             ("250+", L("personas por función, 2018", "people per show, 2018"))]
    st = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in stats)
    prog = [
        (L("Mar 19", "Tue 19"), L("Master Class de armonía modal · Entrada libre", "Modal harmony Master Class · Free entry"), f"{base}/master-class-2027/"),
        (L("Mié 20", "Wed 20"), L("Música Viva · La Puerta Azul", "Música Viva · La Puerta Azul"), f"{base}/musica-viva-2027/"),
        (L("Jue 21", "Thu 21"), L("The Sunset Set · Cena y concierto, Letra CH", "The Sunset Set · Dinner and concert, Letra CH"), f"{base}/sunset-set-2027/"),
        (L("Vie 22", "Fri 22"), L("Sebastián Domínguez Quartet · Cena y concierto, 4to Sentido", "Sebastián Domínguez Quartet · Dinner and concert, 4to Sentido"), f"{base}/sebastian-dominguez-2027/"),
    ]
    pl = "".join(f'<li><b>{d}</b><a href="{u}">{t}</a></li>' for d, t, u in prog)
    gal = [
        ("banda-escenario.webp", L("Jazz bajo los árboles", "Jazz under the trees")),
        ("piano.webp", L("Nuevas voces", "New voices")),
        ("speakeasy-vol1.webp", "Speakeasy Vol. 1"),
        ("publico-arcos.webp", L("La Ribera escucha", "Lakeside listens")),
        ("sax-luz-verde.webp", "El Lago Suena"),
        ("festival-contrabajo.webp", L("El Lago Suena · 4º concierto", "El Lago Suena · 4th concert")),
        ("percusiones.webp", L("Percusiones, cuerdas y vientos", "Percussion, strings and winds")),
        ("contrabajo-espalda.webp", L("Desde el escenario", "From the stage")),
        ("speakeasy-vol2.webp", "Speakeasy Vol. 2 · Garden of Dreams"),
        ("aplauso-arcos.webp", L("Aplauso entre arcos", "Applause under the arches")),
        ("bateria-publico.webp", "El Lago Suena · Ajijic"),
        ("piano-publico.webp", L("Música de cerca", "Music up close")),
        ("publico-atardecer.webp", L("Cae la tarde", "Dusk")),
        ("publico.webp", L("La otra mitad del concierto", "The other half of the concert")),
        ("publico-jardin.webp", L("Tarde de jardín", "An afternoon in the garden")),
    ]
    def rv(src, poster, kicker, text):
        on = L("Escuchar con sonido", "Play with sound"); off = L("Silenciar", "Mute")
        return (f'<figure class="rz-v"><video src="/assets/video/{src}" poster="/assets/video/{poster}" muted loop playsinline preload="none" data-auto></video>'
                f'<button class="rz-snd" type="button" aria-label="{on}" data-on="{on}" data-off="{off}">🔇</button>'
                f'<figcaption class="tag"><b>{kicker}</b>{text}</figcaption></figure>')
    reels = "".join([
        rv("speakeasy-comunidad.mp4", "speakeasy-comunidad.jpg", "Lakeside Speakeasy", L("Una noche de Speakeasy", "A Speakeasy night")),
        rv("speakeasy-vol3.mp4", "speakeasy-vol3.jpg", "Speakeasy Vol. 3", L("Con Luis Shatter", "With Luis Shatter")),
        rv("lago-suena-vol5.mp4", "lago-suena-vol5.jpg", "El Lago Suena Vol. 5", "La Puerta Azul, Ajijic"),
        rv("instante-azul.mp4", "instante-azul.jpg", "El Instante Azul", L("Grabando el álbum colectivo", "Recording the collective album")),
    ])
    gl = "".join(f'<figure><img src="{P}{f}" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for f, t in gal)
    fmts = [
        ("/assets/site/ciclo-jazz-2026.png", L("Festival y ciclo · desde 2018", "Festival and cycle · since 2018"), "El Lago Suena",
         L("Jazz y música improvisada con artistas de otros países. Ocho temporadas con el Istituto Italiano di Cultura.",
           "Jazz and improvised music with artists from abroad. Eight seasons with the Istituto Italiano di Cultura."),
         None, None),
        (None, L("Encuentro anual · 4ª edición", "Annual encounter · 4th edition"), L("Encuentro Internacional de Músicos de Jazz", "International Jazz Musicians' Encounter"),
         L("Cuatro días de residencia: los músicos crean, enseñan y tocan por toda la Ribera.",
           "A four-day residency: musicians create, teach and play all around Lakeside."),
         L("Programa 2027", "2027 program"), f"{base}/"),
        ("/assets/site/speakeasy.png", L("Noches de comunidad · desde 2024", "Community nights · since 2024"), "Lakeside Speakeasy",
         L("Música, conversación y buena compañía. Seis volúmenes y contando.",
           "Music, conversation and good company. Six volumes and counting."),
         L("Avísame de la próxima", "Tell me about the next one"), "wa-speak"),
        (None, L("Formación", "Learning"), L("Master classes y talleres", "Master classes and workshops"),
         L("Cada artista invitado enseña lo que sabe a alumnos y músicos de la Ribera.",
           "Every guest artist teaches what they know to students and musicians from Lakeside."),
         L("Conoce el Estudio", "Visit the Studio"), f"{base}/estudio/"),
    ]
    def fcard(logo, tag, h, p, cta, href):
        lg = f'<img class="logo" src="{logo}" alt="{h}" loading="lazy">' if logo else ""
        if cta and href and href.startswith("wa-"):
            link = f'<a class="more {href}" href="https://wa.me/523351221400">{cta} →</a>'
        elif cta:
            link = f'<a class="more" href="{href}">{cta} →</a>'
        else:
            link = ""
        return f'<div class="pz-card">{lg}<span class="tag">{tag}</span><h3>{h}</h3><p>{p}</p>{link}</div>'
    fc = "".join(fcard(*f) for f in fmts)
    rows = [
        (L("Festivales y encuentros", "Festivals and encounters"), "2018–2026", "21"),
        (L("Ciclos internacionales", "International cycles"), "2018–2026", "16"),
        (L("Residencias de jazz", "Jazz residencies"), "2018–2022", "5"),
        (L("Conciertos", "Concerts"), "2017–2025", "45"),
        (L("Tablaos y flamenco", "Tablaos and flamenco"), "2019–2026", "36"),
        (L("Serie en línea", "Online series"), "2020", "10"),
        ("Lakeside Speakeasy", "2024–2026", "6"),
    ]
    rw = "".join(f'<div class="ed-row" style="grid-template-columns:1fr auto auto"><h3>{h}</h3><div class="yrs">{y}</div><span class="n">{n}</span></div>' for h, y, n in rows)
    build = [
        (L("Bandas de la Ribera", "Lakeside bands"), L("¿Tienes un grupo? Queremos escucharte. Buscamos bandas locales para abrir noches del Encuentro y de El Lago Suena.",
          "Got a band? We want to hear you. We're looking for local bands to open nights of the Encounter and El Lago Suena."), L("Enviar mi música", "Send my music")),
        (L("Jam y convivencia", "Jam and get-together"), L("Después del concierto se abre el escenario. Invitados y músicos locales tocan juntos; el público se queda.",
          "After the concert the stage opens. Guests and local musicians play together; the audience stays."), L("Quiero tocar en la jam", "I want to play at the jam")),
        (L("Música en tu espacio", "Music in your space"), L("Llevamos el jazz a tu café, galería, restaurante o jardín, con producción completa.",
          "We bring jazz to your café, gallery, restaurant or garden, fully produced."), L("Proponer mi espacio", "Propose my space")),
    ]
    bc = "".join(f'<div class="pz-card"><h3>{h}</h3><p>{p}</p><a class="more wa-collab" href="https://wa.me/523351221400">{c} →</a></div>' for h, p, c in build)
    tiers = [
        ("", L("Aliado de una noche", "One-night partner"), L("Acompaña un concierto.", "Support one concert."),
         [L("Tu marca en cartel y redes", "Your brand on poster and socials"), L("Mención en escena", "A mention on stage"), L("Boletos para tu equipo o clientes", "Tickets for your team or clients")]),
        ("hl", L("Aliado de temporada", "Season partner"), L("Crece con la Ribera todo el año.", "Grow with Lakeside all year."),
         [L("Presencia en toda la temporada", "Presence all season long"), L("Tu logo en el sitio y los boletos", "Your logo on the site and tickets"), L("Una noche o experiencia privada", "A private night or experience")]),
        ("", L("Aliado del Encuentro", "Encounter partner"), L("Cerca de los artistas.", "Close to the artists."),
         [L("Presentas una noche del Encuentro", "You present one night of the Encounter"), L("Encuentro con los músicos", "Meet the musicians"), L("Video del Encuentro", "Encounter video")]),
    ]
    tc = "".join(f'<div class="pz-card {k}"><span class="tag">{h}</span><p>{s}</p><ul>' + "".join(f"<li>{i}</li>" for i in it) + '</ul></div>' for k, h, s, it in tiers)
    allies = ["Istituto Italiano di Cultura", "Lakeside News", "La Puerta Azul", "Letra CH", "4to Sentido", "Garden of Dreams", "Mía's Boutique", "Sonido Ideal", "Queen Bucha", "Ajijic Cares", "Poco a Poco"]
    al = "".join(f"<span>{a}</span>" for a in allies)
    club_items = [L("Escucha y charla en torno a un disco", "Listening and talk around one album"),
                  L("Sesiones íntimas en vivo", "Intimate live sessions"),
                  L("Encuentros con los artistas", "Meet the artists"),
                  L("Primero en saber de cada concierto", "First to know about every concert")]
    ci = "".join(f"<li>{x}</li>" for x in club_items)
    return f"""
<div class="pz">
<section class="pz-hero">
 <video src="/assets/video/hero-speakeasy.mp4" poster="/assets/video/hero-speakeasy.jpg" autoplay muted loop playsinline preload="auto" aria-hidden="true"></video>
 <div class="wrap">
  <p class="kicker">{L('Ribera de Chapala · desde 2017', 'Lake Chapala · since 2017')}</p>
  <h1>{L('La música se vive <em>en comunidad.</em>', 'Music is meant to be <em>lived together.</em>')}</h1>
  <p class="lead">{L('Músicos de México y del mundo, frente a la gente de la Ribera.', 'Musicians from Mexico and the world, face to face with Lakeside.')}</p>
  <div class="pz-ctas"><a class="btn" href="#encuentro">{L('Ver el 4º Encuentro', 'See the 4th Encounter')} →</a><a class="btn ghost" href="#comunidad">{L('Súmate a la comunidad', 'Join the community')}</a></div>
 </div>
</section>
<div class="wrap"><div class="pz-stats">{st}</div></div>

<section class="pz-sec" id="encuentro"><div class="wrap">
 <div class="pz-intro">
  <div><p class="kicker">{L('Lo que viene', 'Coming up')}</p><h2>{L('Cuatro días de <em>música original.</em>', 'Four days of <em>original music.</em>')}</h2></div>
  <p>{L('Del 19 al 22 de enero de 2027. Cuatro músicos de Costa Rica y México crean y tocan en Ajijic. Cada noche, un lugar distinto.', 'January 19–22, 2027. Four musicians from Costa Rica and Mexico create and play in Ajijic. Each night, a different venue.')}</p>
 </div>
 <div class="pz-ed">
  <figure class="ed-img rz-v"><video src="/assets/video/encuentro-jazz-2025.mp4" poster="/assets/video/encuentro-jazz-2025.jpg" muted loop playsinline preload="none" data-auto></video>
   <button class="rz-snd" type="button" aria-label="{L('Escuchar con sonido', 'Play with sound')}" data-on="{L('Escuchar con sonido', 'Play with sound')}" data-off="{L('Silenciar', 'Mute')}">🔇</button>
   <figcaption class="tag"><b>{L('Así fue', 'Last edition')}</b>{L('Encuentro 2025', 'Encounter 2025')}</figcaption></figure>
  <div class="ed-txt">
   <div class="num">{L('4º', '4th')}</div>
   <h3>{L('Encuentro Internacional de Músicos de Jazz', "International Jazz Musicians' Encounter")}</h3>
   <p style="opacity:.9">Sebastián Domínguez · Pablo Loaiza · Gilberto Ríos · Eleazar Soto</p>
   <ul>{pl}</ul>
   <a class="btn" href="{base}/#programa">{L('Elige tu noche', 'Choose your night')} →</a>
  </div>
 </div>
</div></section>

<section class="pz-sec" id="videos"><div class="wrap">
 <p class="kicker">{L('Así se vive', 'How it feels')}</p>
 <h2>{L('Un concierto lo hacen <em>quienes tocan y quienes escuchan.</em>', 'A concert is made by <em>those who play and those who listen.</em>')}</h2>
 <figure class="pz-vfeat"><video src="/assets/video/ciclo-jazz-2026-recap.mp4" poster="/assets/video/ciclo-jazz-2026-recap.jpg" controls playsinline preload="none"></video>
  <figcaption class="cap"><b>El Lago Suena 2026</b><span>{L('Resumen del ciclo', 'Cycle recap')}</span></figcaption></figure>
 <div class="pz-reels">{reels}</div>
 <p class="kicker pz-gal-k">{L('Galería', 'Gallery')}</p>
 <div class="pz-gal">{gl}</div>
</div></section>

<section class="pz-sec"><div class="wrap">
 <p class="kicker">{L('Nuestras series', 'Our series')}</p>
 <h2>{L('Cuatro formas de <em>reunirnos.</em>', 'Four ways to <em>gather.</em>')}</h2>
 <div class="pz-fmt">{fc}</div>
</div></section>

<section class="pz-quote"><div class="wrap">
 <blockquote>{L('“Juntos hacemos que el Lago suene.”', '“Together we make the lake sound.”')}</blockquote>
 <p>Rezzonante Producciones</p>
</div></section>

<section class="pz-sec pz-led"><div class="wrap">
 <p class="kicker">{L('Nuestra historia', 'Our story')}</p>
 <h2>{L('De un concierto <em>a 139.</em>', 'From one concert <em>to 139.</em>')}</h2>
 <p>{L('2017: el primer concierto. 2018: el primer Festival Internacional de Jazz y Música Improvisada de Ajijic. Lo demás creció de ahí.', '2017: the first concert. 2018: the first International Jazz and Improvised Music Festival in Ajijic. Everything else grew from there.')}</p>
 <div class="ed-ledger">{rw}</div>
</div></section>

<section class="pz-sec"><div class="wrap">
 <p class="kicker">{L('Lo que estamos construyendo', "What we're building")}</p>
 <h2>{L('Más escenarios <em>para la Ribera.</em>', 'More stages <em>for Lakeside.</em>')}</h2>
 <div class="pz-build">{bc}</div>
</div></section>

<section class="pz-sec" id="aliados"><div class="wrap">
 <p class="kicker">{L('Aliados', 'Partners')}</p>
 <h2>{L('Ningún concierto se hace <em>solo.</em>', 'No concert happens <em>alone.</em>')}</h2>
 <p>{L('Cada noche la sostienen negocios, instituciones y causas de la Ribera. Hay lugar para ti.', 'Every night is backed by Lakeside businesses, institutions and causes. There is room for you.')}</p>
 <div class="pz-tiers">{tc}</div>
 <p style="margin-top:22px"><a class="btn wa-collab" href="https://wa.me/523351221400">{L('Quiero ser aliado', 'I want to be a partner')} →</a></p>
 <p class="kicker" style="margin-top:44px">{L('Han caminado con nosotros', 'They have walked with us')}</p>
 <div class="pz-allies">{al}</div>
</div></section>

<section class="pz-sec" id="comunidad"><div class="wrap">
 <div class="pz-club">
  <div class="ci"><img src="{P}publico-aplausos.webp" alt="{L('Público aplaudiendo en un concierto', 'Audience applauding at a concert')}" loading="lazy" style="object-position:50% 40%"></div>
  <div class="ct">
   <p class="kicker">Ajijic Jazz Club</p>
   <h2 style="font-size:clamp(28px,3.6vw,44px)">{L('El jazz se <em>vive</em>, no solo se escucha.', 'Jazz is meant to be <em>lived</em>, not just heard.')}</h2>
   <p>{L('Nuestro grupo de WhatsApp, para quienes quieren la música cerca.', 'Our WhatsApp group, for everyone who wants music close.')}</p>
   <ul>{ci}</ul>
   <a class="btn wa-general" href="https://wa.me/523351221400">{L('Unirme a la comunidad', 'Join the community')} →</a>
  </div>
 </div>
</div></section>

<div class="wrap"><section class="pz-end">
 <h2>{L('Hagamos que el Lago suene, juntos.', "Let's make the lake sound, together.")}</h2>
 <p>{L('Boletos, alianzas o una idea para tu espacio: escríbenos.', 'Tickets, partnerships or an idea for your space: write to us.')}</p>
 <div class="pz-ctas"><a class="btn wa-general" href="https://wa.me/523351221400">WhatsApp +52 33 5122 1400</a><a href="mailto:rezzonante@gmail.com" style="align-self:center">rezzonante@gmail.com</a></div>
</section></div>
</div>""" + VIDEO_JS

def prod_page(lang):
    es = lang == "es"
    title = "Producciones · Rezzonante" if es else "Productions · Rezzonante"
    desc = ("Conciertos, festivales y encuentros de jazz en la Ribera de Chapala desde 2017: El Lago Suena, Lakeside Speakeasy y el Encuentro Internacional de Músicos de Jazz." if es
            else "Jazz concerts, festivals and gatherings at Lake Chapala since 2017: El Lago Suena, Lakeside Speakeasy and the International Jazz Musicians' Encounter.")
    return rebrand(page(title, "producciones", prod_body(lang), extra=FONTS_FACE + PROD_CSS + PROD2_CSS + MEDIA_CSS + PROD_TYPE, desc=desc, image="/assets/producciones/bateria-publico.webp", lang=lang, cur=("/producciones/" if es else "/en/producciones/")), "prod", lang)

EST_CSS = """
.es{--t:#C96A2B;--tq:#0E9594;--cr:#F6EEDF;--dk:#2B1E16;--acc:#C96A2B;--line:rgba(43,30,22,.18)}
body:has(.es){background:#F6EEDF}
.es{color:var(--dk)}
.es .kicker{color:var(--t)}
.es h1,.es h2,.es h3{color:var(--dk)}
.es .btn{background:var(--t);color:#FFF8EE}.es .btn:hover{box-shadow:0 14px 30px -12px var(--t)}
.es .btn.ghost{background:transparent;color:var(--dk);border:1.5px solid var(--dk)}
.es-hero{position:relative;overflow:hidden;padding:clamp(48px,8vw,110px) 0 clamp(48px,7vw,90px)}
.es-hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(24px,5vw,70px);align-items:center}
.es-hero .lockup{height:clamp(46px,5vw,64px);width:auto;margin-bottom:26px}
.es-hero h1{font-size:clamp(50px,8.4vw,112px);line-height:.95;margin:10px 0 22px;max-width:11ch}
.es-hero h1 em{color:var(--t)}
.es-hero .lead{font-size:clamp(17px,1.9vw,21px);max-width:48ch}
.es-ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.es-pulse{width:100%;max-width:460px;margin-left:auto;aspect-ratio:1}
.es-pulse circle.r{fill:none;stroke:var(--t);transform-origin:200px 200px;animation:espulse 4.8s ease-out infinite}
.es-pulse circle.r:nth-child(2){animation-delay:1.2s}.es-pulse circle.r:nth-child(3){animation-delay:2.4s}.es-pulse circle.r:nth-child(4){animation-delay:3.6s}
@keyframes espulse{0%{transform:scale(.25);opacity:.9;stroke-width:3}100%{transform:scale(1);opacity:0;stroke-width:1}}
@media (prefers-reduced-motion:reduce){.es-pulse circle.r{animation:none;opacity:.35}}
.es-inst{display:grid;grid-template-columns:repeat(3,1fr);border-top:1.5px solid var(--dk);border-bottom:1.5px solid var(--dk)}
.es-inst>div{padding:26px 22px 24px 0;border-right:1px solid rgba(43,30,22,.25)}.es-inst>div:last-child{border-right:0}
.es-inst b{display:block;font-family:"Fraunces",Georgia,serif;font-style:italic;font-weight:400;font-size:clamp(30px,3.6vw,46px);line-height:1}
.es-inst span{display:block;margin-top:10px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--tq);font-weight:700}
.es-sec{padding:clamp(56px,8vw,100px) 0 0}
.es-sec h2{max-width:22ch}
.es-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:30px;counter-reset:st}
.es-steps>div{position:relative;padding:26px 22px 8px 0;border-top:3px solid var(--t)}
.es-steps>div:nth-child(2){border-color:#D98A54}.es-steps>div:nth-child(3){border-color:#3BA8A2}.es-steps>div:nth-child(4){border-color:var(--tq)}
.es-steps .n{font-family:"Fraunces",Georgia,serif;font-style:italic;font-size:44px;line-height:1;color:var(--t)}
.es-steps>div:nth-child(n+3) .n{color:var(--tq)}
.es-steps h3{font-family:"Fraunces",Georgia,serif;font-weight:400;font-size:24px;margin:10px 0 8px}
.es-steps p{font-size:16px;opacity:.85;padding-right:12px}
.es-progs{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:30px}
.es-card{display:flex;flex-direction:column;gap:10px;padding:30px;border-radius:20px;background:#FFF9F0;border:1px solid rgba(43,30,22,.12)}
.es-card .tag{font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:var(--tq)}
.es-card h3{font-family:"Fraunces",Georgia,serif;font-weight:400;font-size:28px;line-height:1.05}
.es-card p{font-size:16px;opacity:.88;margin:0}
.es-card ul{padding-left:18px;margin:4px 0 0;font-size:15px}.es-card li{margin:4px 0}
.es-card .more{margin-top:auto;padding-top:10px;font-weight:700;font-size:14px;text-decoration:underline;text-underline-offset:4px;color:var(--t)}
.es-card.hl{background:var(--t);color:#FFF8EE;border-color:var(--t)}.es-card.hl h3{color:#FFF8EE}.es-card.hl .tag{color:#FFE2C6}.es-card.hl .more{color:#FFF8EE}
.es-card.tq{background:var(--tq);color:#F2FBFA;border-color:var(--tq)}.es-card.tq h3{color:#F2FBFA}.es-card.tq .tag{color:#CFF1EE}.es-card.tq .more{color:#F2FBFA}
.es-band{margin-top:clamp(56px,8vw,100px);background:var(--dk);color:var(--cr);padding:clamp(48px,7vw,90px) 0;position:relative;overflow:hidden}
.es-band h2,.es-band h3{color:var(--cr)}.es-band .kicker{color:#F0A46E}
.es-band .grid{display:grid;grid-template-columns:1.1fr 1fr;gap:clamp(24px,5vw,64px);align-items:start}
.es-band .item{padding:20px 0;border-top:1px solid rgba(246,238,223,.22)}
.es-band .item h3{font-family:"Fraunces",Georgia,serif;font-weight:400;font-size:24px;margin-bottom:6px}
.es-band .item p{opacity:.85;font-size:16px}
.es-band a.more{color:#F0A46E;font-weight:700;font-size:14px;text-decoration:underline;text-underline-offset:4px}
.es-band .btn{background:var(--cr);color:var(--dk)}
.es .es-vid{margin-top:28px;max-width:340px;aspect-ratio:9/16}.es-vid .tag b{color:#F0A46E}
.es-faq{margin-top:26px;border-top:1.5px solid var(--dk)}
.es-faq details{border-bottom:1px solid rgba(43,30,22,.2);padding:18px 0}
.es-faq summary{cursor:pointer;font-family:"Fraunces",Georgia,serif;font-size:22px;list-style:none;display:flex;justify-content:space-between;gap:16px}
.es-faq summary::-webkit-details-marker{display:none}.es-faq summary::after{content:"+";color:var(--t);font-size:26px;line-height:1}
.es-faq details[open] summary::after{content:"–"}
.es-faq p{margin-top:10px;opacity:.88}
.es-two{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px;align-items:start}
.es-end{margin:clamp(56px,8vw,100px) 0 60px;padding:clamp(30px,5vw,56px);border-radius:24px;background:var(--t);color:#FFF8EE;position:relative;overflow:hidden}
.es-end h2{color:#FFF8EE;max-width:18ch}.es-end a{color:#FFF8EE}.es-end .btn{background:#FFF8EE;color:var(--t)}
@media (max-width:860px){.es-hero .wrap,.es-band .grid,.es-two{grid-template-columns:1fr}.es-pulse{max-width:260px;margin:0 auto}
.es-inst{grid-template-columns:1fr}.es-inst>div{border-right:0;border-bottom:1px solid rgba(43,30,22,.2)}
.es-steps,.es-progs{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.es-steps,.es-progs{grid-template-columns:1fr}}
"""

def estudio_body(lang):
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    base = "" if es else "/en"
    wa = "https://wa.me/523351221400"
    pulse = ('<svg class="es-pulse" viewBox="0 0 400 400" aria-hidden="true">'
             '<circle class="r" cx="200" cy="200" r="190"/><circle class="r" cx="200" cy="200" r="190"/><circle class="r" cx="200" cy="200" r="190"/><circle class="r" cx="200" cy="200" r="190"/>'
             '<g fill="none" stroke="#0E9594" stroke-width="2">' +
             "".join(f'<path d="M200 200 C 214 168, 214 140, 200 112 C 186 140, 186 168, 200 200Z" transform="rotate({i*45} 200 200)"/>' for i in range(8)) +
             '</g><circle cx="200" cy="200" r="16" fill="#C96A2B"/>' +
             "".join(f'<circle cx="{200+dx*18}" cy="{352+dy*0}" r="3" fill="#0E9594" opacity=".7"/>' for dx, dy in [(-2,0),(-1,0),(0,0),(1,0),(2,0)]) +
             '</svg>')
    lock = "/assets/site/rz-estudio.png" if es else "/assets/site/rz-studio.png"
    inst = [(L("Guitarra", "Guitar"), L("Tu Primera Canción", "Your First Song")),
            (L("Piano y teclado", "Piano and keys"), L("En grupo o individual", "Group or private")),
            (L("Saxofón", "Saxophone"), L("Tu Primer Sonido", "Your First Sound"))]
    ins = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in inst)
    steps = [
        (L("Clase muestra", "Trial lesson"), L("Conócenos, toca tus primeras notas y decide.", "Meet us, play your first notes, then decide.")),
        (L("Taller Nunca Es Tarde", "Never Too Late workshop"), L("Ocho semanas en grupo: bases sólidas y mucha práctica.", "Eight weeks in a group: solid basics, lots of practice.")),
        (L("Clases regulares", "Ongoing lessons"), L("Cada semana, en grupo de 3 a 5 o individual.", "Every week, in groups of 3 to 5 or one-on-one.")),
        (L("Ensamble", "Ensemble"), L("Cada mes, los alumnos tocan juntos. La música se vuelve conversación.", "Every month, students play together. Music becomes conversation.")),
    ]
    st = "".join(f'<div><div class="n">0{i+1}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(steps))
    progs = f"""
<div class="es-card hl"><span class="tag">{L('Para adultos · 8 semanas', 'For adults · 8 weeks')}</span><h3>Nunca Es Tarde</h3>
<p>{L('Para quien siempre quiso tocar y lo fue dejando. Guitarra, piano o saxofón, desde cero y tocando desde el primer día.', 'For anyone who always wanted to play and kept putting it off. Guitar, piano or saxophone, from scratch, playing from day one.')}</p>
<ul><li>{L('Grupos pequeños', 'Small groups')}</li><li>{L('Te prestamos el saxofón durante el taller', 'We lend you the saxophone for the workshop')}</li></ul>
<a class="more wa-trial" href="{wa}">{L('Quiero empezar', 'I want to start')} →</a></div>
<div class="es-card tq"><span class="tag">{L('Percusión corporal y konnakol', 'Body percussion and konnakol')}</span><h3>Tu Cuerpo Es El Ritmo</h3>
<p>{L('El ritmo, con el cuerpo y la voz. Sin instrumento ni experiencia.', 'Rhythm with your body and voice. No instrument, no experience.')}</p>
<ul><li>{L('Hasta 20 personas', 'Up to 20 people')}</li><li>{L('Para grupos, cafés y espacios culturales', 'For groups, cafés and cultural spaces')}</li></ul>
<a class="more wa-general" href="{wa}">{L('Avísame de la próxima', 'Tell me about the next one')} →</a></div>
<div class="es-card"><span class="tag">{L('A tu ritmo', 'At your own pace')}</span><h3>{L('Clases regulares', 'Ongoing lessons')}</h3>
<p>{L('Un plan para ti, sin prisa.', 'A plan for you, no rush.')}</p>
<ul><li>{L('Grupos de 3 a 5 personas', 'Groups of 3 to 5 people')}</li><li>{L('Clases individuales', 'Private lessons')}</li><li>{L('Ensamble mensual incluido', 'Monthly ensemble included')}</li></ul>
<a class="more wa-trial" href="{wa}">{L('Agendar clase muestra', 'Book a trial lesson')} →</a></div>"""
    band_items = [
        (L("Master classes con los artistas", "Master classes with the artists"),
         L("Los artistas de El Lago Suena y del Encuentro también enseñan. 19 de enero de 2027: armonía modal con Sebastián Domínguez. Entrada libre.",
           "The artists of El Lago Suena and the Encounter also teach. January 19, 2027: modal harmony with Sebastián Domínguez. Free entry."),
         L("Reservar mi lugar", "Save my spot"), f"{base}/master-class-2027/"),
        (L("Jams abiertas", "Open jams"),
         L("Después de algunos conciertos se abre el escenario. Ahí está tu primera tarima.",
           "After some concerts the stage opens. Your first stage is waiting."),
         L("Ver las producciones", "See our productions"), f"{base}/producciones/"),
        (L("Jóvenes músicos", "Young musicians"),
         L("¿Tienes de 16 a 25 años y tocas, o quieres tocar? Queremos más jóvenes de la Ribera en la música en vivo.",
           "Are you 16 to 25 and play, or want to? We want more young people from Lakeside in live music."),
         L("Escribirnos", "Write to us"), "wa"),
    ]
    def bi(h, p, c, href):
        a = f'<a class="more wa-general" href="{wa}">{c} →</a>' if href == "wa" else f'<a class="more" href="{href}">{c} →</a>'
        return f'<div class="item"><h3>{h}</h3><p>{p}</p>{a}</div>'
    band = "".join(bi(*x) for x in band_items)
    prods = [
        (L("Podcast", "Podcast"), L("Grabación, edición, entrada, cierre y música.", "Recording, editing, intro, outro and music.")),
        (L("Audiolibros", "Audiobooks"), L("Narración profesional, editada y lista para publicar.", "Professional narration, edited and ready to publish.")),
        (L("Medios audiovisuales", "Audiovisual media"), L("Voz en off, música original y sonido para video, comerciales y redes.", "Voice-over, original music and sound for video, ads and social media.")),
    ]
    pc = "".join(f'<div class="es-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in prods)
    faq = [
        (L("¿Necesito saber algo de música?", "Do I need to know anything about music?"), L("No. Casi todos empiezan desde cero. Solo necesitas ganas.", "No. Most start from scratch. You just need the will.")),
        (L("¿Necesito tener instrumento?", "Do I need my own instrument?"), L("No siempre. En el taller de saxofón te prestamos uno; para guitarra y piano te ayudamos a elegir.", "Not always. We lend you a saxophone for the workshop; for guitar and piano we help you choose.")),
        (L("¿Las clases son en español o en inglés?", "Are lessons in Spanish or English?"), L("En los dos.", "Both.")),
        (L("¿El precio cambia si soy extranjero?", "Does the price change if I'm from abroad?"), L("No. Mismo precio para todos.", "No. Same price for everyone.")),
        (L("¿Dónde son las clases?", "Where are the lessons?"), L("En Ajijic. Te damos la dirección al inscribirte.", "In Ajijic. You get the address when you sign up.")),
    ]
    fq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    teacher = L("Saxofonista, compositor y maestro desde hace más de 25 años. Formado en la UANL y certificado por la SEP. En Ajijic desde 2014, donde produce El Lago Suena.",
                "Saxophonist, composer and teacher for more than 25 years. Trained at UANL, certified by Mexico's SEP. In Ajijic since 2014, where he produces El Lago Suena.")
    return f"""
<div class="es">
<section class="es-hero"><div class="wrap">
 <div>
  <p class="kicker">{L('Clases y talleres en Ajijic', 'Lessons and workshops in Ajijic')}</p>
  <h1>{L('Nunca es <em>tarde</em> para tocar.', "It's never <em>too late</em> to play.")}</h1>
  <p class="lead">{L('Guitarra, piano o saxofón. A tu ritmo, en compañía y con más de 25 años de oficio.', 'Guitar, piano or saxophone. At your pace, in good company, backed by 25+ years of teaching.')}</p>
  <div class="es-ctas"><a class="btn wa-trial" href="{wa}">{L('Agenda tu clase muestra', 'Book your trial lesson')} →</a><a class="btn ghost" href="#camino">{L('Ver el camino', 'See the path')}</a></div>
 </div>
 {pulse}
</div></section>
<div class="wrap"><div class="es-inst">{ins}</div></div>

<section class="es-sec" id="camino"><div class="wrap">
 <p class="kicker">{L('Tu camino en el Estudio', 'Your path at the Studio')}</p>
 <h2>{L('De tu primera nota <em>a tocar con otros.</em>', 'From your first note <em>to playing with others.</em>')}</h2>
 <div class="es-steps">{st}</div>
</div></section>

<section class="es-sec"><div class="wrap">
 <p class="kicker">{L('Programas', 'Programs')}</p>
 <h2>{L('Elige por dónde <em>empezar.</em>', 'Choose where to <em>begin.</em>')}</h2>
 <div class="es-progs">{progs}</div>
</div></section>

<section class="es-band"><div class="wrap"><div class="grid">
 <div>
  <p class="kicker">{L('Del aula al escenario', 'From the classroom to the stage')}</p>
  <h2>{L('Aquí la música <em>no se queda en el aula.</em>', 'Here, music <em>doesn’t stay in the classroom.</em>')}</h2>
  <p style="opacity:.85;margin-top:14px">{L('El Estudio es parte de Rezzonante Producciones: aprendes cerca de los conciertos, los artistas invitados y su comunidad.', 'The Studio is part of Rezzonante Producciones: you learn close to the concerts, the guest artists and their community.')}</p>  <figure class="rz-v es-vid"><video src="/assets/video/estudio-ensamble.mp4" poster="/assets/video/estudio-ensamble.jpg" muted loop playsinline preload="none" data-auto></video>
   <button class="rz-snd" type="button" aria-label="{L('Escuchar con sonido', 'Play with sound')}" data-on="{L('Escuchar con sonido', 'Play with sound')}" data-off="{L('Silenciar', 'Mute')}">🔇</button>
   <figcaption class="tag"><b>{L('Ensamble', 'Ensemble')}</b>{L('Práctica colectiva con Los Pablos Jazz', 'Group practice with Los Pablos Jazz')}</figcaption></figure>
 </div>
 <div>{band}</div>
</div></div></section>

<section class="es-sec"><div class="wrap">
 <p class="kicker">{L('Grabación y producción de audio', 'Audio recording and production')}</p>
 <h2>{L('Voz y sonido <em>para tus proyectos.</em>', 'Voice and sound <em>for your projects.</em>')}</h2>
 <div class="es-progs">{pc}</div>
 <p style="margin-top:18px"><a class="btn wa-rec" href="{wa}">{L('Cotizar mi proyecto', 'Get a project quote')} →</a></p>
</div></section>

<section class="es-sec"><div class="wrap es-two">
 <div class="es-card"><span class="tag">{L('Con quién aprendes', 'Who you learn with')}</span><h3>Eleazar Soto “Chuco”</h3><p>{teacher}</p></div>
 <div><p class="kicker">{L('Preguntas frecuentes', 'Frequently asked questions')}</p><div class="es-faq">{fq}</div></div>
</div></section>

<div class="wrap"><section class="es-end">
 <h2>{L('Tu primera clase empieza con un mensaje.', 'Your first lesson starts with a message.')}</h2>
 <p>{L('Dinos qué instrumento te llama. Nosotros te guiamos.', 'Tell us which instrument calls you. We’ll guide you.')}</p>
 <div class="es-ctas"><a class="btn wa-trial" href="{wa}">WhatsApp +52 33 5122 1400</a><a href="mailto:rezzonante@gmail.com" style="align-self:center">rezzonante@gmail.com</a></div>
</section></div>
</div>""" + VIDEO_JS

AVISO_ES = """<section class="wrap" style="padding-top:clamp(110px,14vh,140px);padding-bottom:60px;max-width:760px">
<p class="kicker">Rezzonante Producciones</p>
<h1 style="font-size:clamp(36px,6vw,56px);margin-top:10px">Aviso de privacidad</h1>
<p style="margin-top:18px">Jesús Eleazar Soto Luna, responsable de Rezzonante Producciones, con domicilio en Javier Mina 37, Ajijic, Jalisco, México, es responsable del tratamiento de tus datos personales. Puedes contactarnos en rezzonante@gmail.com o por WhatsApp al 33 51 22 14 00.</p>
<h2 style="font-size:24px;margin-top:30px">Datos que recabamos</h2>
<p>Nombre, correo electrónico, número de WhatsApp, número de personas, platillo y mesa elegidos, forma de pago y el origen de tu compra (por ejemplo, el enlace por el que llegaste al sitio).</p>
<h2 style="font-size:24px;margin-top:30px">Finalidades</h2>
<p><b>Principales:</b> registrar tu pedido, procesar tu pago, enviarte tu boleto digital y contactarte sobre tu compra o tu evento.</p>
<p style="margin-top:12px"><b>Secundarias:</b> enviarte información de futuros eventos de Rezzonante por correo y WhatsApp. Solo las usamos si marcas la casilla de aceptación en el formulario. Puedes retirar tu consentimiento en cualquier momento escribiendo a rezzonante@gmail.com.</p>
<h2 style="font-size:24px;margin-top:30px">Transferencias</h2>
<p>Mercado Pago procesa los pagos en línea. Tus datos se almacenan en Google Sheets y se envían por Gmail (Google LLC) para operar el registro y el envío de boletos. No vendemos tus datos ni los cedemos a terceros para fines distintos a estos.</p>
<h2 style="font-size:24px;margin-top:30px">Tus derechos</h2>
<p>Puedes acceder, rectificar, cancelar u oponerte al tratamiento de tus datos personales, así como revocar tu consentimiento. Para hacerlo, escribe a rezzonante@gmail.com con tu nombre, el correo con el que compraste y tu solicitud. Responderemos en un plazo máximo de 20 días hábiles.</p>
<h2 style="font-size:24px;margin-top:30px">Cambios</h2>
<p>Cualquier cambio a este aviso se publicará en esta misma página.</p>
<p style="margin-top:30px;opacity:.8">Última actualización: 20 de diciembre de 2026.</p>
</section>"""
AVISO_EN = """<section class="wrap" style="padding-top:clamp(110px,14vh,140px);padding-bottom:60px;max-width:760px">
<p class="kicker">Rezzonante Producciones</p>
<h1 style="font-size:clamp(36px,6vw,56px);margin-top:10px">Privacy notice</h1>
<p style="margin-top:18px">Jesús Eleazar Soto Luna, responsible for Rezzonante Producciones, based at Javier Mina 37, Ajijic, Jalisco, Mexico, is responsible for the processing of your personal data. You can contact us at rezzonante@gmail.com or by WhatsApp at 33 51 22 14 00.</p>
<h2 style="font-size:24px;margin-top:30px">Data we collect</h2>
<p>Name, email address, WhatsApp number, number of people, chosen dish and table, payment method, and the origin of your purchase (for example, the link you used to reach the site).</p>
<h2 style="font-size:24px;margin-top:30px">Purposes</h2>
<p><b>Primary:</b> to register your order, process your payment, send your digital ticket, and contact you about your purchase or your event.</p>
<p style="margin-top:12px"><b>Secondary:</b> to send you information about future Rezzonante events by email and WhatsApp. We only use your data for this if you tick the consent box on the form. You can withdraw your consent at any time by writing to rezzonante@gmail.com.</p>
<h2 style="font-size:24px;margin-top:30px">Transfers</h2>
<p>Mercado Pago processes online payments. Your data is stored in Google Sheets and sent through Gmail (Google LLC) to manage registration and ticket delivery. We do not sell your data or share it with third parties for other purposes.</p>
<h2 style="font-size:24px;margin-top:30px">Your rights</h2>
<p>You can access, correct, cancel or object to the processing of your personal data, and withdraw your consent. To do so, write to rezzonante@gmail.com with your name, the email you used to buy, and your request. We will reply within a maximum of 20 business days.</p>
<h2 style="font-size:24px;margin-top:30px">Changes</h2>
<p>Any change to this notice will be published on this same page.</p>
<p style="margin-top:30px;opacity:.8">Last updated: December 20, 2026.</p>
</section>"""

def aviso_page(lang):
    es = lang == "es"
    title = "Aviso de privacidad · Rezzonante" if es else "Privacy notice · Rezzonante"
    desc = "Aviso de privacidad de Rezzonante Producciones." if es else "Privacy notice of Rezzonante Producciones."
    return page(title, "encuentro", AVISO_ES if es else AVISO_EN, extra=PROD_CSS, desc=desc, lang=lang,
                cur=("/aviso-de-privacidad/" if es else "/en/aviso-de-privacidad/"))

def estudio_page(lang):
    es = lang == "es"
    title = "Estudio · Rezzonante" if es else "Studio · Rezzonante"
    desc = ("Clases de guitarra, piano y saxofón en Ajijic, talleres para adultos y producción de audio. Más de 25 años enseñando música." if es
            else "Guitar, piano and saxophone lessons in Ajijic, adult workshops and audio production. More than 25 years teaching music.")
    return rebrand(page(title, "estudio", estudio_body(lang), extra=FONTS_FACE + PROD_CSS + EST_CSS + MEDIA_CSS + EST_TYPE, desc=desc, image="/assets/site/rz-estudio.png", lang=lang, cur=("/estudio/" if es else "/en/estudio/")), "est", lang)


CREDIT_CSS = ('<style>.site-credit{display:block;margin-top:14px;font-size:13px;letter-spacing:.02em;opacity:.85}'
              '.site-credit a{color:inherit;text-decoration:underline;text-underline-offset:3px;font-weight:600}</style>')

def credit(path):
    """Crédito del sitio: diseño, desarrollo y programación por Oráculo Analytics."""
    if path.startswith("en/"):
        return ('<span class="site-credit">Web design, development and online ticketing system by '
                '<a href="https://oraculoanalytics.com/en/" target="_blank" rel="noopener">Oráculo Analytics</a></span>')
    return ('<span class="site-credit">Diseño web, desarrollo y sistema de venta de boletos en línea por '
            '<a href="https://oraculoanalytics.com/" target="_blank" rel="noopener">Oráculo Analytics</a></span>')

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    if "</footer>" in text and "site-credit" not in text:
        i = text.rfind("</footer>")
        text = text[:i] + credit(path) + text[i:]
        text = text.replace("</head>", CREDIT_CSS + "</head>", 1)
    open(path, "w", encoding="utf-8").write(text)

write("producciones/index.html", prod_page("es"))
write("estudio/index.html", estudio_page("es"))
write("aviso-de-privacidad/index.html", aviso_page("es"))
write("en/aviso-de-privacidad/index.html", aviso_page("en"))
write("en/estudio/index.html", estudio_page("en"))
write("en/producciones/index.html", prod_page("en"))
write("index.html", reorder_team(home_bios(replace_allies(home(), "es"), "es")))
write("en/index.html", reorder_team(home_bios(replace_allies(home_en(), "en"), "en")))
for e in EVENTS:
    write(f"{e['slug']}/index.html", finish_page(event_page(e), e["slug"], "es"))
for e in EVENTS:
    if e["slug"] in EN_EVENT:
        write(f"en/{e['slug']}/index.html", finish_page(buy_page_en(e), e["slug"], "en"))
print("ok")
