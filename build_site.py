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

def page(title, theme, body, buybar="", desc="", image="/assets/rz-wordmark.png", jsonld=None, extra="", lang="es", cur="/"):
    T = THEMES[theme]
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Rezzonante</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)} · Rezzonante"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="https://rezzonante.com{image}"><meta property="og:type" content="website">
<meta name="theme-color" content="{T['nav']}">
<link rel="preconnect" href="https://mpago.la">
{ld}
{LANG_JS}
<style>{vars_(T)}{BASE}{ART_CSS}{LOGO_CSS}{SCENE_CSS}{FLY_CSS}{MOTION_CSS}{MOBILE_CSS}{extra}</style></head><body>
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
 dict(slug="sebastian-dominguez-2027", theme="viernes", start="2027-01-22T18:00-06:00", end="2027-01-22T21:00-06:00", venue="4to Sentido Restaurant", street="Chulavista 89, San Antonio Tlayacapan", price_num=700, kicker="Viernes 22 · Enero 2027", t="Sebastián Domínguez Quartet",
      meta="Cena 5:00 pm · Concierto 6:00 pm<br>4to Sentido Restaurant · Chulavista 89, San Antonio Tlayacapan", price="$700 MXN · incluye cena de tres tiempos y concierto · bebidas aparte",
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
    seal=None, sun=True, logo=("/assets/kit/letra_ch_color.png", "Letra CH"),
    program=[("Cena de gala", "5:00 pm", "Cena incluida con tu boleto."), ("Concierto en vivo", "6:00 pm", "Eleazar Soto Quartet, en vivo, una sola noche.")],
    org_label="Sede: Letra CH", org_text="Letra CH · Carr. Jocotepec-Chapala 645, Piedra Barrenada, San Juan Cosalá 45820, Jalisco, México. Reserva tu mesa al 33 51 22 14 00.",
    faq_buy="Compra solo en rezzonante.com o boletos físicos en Letra CH, San Juan Cosalá.",
  ),
  "sebastian-dominguez-2027": dict(
    stage="sebas", plain=True, kicker="Música Viva · 4º Encuentro · Ajijic 2027",
    h1="Sebastián Domínguez", sub="Quartet", tag_wa="¡Bienvenido al Viernes 22 · Sebastián Domínguez Quartet!", tag_wa_en="Welcome to Friday 22 · Sebastián Domínguez Quartet!",
    tag="One night only · Never repeated",
    facts=[("Viernes 22 de enero", "Cena 5:00 pm · Concierto 6:00 pm"), ("4to Sentido Restaurant", "Chulavista 89, San Antonio Tlayacapan")],
    price="$700", price_note="MXN · incluye cena de tres tiempos y concierto · bebidas aparte",
    buy_note="Reservaciones y boletos en 4to Sentido · 33 51 22 14 00",
    phone="33 51 22 14 00", phone_href="tel:+523351221400",
    photo="/assets/kit/sebastian/web/12_retrato_Sebastian_Dominguez.webp", photo_alt="Sebastián Domínguez con guitarra",
    seal=("VIERNES", "22", "ENERO"), sun=False, logo=("/assets/kit/sebastian/logo_4to_Sentido_lila.png", "4to Sentido Restaurant"),
    program=[("Cena", "5:00 pm", "Cena incluida con tu boleto."), ("Concierto", "6:00 pm", "Sebastián Domínguez Quartet en vivo.")],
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
    program=[], org_label="", org_text="", faq_buy="Compra solo en rezzonante.com o boletos físicos en Mías Boutique.",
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
  "sebastian-dominguez-2027": [("Sebastián Domínguez", "Guitarra · líder del quartet"), ("Pablo Loaiza", "Batería"), ("Gilberto Ríos", "Contrabajo y bajo eléctrico"), ("Eleazar Soto", "Saxofón")],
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
    return page(e["t"], t, body, buy, desc=e["tag"], image="/assets/rz-wordmark.png", jsonld=ev, extra=PZ_CSS)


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

SEBAS_MENU = [
    ("Entrada · PROVISIONAL", "Platillo de prueba, por confirmar con el restaurante."),
    ("Plato fuerte · PROVISIONAL", "Platillo de prueba, por confirmar con el restaurante."),
    ("Postre · PROVISIONAL", "Platillo de prueba, por confirmar con el restaurante."),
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
  ("Starter · PROVISIONAL", "Test dish, to be confirmed with the restaurant."),
  ("Main course · PROVISIONAL", "Test dish, to be confirmed with the restaurant."),
  ("Dessert · PROVISIONAL", "Test dish, to be confirmed with the restaurant."),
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
   "es": dict(head="¡Bienvenido al Viernes 22 · Sebastián Domínguez Quartet! Hola, quiero confirmar mi lugar en 4to Sentido (viernes 22 de enero) para {n} persona(s). ", tail="Quiero elegir mesa."),
   "en": dict(head="Welcome to Friday 22 · Sebastián Domínguez Quartet! Hi, I would like to confirm my spot at 4to Sentido (Friday, January 22) for {n} person(s). ", tail="I would like to choose a table.")},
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
            btn_free="Confirmar mi lugar", btn="Registrar y continuar por WhatsApp", sending="Enviando…",
            help="Solo te pedimos tu nombre y cuántas personas van. Al continuar se genera tu folio y se abre WhatsApp con tu mensaje listo.",
            errName="Escribe tu nombre para continuar.", errDish="Elige un platillo.", errPay="Elige cómo vas a pagar.",
            name_lbl="Mi nombre es ", folio_lbl="Folio: ", dish_lbl="Mi platillo es: ", table_lbl="Prefiero sentarme con: ", pay_lbl="Pago: "),
 "en": dict(name="Your full name", people="How many people?", dish="Choose your dish", table="Who would you like to sit with? (optional)",
            pay="How will you pay?", pays=[("Mercado Pago", "Mercado Pago"), ("En taquilla", "At the door")],
            btn_free="Confirm my spot", btn="Register and continue on WhatsApp", sending="Sending…",
            help="We only ask for your name and how many people are coming. Continuing creates your folio and opens WhatsApp with your message ready.",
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
        out.append(f'<label class="bp-dish"><input type="radio" name="platillo" value="{html.escape(es_name)}"><span><b>{html.escape(label)}</b><small>{html.escape(desc)}</small></span></label>')
    return "".join(out)

WAIT_TITLE = {"sunset-set-2027": "The Sunset Set", "sebastian-dominguez-2027": "Sebastián Domínguez Quartet", "musica-viva-2027": "Música Viva 2027", "master-class-2027": "Master Class"}
SOLD_OUT = set()  # slugs de conciertos agotados; ejemplo: {"sunset-set-2027"}

TABLE_IDS = list(range(1, 9))

def table_map_html(lang):
    es = lang == "es"
    tables = []
    xs = [62, 140, 220, 298]
    pos = [(x, 98) for x in xs] + [(x, 178) for x in xs]
    for n, (x, y) in zip(TABLE_IDS, pos):
        tables.append(f'<g class="tb" role="button" tabindex="0" data-mesa="{"Mesa " if es else "Table "}{n}">'
                      f'<circle cx="{x}" cy="{y}" r="27"/>'
                      f'<text x="{x}" y="{y-3}" text-anchor="middle">{"Mesa" if es else "Table"}</text>'
                      f'<text x="{x}" y="{y+13}" text-anchor="middle" class="tn">{n}</text></g>')
    stage = '<rect x="104" y="18" width="152" height="34" rx="6" class="stg"/><text x="180" y="40" text-anchor="middle" class="stt">' + ("Escenario" if es else "Stage") + '</text>'
    svg = ('<svg class="tmap" viewBox="0 0 360 240" role="img" aria-label="' + ("Mapa de mesas" if es else "Table map") + '">'
           + stage + "".join(tables) + '</svg>')
    label = "Elige tu mesa (opcional)" if es else "Choose your table (optional)"
    none = "Ninguna todavía" if es else "None yet"
    pre = "Mesa elegida: " if es else "Chosen table: "
    return (f'<fieldset><legend>{label}</legend>{svg}'
            f'<input type="hidden" name="mesa" value=""><p class="tb-sel" data-pre="{pre}" data-none="{none}">{none}</p>'
            f'<p class="bp-help">{"Toca una mesa para elegirla. Toca de nuevo para quitarla." if es else "Tap a table to choose it. Tap again to clear it."}</p></fieldset>')

TABLE_CSS = ("<style>.tmap{width:100%;max-width:440px;display:block;margin:10px 0 6px}"
             ".tmap .stg{fill:none;stroke:currentColor;stroke-opacity:.5;stroke-dasharray:4 4}"
             ".tmap .stt{fill:currentColor;font-size:11px;letter-spacing:.2em;text-transform:uppercase;opacity:.8}"
             ".tmap .tb{cursor:pointer;color:currentColor}"
             ".tmap .tb circle{fill:none;stroke:currentColor;stroke-width:1.6;transition:all .2s}"
             ".tmap .tb text{fill:currentColor;font-size:11px}.tmap .tb .tn{font-size:17px;font-family:Georgia,serif}"
             ".tmap .tb:hover circle,.tmap .tb:focus circle{fill:currentColor;fill-opacity:.15}"
             ".tmap .tb.on circle{fill:currentColor;fill-opacity:.9}.tmap .tb.on text{fill:var(--tb-on,#2A143F)}"
             ".tb-sel{margin:4px 0 0;font-weight:600}</style>")

PRECIO_BOLETO = {"sunset-set-2027": 700, "sebastian-dominguez-2027": 700, "musica-viva-2027": 250}

NOTICE_TXT = {
    "es": "Recibirás tu boleto digital con su folio y código QR en el correo que escribas, una vez confirmado tu pago. Revisa también tu carpeta de spam.",
    "en": "You will receive your digital ticket with its ticket number and QR code at the email you enter, once your payment is confirmed. Please also check your spam folder.",
}

def order_form(slug, lang, dishes_html="", table=False, people=True, pay=False, free=False, hidden=False, waitlist=False, perdish=False, folios=False):
    U = UI_TXT[lang]; O = ORDER_TXT[slug][lang]
    head = (f"Hola, quiero anotarme en la lista de espera de {WAIT_TITLE[slug]}. Somos {{n}} persona(s). " if lang == "es"
            else f"Hi, I would like to join the waitlist for {WAIT_TITLE[slug]}. We are {{n}} person(s). ") if waitlist else O["head"]
    cfg = dict(code=EVENT_CODE[slug], ev=slug, idioma=lang, dish=bool(dishes_html), pay=pay,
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
        em_lbl, em_ph = ("Correo electrónico", "tu@correo.com") if lang == "es" else ("Email", "you@email.com")
        parts.append(f'<fieldset><label class="bp-field">{em_lbl}<input name="correo" type="email" maxlength="120" autocomplete="email" inputmode="email" placeholder="{em_ph}"></label></fieldset>')
        wa_lbl = "WhatsApp (10 dígitos)" if lang == "es" else "WhatsApp (10 digits)"
        parts.append(f'<fieldset><label class="bp-field">{wa_lbl}<input name="whatsapp" type="tel" maxlength="20" autocomplete="tel" inputmode="tel" placeholder="33 1234 5678"></label></fieldset>')
        consent = ("Acepto que Rezzonante Producciones me envíe información de futuros eventos por correo y WhatsApp. Puedo darme de baja cuando quiera. <a href='/aviso-de-privacidad/' target='_blank' rel='noopener'>Aviso de privacidad</a>." if lang == "es"
                   else "I agree that Rezzonante Producciones may send me information about future events by email and WhatsApp. I can unsubscribe at any time. <a href='/en/aviso-de-privacidad/' target='_blank' rel='noopener'>Privacy notice</a>.")
        parts.append(f'<fieldset><label style="display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.5;margin:6px 0"><input type="checkbox" name="acepta" value="si" style="margin-top:4px"><span>{consent}</span></label></fieldset>')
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
    notice = f'<p class="bp-help bp-notice">{NOTICE_TXT[lang]}</p>' if folios else ""
    hid = " hidden" if hidden else ""
    return (f'<form class="bp-menu bp-reg" id="formulario-{lang}" data-lang="{lang}" data-cfg="{cfg_attr}" novalidate{hid}>' + "".join(parts)
            + notice + f'<p class="bp-err" role="alert" hidden></p><button class="bp-btn" type="button">{btn_txt}</button>'
            + f'<p class="bp-help">{U["help"]}</p></form>')

ORDER_JS = ('(function(){var END=' + json.dumps(SUNSET_ENDPOINT) + ';'
 'function mostrarConf(f,C,folio,msg,u){var es=C.idioma==="es";f.hidden=true;'
 'if(!document.getElementById("bpconf-css")){var st=document.createElement("style");st.id="bpconf-css";st.textContent=".bp-conf{margin:18px 0}.bp-conf-t{font-size:22px;font-weight:700;margin:0 0 8px}.bp-conf-code{font-size:34px;font-weight:700;letter-spacing:.06em;margin:4px 0 12px}.bp-conf .bp-btn{display:block;text-align:center;text-decoration:none;margin-top:12px}";document.head.appendChild(st);}'
 'var box=document.createElement("div");box.className="bp-conf";'
 'var h=document.createElement("p");h.className="bp-conf-t";h.textContent=es?"Tu pedido está registrado":"Your order is registered";'
 'var c=document.createElement("p");c.className="bp-conf-code";c.textContent=folio;'
 'var t=document.createElement("p");t.className="bp-help";t.textContent=es?"Guarda este código. En cuanto se confirme tu pago te enviaremos tu boleto digital a tu correo.":"Save this code. Once your payment is confirmed we will send your digital ticket to your email.";'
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
 'var sel=f.querySelector(".tb-sel");if(sel){sel.textContent=inp.value?sel.getAttribute("data-pre")+inp.value:sel.getAttribute("data-none");}}'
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
    forms = "".join(order_form(slug, l, dishes_html=("" if kind == "sebas" else _dishes(kind, l)), table=(kind == "sebas"), people=True, perdish=(kind == "sunset"), folios=True, hidden=(l != lang)) for l in ("es", "en"))
    show = ('<script>(function(){var sw=document.querySelectorAll(".bp-lang button");'
            'function show(l){Array.prototype.forEach.call(document.querySelectorAll("form.bp-menu"),function(f){f.hidden=f.getAttribute("data-lang")!==l;});'
            'Array.prototype.forEach.call(sw,function(b){b.classList.toggle("on",b.getAttribute("data-set")===l);});}'
            'Array.prototype.forEach.call(sw,function(b){b.addEventListener("click",function(){show(b.getAttribute("data-set"));});});'
            'show("' + lang + '");})();</script>')
    return switch + forms + show + order_script()

def sunset_menu_html(wa_base, lang="es"):
    return menus_html("sunset", wa_base, lang)

def sebas_menu_html(wa_base, lang="es"):
    return menus_html("sebas", wa_base, lang)

BP_DESC = {
 "es": {
  "master-class-2027": "Una clase abierta para pensar con libertad la composición y la interpretación.",
  "musica-viva-2027": "Un concierto de música original, creada y tocada aquí, en La Puerta Azul.",
  "sunset-set-2027": "Jazz al atardecer, con cena y concierto frente al Lago de Chapala.",
  "sebastian-dominguez-2027": "Cena de tres tiempos y concierto del Sebastián Domínguez Quartet en 4to Sentido.",
 },
 "en": {
  "master-class-2027": "An open class on thinking freely about composition and performance.",
  "musica-viva-2027": "A concert of original music, created and performed here at La Puerta Azul.",
  "sunset-set-2027": "Jazz at sunset, with dinner and concert facing Lake Chapala.",
  "sebastian-dominguez-2027": "A three-course dinner and concert with the Sebastián Domínguez Quartet at 4to Sentido.",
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
        free_form = reg_form_html(e["slug"], "es", people=True, free=True)
        wa_text = P.get("tag_wa", "¡Bienvenido!") + " Hola, quiero confirmar mi lugar en la " + P["h1"] + " (19 de enero, La Puerta Azul)."
        wa_href = P["phone_href"] + "?text=" + __import__("urllib.parse").parse.quote(wa_text)
        ev["@type"] = "EducationEvent"
        body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(P["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(P["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "es")}
 <div class="bp-meta">{meta_rows}</div>
 <hr>
 <h2>Horario</h2>
 <div class="bp-row"><span>Inicio</span><span>4:00 pm</span></div>
 <div class="bp-row"><span>Fin</span><span>6:00 pm</span></div>
 <hr>
 <h2>Entrada</h2>
 <div class="bp-prices">
  <div class="bp-price on"><small>Entrada</small><strong>{html.escape(P["price"])}</strong><em>{html.escape(P["price_note"])}</em></div>
 </div>
 <hr>
 <div class="bp-step" id="paso-1"><span class="bp-num">1</span><h2>Confirma tu lugar</h2></div>
 {free_form}
 <p class="bp-hint">{html.escape(P["buy_note"])}</p>
 <p class="bp-help">{html.escape(P["tag"])}</p>
 <div class="bp-foot">
  Una producción de Rezzonante Producciones · 4º Encuentro Internacional de Músicos de Jazz 2027<br>
  <a href="mailto:rezzonante@gmail.com">rezzonante@gmail.com</a> · <a href="{P["phone_href"]}">{html.escape(P["phone"])}</a>
  <br><a class="bp-back" href="/">← Volver al Encuentro · 19–22 enero 2027</a>
 </div>
</div></main>
"""
        return page(e["t"], t, body, _buybar(e["t"], "Confirmar mi lugar"), desc=e["tag"], image="/assets/rz-wordmark.png", jsonld=ev, extra=BUY_CSS, cur=f"/{e['slug']}/")

    price_title = "Boleto" if e["slug"] != "musica-viva-2027" else "Entrada"
    if P["program"]:
        horario = "".join(f'<div class="bp-row"><span>{html.escape(n)}</span><span>{html.escape(h)}</span></div>' for n, h, _ in P["program"])
    else:
        horario = '<div class="bp-row"><span>Inicio</span><span>6:00 pm</span></div>'
    if e["slug"] == "sunset-set-2027":
        step2_html = ('<div class="bp-step"><span class="bp-num">2</span><h2>Elige tu platillo</h2></div>'
                      + sunset_menu_html("https://wa.me/523351221400"))
    elif e["slug"] == "sebastian-dominguez-2027":
        step2_html = ('<div class="bp-step"><span class="bp-num">2</span><h2>Elige tu platillo y tu mesa</h2></div>'
                      + sebas_menu_html("https://wa.me/523351221400"))
    else:
        step2_html = ('<div class="bp-step"><span class="bp-num">2</span><h2>Registra tu boleto</h2></div>'
                      + reg_form_html(e["slug"], "es", people=True, folios=(e["slug"] == "musica-viva-2027")))
    body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(P["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(P["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "es")}
 <div class="bp-meta">{meta_rows}</div>
 <hr>
 <h2>Horario</h2>
 {horario}
 <hr>
 <h2>Boletos</h2>
 <div class="bp-prices">
  <div class="bp-price on"><small>{price_title}</small><strong>{html.escape(P["price"])}</strong><em>{html.escape(P["price_note"])}</em></div>
 </div>
 <hr>
 <div class="bp-step" id="paso-1"><span class="bp-num">1</span><h2>Elige y paga tu boleto</h2></div>
 <a class="bp-btn" href="#formulario-es">{html.escape(e["cta"])}</a>
 <p class="bp-help">{html.escape(P["faq_buy"])}</p>
<p class="bp-policy"><b>Cambios y reembolsos:</b> Boletos no reembolsables. Puedes cambiar el nombre del asistente avisando con 48 horas de anticipación.</p>
 <hr>
 {step2_html}
 <div class="bp-foot">
  Una producción de Rezzonante Producciones · 4º Encuentro Internacional de Músicos de Jazz 2027<br>
  <a href="mailto:rezzonante@gmail.com">rezzonante@gmail.com</a> · <a href="{P["phone_href"]}">{html.escape(P["phone"])}</a>
  <br><a class="bp-back" href="/">← Volver al Encuentro · 19–22 enero 2027</a>
 </div>
</div></main>
"""
    return page(e["t"], t, body, _buybar(e["t"], "Comprar boletos"), desc=e["tag"], image="/assets/rz-wordmark.png", jsonld=ev, extra=BUY_CSS, cur=f"/{e['slug']}/")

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
   facts=[("Friday, January 22", "Dinner 5:00 pm · Concert 6:00 pm"), ("4to Sentido Restaurant", "Chulavista 89, San Antonio Tlayacapan")],
   price_title="Ticket", price="$700", price_note="MXN · includes a three-course dinner and the concert · drinks not included",
   buy_note="Reservations and tickets at 4to Sentido · 33 51 22 14 00",
   faq_buy="Buy only at rezzonante.com or physical tickets at 4to Sentido, Tlayacapan.",
   program=[("Dinner", "5:00 pm", "Three-course dinner included with your ticket."), ("Concert", "6:00 pm", "Sebastián Domínguez Quartet, live.")],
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
        free_form = reg_form_html(e["slug"], "en", people=True, free=True)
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
 <hr>
 <h2>Schedule</h2>
 <div class="bp-row"><span>Start</span><span>4:00 pm</span></div>
 <div class="bp-row"><span>End</span><span>6:00 pm</span></div>
 <hr>
 <h2>Admission</h2>
 <div class="bp-prices"><div class="bp-price on"><small>Admission</small><strong>{html.escape(E["price"])}</strong><em>{html.escape(E["price_note"])}</em></div></div>
 <hr>
 <div class="bp-step" id="paso-1"><span class="bp-num">1</span><h2>Confirm your spot</h2></div>
 {free_form}
 <p class="bp-help">{html.escape(E["tag"])}</p>
 {back}
</div></main>
"""
        return page(e["t"], t, body, _buybar(e["t"], "Confirm my spot", lang="en"), desc=E["tag"], image="/assets/rz-wordmark.png", jsonld=ev, extra=BUY_CSS, lang="en", cur=f"/{e['slug']}/")

    price_title = E["price_title"]
    if E["program"]:
        horario = "".join(f'<div class="bp-row"><span>{html.escape(n)}</span><span>{html.escape(h)}</span></div>' for n, h, _ in E["program"])
    else:
        horario = f'<div class="bp-row"><span>Start</span><span>6:00 pm</span></div>'
    if e["slug"] == "sunset-set-2027":
        step2_html = ('<div class="bp-step"><span class="bp-num">2</span><h2>Choose your dish</h2></div>'
                      + sunset_menu_html("https://wa.me/523351221400", lang="en"))
    elif e["slug"] == "sebastian-dominguez-2027":
        step2_html = ('<div class="bp-step"><span class="bp-num">2</span><h2>Choose your table</h2></div>'
                      + sebas_menu_html("https://wa.me/523351221400", lang="en"))
    else:
        step2_html = ('<div class="bp-step"><span class="bp-num">2</span><h2>Register your ticket</h2></div>'
                      + reg_form_html(e["slug"], "en", people=True, folios=(e["slug"] == "musica-viva-2027")))
    body = f"""
<main class="bp"><div class="bp-in">
 <p class="bp-eyebrow">{html.escape(E["kicker"])}</p>
 <h1>{html.escape(P["h1"])}<br>{html.escape(E["sub"])}</h1>
 <p class="bp-desc">{html.escape(DESC)}</p>{venue_block(e["slug"], "en")}
 <div class="bp-meta">{meta_rows}</div>
 <hr>
 <h2>Schedule</h2>
 {horario}
 <hr>
 <h2>Tickets</h2>
 <div class="bp-prices">
  <div class="bp-price on"><small>{price_title}</small><strong>{html.escape(E["price"])}</strong><em>{html.escape(E["price_note"])}</em></div>
 </div>
 <hr>
 <div class="bp-step" id="paso-1"><span class="bp-num">1</span><h2>Choose and pay for your ticket</h2></div>
 <a class="bp-btn" href="#formulario-en">{html.escape(E["cta"])}</a>
 <p class="bp-help">{html.escape(E["faq_buy"])}</p>
<p class="bp-policy"><b>Changes and refunds:</b> Tickets are non-refundable. You may change the attendee's name by notifying us at least 48 hours in advance.</p>
 <hr>
 {step2_html}
 {back}
</div></main>
"""
    return page(e["t"], t, body, _buybar(e["t"], "Buy tickets", lang="en"), desc=E["tag"], image="/assets/rz-wordmark.png", jsonld=ev, extra=BUY_CSS, lang="en", cur=f"/{e['slug']}/")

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
    e.setdefault("faq_buy", "Usa el botón de compra: el pago se procesa en Mercado Pago." if e["mp"] else "Confirma tu lugar escribiendo por WhatsApp; la entrada es libre.")
    buy = f'<a class="btn" href="{href}">{cta_label} →</a>'
    bar = f'<div class="buybar"><span class="serif">{html.escape(e["t"])}</span><a class="btn" href="{href}">{cta_label}</a></div>'
    lineup = "".join(f"<span class='chip'>{html.escape(x)}</span>" for x in e["lineup"])
    extra = f'<p class="small" style="margin-top:14px;opacity:.8;font-size:14px">{e["extra"]}</p>' if e["extra"] else ""
    portrait = ""
    org_map = {
      "musica-viva-2027": ('/assets/kit/puerta_azul_azul_completo.png', 'Sede: La Puerta Azul'),
      "sebastian-dominguez-2027": ('/assets/kit/sebastian/logo_4to_Sentido_lila.png', 'Sede: 4to Sentido Restaurant'),
      "sunset-set-2027": ('/assets/kit/letra_ch_color.png', 'Sede: Letra CH'),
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
    return page(e["t"], t, body, bar, desc=e["tag"], image="/assets/rz-wordmark.png", jsonld=ev)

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
TICKET_DESC = {"es": {"master-class-2027": "Una clase para músicos sobre pensar con libertad la composición y la interpretación.", "musica-viva-2027": "Un concierto de música original, creada y tocada aquí, en La Puerta Azul.", "sunset-set-2027": "Jazz al atardecer, con cena y concierto frente al lago, en Letra CH.", "sebastian-dominguez-2027": "Cena de tres tiempos y concierto del Sebastián Domínguez Quartet en 4to Sentido."}, "en": {"master-class-2027": "An open class on thinking freely about composition, improvisation and performance for musicians.", "musica-viva-2027": "A concert of original music, created and performed here at La Puerta Azul.", "sunset-set-2027": "Jazz at sunset, with dinner and concert facing Lake Chapala, at Letra CH.", "sebastian-dominguez-2027": "A three-course dinner and concert with the Sebastián Domínguez Quartet at 4to Sentido."}}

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
 <a class="prog-link" href="/sebastian-dominguez-2027/"><div><b>Viernes 22 de enero</b>Sebastián Domínguez Quartet · cena 5:00 pm · concierto 6:00 pm · 4to Sentido</div><span class="prog-go">Ver actividad →</span></a>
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
    return page("Encuentro Internacional de Músicos de Jazz 2027", "encuentro", body, extra=PZ_CSS+TICKET_CSS+TEAM_BIO_CSS, desc="Cuatro noches de jazz en Ajijic, Jalisco, del 19 al 22 de enero de 2027.", jsonld={"@context":"https://schema.org","@type":"Organization","name":"Rezzonante Producciones","url":"https://rezzonante.com/","address":{"@type":"PostalAddress","addressLocality":"Ajijic","addressRegion":"Jalisco","addressCountry":"MX"},"email":"rezzonante@gmail.com"})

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
 <a class="prog-link" href="/en/sebastian-dominguez-2027/"><div><b>Friday, January 22Sebastián Domínguez Quartet · dinner 5:00 pm · concert 6:00 pm · 4to Sentido</div><span class="prog-go">View event →</span></a>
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
    return page("International Jazz Musicians Meeting 2027", "encuentro", body, extra=PZ_CSS+TICKET_CSS+TEAM_BIO_CSS,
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
  "es": dict(name="Sebastián Domínguez", role="Guitarra · líder del quartet",
    intro="Guitarrista de jazz y compositor de la Ciudad de México, formado en Barcelona. Esta noche trae su experiencia internacional al Cuarto Sentido.",
    items=["Estudió guitarra de jazz en la ESMUC, en Barcelona.",
           "Ha tocado en Barcelona, Madrid, São Paulo y Panamá, y en JazzMx 2025."]),
  "en": dict(name="Sebastián Domínguez", role="Guitar · quartet leader",
    intro="Jazz guitarist and composer from Mexico City, trained in Barcelona. Tonight he brings his international experience to Cuarto Sentido.",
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
    imgstyle = ' style="max-width:150px;opacity:.8"' if slug == "sunset-set-2027" else ''
    venue = f'<div class="logos" style="margin-top:18px"><div class="logo-card"><div class="lg"><img src="{sede[0]}" alt="{html.escape(sede[1])}" loading="lazy"{imgstyle}></div><p>{html.escape(lab)}</p></div></div>'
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
        # Páginas de compra: sin menú ni enlaces que desvíen; el logo queda como texto y se conserva el cambio de idioma
        text = re.sub(r'<nav>.*?</nav>', '', text, count=1, flags=re.S)
        text = re.sub(r' · <a href="/(en/)?aviso-de-privacidad/">[^<]*</a>', '', text)
        text = re.sub(r'<a class="brand" href="[^"]*">(.*?)</a>', r'<span class="brand">\1</span>', text, count=1)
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
        text = text.replace('<main class="bp">', '<style>.logos .logo-card .lg img{filter:brightness(0)}</style><main class="bp">', 1)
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

def prod_body(lang):
    es = lang == "es"
    T = dict(
        kicker="Producciones" if es else "Productions",
        h1="Conciertos, festivales y encuentros en la Ribera de Chapala desde 2017." if es else "Concerts, festivals and gatherings at Lake Chapala since 2017.",
        lead="139 conciertos con músicos de México y de otros 16 países." if es else "139 concerts with musicians from Mexico and 16 other countries.",
        s1=("139","conciertos desde 2017","139","concerts since 2017"),
        stats=[("139","conciertos desde 2017","139 concerts since 2017"),("16","países en el escenario","countries on stage"),("250+","asistentes por función (2018)","attendees per show (2018)")],
        next_dt="19 ENE" if es else "JAN 19",
        next_h="4º Encuentro Internacional de Músicos de Jazz · Ajijic 2027" if es else "4th International Jazz Musicians Meeting · Ajijic 2027",
        next_p="Cuatro noches de jazz del 19 al 22 de enero de 2027: master class, Música Viva, The Sunset Set y Sebastián Domínguez Quartet." if es else "Four nights of jazz from January 19 to 22, 2027: master class, Música Viva, The Sunset Set and the Sebastián Domínguez Quartet.",
        next_cta="Ver boletos" if es else "See tickets",
        hist_k="Historial" if es else "History",
        hist_h="139 conciertos desde 2017, agrupados por serie." if es else "139 concerts since 2017, grouped by series.",
        rows=[
          ("Festivales y encuentros","2018–2026 · 21 conciertos","21","Festivales y encuentros internacionales de jazz e improvisación en la Ribera.","Festivals and encounters","International jazz and improvisation festivals and encounters at Lakeside."),
          ("Ciclos internacionales","2018–2026 · 16 conciertos","16","Ciclos de conciertos con artistas de otros países, incluido el Ciclo El Lago Suena 2026.","International cycles","Concert cycles with artists from abroad, including the El Lago Suena 2026 cycle."),
          ("Residencias de jazz","2018–2022 · 5 conciertos","5","Residencias artísticas de improvisación con músicos invitados.","Jazz residencies","Artistic improvisation residencies with guest musicians."),
          ("Conciertos","2017–2025 · 45 conciertos","45","Conciertos a lo largo del año en la Ribera y Guadalajara.","Concerts","Concerts throughout the year at Lakeside and in Guadalajara."),
          ("Tablaos y flamenco","2019–2026 · 36 conciertos","36","Noches de flamenco en tablaos locales e internacionales.","Tablaos and flamenco","Flamenco nights at local and international tablaos."),
          ("Serie en línea","2020 · 10 conciertos","10","Sesiones en vivo en línea durante 2020.","Online series","Live online sessions during 2020."),
          ("Lakeside Speakeasy","2024–2026 · 6 conciertos","6","Noches de música, comunidad y conciertos en una sola noche. Vol. 1–6 y Vol. 5 internacional.","Lakeside Speakeasy","Nights of music, community and concerts in one night. Vol. 1–6 and the international Vol. 5."),
        ],
        more_k="Lakeside Speakeasy" if es else "Lakeside Speakeasy",
        more_h="El concepto más innovador que ha llegado a la Ribera: conciertos, música y comunidad en una sola noche." if es else "The most innovative concept to arrive at Lakeside: concerts, music and community in a single night.",
        more_cta="Avísame de la próxima noche" if es else "Tell me about the next night",
        ajc_h="Ajijic Jazz Club",
        ajc_p="Una comunidad para quienes viven el jazz como experiencia y no como estilo. Nos juntamos para:" if es else "A community for people who live jazz as an experience, not a style. We get together for:",
        ajc_items=["Sesiones de escucha y conversatorio en torno a un disco","Sesiones en vivo e íntimas","Encuentros con los artistas","Conciertos"] if es else ["Listening sessions and conversation around one album","Live and intimate sessions","Meet-the-artist gatherings","Concerts"],
        ajc_cta="Unirme al grupo de WhatsApp" if es else "Join the WhatsApp group",
        col_k="Colabora con nosotros" if es else "Work with us",
        col=[("Patrocinios","Tu marca frente a un público que llena cada función de jazz en la Ribera.","Sponsorships","Put your brand in front of an audience that fills every jazz show at Lakeside."),
             ("Venues","Llevamos conciertos y noches de jazz a tu espacio, con producción completa.","Venues","We bring concerts and jazz nights to your venue, fully produced."),
             ("Artistas","Músicos de gira que quieran tocar y dar clases en la Ribera de Chapala.","Artists","Touring musicians who want to perform and teach at Lake Chapala.")],
        col_cta="Proponer una colaboración" if es else "Propose a collaboration",
        col_note="Cada concierto se hace con aliados de la Ribera y de Guadalajara." if es else "Every concert happens thanks to partners from Lakeside and Guadalajara.",
        contact_h="Escríbenos por WhatsApp" if es else "Message us on WhatsApp",
        contact_p="Clases, boletos, colaboraciones o patrocinios: todo empieza con un mensaje." if es else "Lessons, tickets, collaborations or sponsorships: it all starts with a message.",
        wa_btn="WhatsApp +52 33 5122 1400",
    )
    st = "".join(f'<div><b>{a}</b><span>{b if es else c}</span></div>' for a,b,c in T["stats"])
    rows = "".join(f'<div class="ed-row"><div><h3>{(h if es else he)}</h3><div class="yrs">{(y if es else y)}</div></div><p>{(d if es else de)}</p><span class="n">{n}</span></div>' for h,y,n,d,he,de in T["rows"])
    cols = "".join(f'<div class="ed-card"><h3>{(a if es else ae)}</h3><p>{(b if es else be)}</p><a class="btn ghost" href="{_ed_wa(lang)}">{T["col_cta"]}</a></div>' for a,b,ae,be in T["col"])
    items = "".join(f"<li>{x}</li>" for x in T["ajc_items"])
    return f"""
<main class="wrap ed">
 <section class="ed-hero">
  <p class="kicker">{T["kicker"]}</p>
  <h1>{T["h1"]}</h1>
  <p style="margin-top:14px;max-width:60ch">{T["lead"]}</p>
  <div class="ed-stats">{st}</div>
 </section>
 <section class="ed-next">
  <div class="dt">{T["next_dt"]}</div>
  <div><h3>{T["next_h"]}</h3><p>{T["next_p"]}</p></div>
  <a class="btn" href="/#programa">{T["next_cta"]}</a>
 </section>
 <section>
  <p class="kicker">{T["hist_k"]}</p>
  <h2>{T["hist_h"]}</h2>
  <div class="ed-ledger">{rows}</div>
 </section>
 <section class="ed-two" style="margin-top:44px">
  <div class="ed-card"><p class="kicker">Lakeside Speakeasy</p><h3>{T["more_h"]}</h3><a class="btn" href="{_ed_wa(lang)}">{T["more_cta"]}</a></div>
  <div class="ed-card"><p class="kicker">Ajijic Jazz Club</p><h3>{T["ajc_h"]}</h3><p>{T["ajc_p"]}</p><ul>{items}</ul><a class="btn ghost" href="{_ed_wa(lang)}">{T["ajc_cta"]}</a></div>
 </section>
 <section style="margin-top:44px">
  <p class="kicker">{T["col_k"]}</p>
  <div class="ed-trio">{cols}</div>
  <p style="margin-top:14px;opacity:.85">{T["col_note"]}</p>
 </section>
 <section class="ed-contact">
  <h2 style="color:#fff">{T["contact_h"]}</h2>
  <p>{T["contact_p"]}</p>
  <p><a href="{_ed_wa(lang)}">{T["wa_btn"]}</a> · <a href="mailto:rezzonante@gmail.com">rezzonante@gmail.com</a></p>
 </section>
</main>"""

def prod_page(lang):
    es = lang == "es"
    title = "Producciones · Rezzonante" if es else "Productions · Rezzonante"
    desc = "Conciertos y festivales de jazz en la Ribera de Chapala desde 2017." if es else "Jazz concerts and festivals at Lake Chapala since 2017."
    return page(title, "encuentro", prod_body(lang), extra=PROD_CSS, desc=desc, lang=lang, cur=("/producciones/" if es else "/en/producciones/"))

def estudio_body(lang):
    es = lang == "es"
    path = [
      ("Clase muestra","Una sesión para probar el instrumento.","Trial lesson","One session to try the instrument."),
      ("Nunca Es Tarde","Empiezas o retomas ese sueño, en grupo.","Never Too Late","Start or pick up that dream again, in a group."),
      ("Clases regulares","Avanzas a tu ritmo, en grupo o individual.","Ongoing lessons","Keep advancing at your own pace, group or private."),
      ("Ensamble","Los alumnos activos tocan juntos cada mes.","Ensemble","Active students play together every month."),
    ]
    steps = "".join(f'<div class="ed-card"><p class="kicker">{i+1:02d}</p><h3>{(a if es else ae)}</h3><p>{(b if es else be)}</p></div>' for i,(a,b,ae,be) in enumerate(path))
    prods = [
      ("Podcast","Grabación, edición y producción de episodios, con entrada, salida y música para tu programa.","Podcast","Recording, editing and production of episodes, with intro, outro and music for your show."),
      ("Audiolibros","Narración grabada con calidad profesional, edición y entrega lista para publicar.","Audiobooks","Professionally recorded narration, editing and delivery ready to publish."),
      ("Medios audiovisuales","Voz en off, música original y sonido para video, comerciales y redes sociales.","Audiovisual media","Voice-over, original music and sound for video, commercials and social media."),
    ]
    pcards = "".join(f'<div class="ed-card"><h3>{(a if es else ae)}</h3><p>{(b if es else be)}</p></div>' for a,b,ae,be in prods)
    wk = "".join([
      f'<div class="ed-card"><p class="kicker">{"Para adultos" if es else "For adults"}</p><h3>Never Too Late</h3><p>' + ("Para adultos que alguna vez lo intentaron y por alguna razón lo dejaron, y para quienes siempre han querido tocar un instrumento. En guitarra, piano o saxofón, te acompañamos a cumplir ese sueño." if es else "For adults who once tried and, for one reason or another, gave it up, and for those who have always wanted to play an instrument. On guitar, piano or saxophone, we help you make that dream come true.") + '</p></div>',
      f'<div class="ed-card"><p class="kicker">{"Percusión corporal y konnakol" if es else "Body percussion and konnakol"}</p><h3>Tu Cuerpo Es El Ritmo</h3><p>' + ("Una sesión para sentir el ritmo con el cuerpo y la voz, sin instrumento ni experiencia previa. Cupo de 20 personas." if es else "One session to feel rhythm through your body and voice, no instrument or experience needed. Limited to 20 people.") + '</p></div>',
      f'<div class="ed-card"><p class="kicker">{"A tu ritmo" if es else "At your own pace"}</p><h3>{"Clases regulares" if es else "Ongoing lessons"}</h3><p>' + ("Sigue aprendiendo a tu ritmo, sin prisa y con un plan hecho para ti, en grupo pequeño o de forma individual." if es else "Keep learning at your own pace, no rush, with a plan made for you, in a small group or one-on-one.") + '</p></div>',
    ])
    kick = "Estudio" if es else "Studio"
    h1 = "Aprende música en la Ribera de Chapala, a tu ritmo." if es else "Learn music at Lake Chapala, at your own pace."
    lead = "Más de 25 años enseñando música. Formado en la UANL y certificado por la SEP como educador musical." if es else "More than 25 years teaching music. Trained at UANL and certified by Mexico's SEP as a music educator."
    teacher_p = "Eleazar Soto, saxofonista y compositor, con más de 25 años dando clases. Formado en la UANL y certificado por la SEP como educador musical. Vive en Ajijic desde 2014." if es else "Eleazar Soto, saxophonist and composer, with more than 25 years of teaching. Trained at UANL and certified by Mexico's SEP as a music educator. Living in Ajijic since 2014."
    wa = "https://wa.me/523351221400"
    return f"""
<main class="wrap ed">
 <section class="ed-hero">
  <p class="kicker">{kick}</p>
  <h1>{h1}</h1>
  <p style="margin-top:14px;max-width:60ch">{lead}</p>
 </section>
 <section style="margin-top:28px">
  <p class="kicker">{"Tu camino en el Estudio" if es else "Your path at the Studio"}</p>
  <h2>{"Cada paso te lleva al siguiente, hasta tocar con otros músicos." if es else "Each step leads to the next, until you’re playing with other musicians."}</h2>
  <div class="ed-trio">{steps}</div>
 </section>
 <section style="margin-top:44px">
  <p class="kicker">{"Talleres" if es else "Workshops"}</p>
  <div class="ed-trio">{wk}</div>
 </section>
 <section style="margin-top:44px">
  <p class="kicker">{"Grabación y producción de audio" if es else "Audio recording and production"}</p>
  <h2>{"Damos voz y sonido a tus proyectos: podcasts, audiolibros y audio para medios audiovisuales, de la grabación a la entrega final." if es else "We give voice and sound to your projects: podcasts, audiobooks and audio for video and media, from recording to final delivery."}</h2>
  <div class="ed-trio">{pcards}</div>
  <p style="margin-top:16px"><a class="btn" href="{wa}">{"Cotizar mi proyecto" if es else "Get a project quote"}</a></p>
 </section>
 <section class="ed-two" style="margin-top:44px">
  <div class="ed-card"><p class="kicker">{"Con quién aprendes" if es else "Who you learn with"}</p><h3>Eleazar Soto</h3><p>{teacher_p}</p></div>
  <div class="ed-card"><p class="kicker">WhatsApp</p><h3>{"Escríbenos por WhatsApp" if es else "Message us on WhatsApp"}</h3><p>{"Clases, boletos, colaboraciones o patrocinios: todo empieza con un mensaje." if es else "Lessons, tickets, collaborations or sponsorships: it all starts with a message."}</p><a class="btn ghost" href="{wa}">WhatsApp +52 33 5122 1400</a></div>
 </section>
</main>"""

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
    desc = "Clases, talleres y producción de audio en Ajijic, con más de 25 años de enseñanza musical." if es else "Classes, workshops and audio production in Ajijic, with more than 25 years of music teaching."
    return page(title, "encuentro", estudio_body(lang), extra=PROD_CSS, desc=desc, lang=lang, cur=("/estudio/" if es else "/en/estudio/"))


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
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
