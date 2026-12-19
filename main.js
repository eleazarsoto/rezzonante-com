(function(){
  var WA = "523351221400";
  var msgs = {
    trial:{es:"Hola, me interesa una clase muestra en Rezzonante Estudio.",en:"Hi, I'd like to book a trial lesson at Rezzonante Estudio."},
    speak:{es:"Hola, quiero enterarme de la próxima noche de Lakeside Speakeasy.",en:"Hi, please let me know about the next Lakeside Speakeasy night."},
    general:{es:"Hola, les escribo desde rezzonante.com.",en:"Hi, I'm writing from rezzonante.com."},
    collab:{es:"Hola, me interesa colaborar con Rezzonante Producciones.",en:"Hi, I'm interested in collaborating with Rezzonante Producciones."},
    rec:{es:"Hola, me interesa cotizar un proyecto de grabación (podcast, audiolibro o audiovisual) en Rezzonante Estudio.",en:"Hi, I'd like a quote for a recording project (podcast, audiobook or video) at Rezzonante Estudio."}
  };
  var root = document.documentElement;

  function setLinks(l){
    [["wa-trial","trial"],["wa-speak","speak"],["wa-general","general"],["wa-collab","collab"],["wa-rec","rec"]].forEach(function(p){
      document.querySelectorAll("."+p[0]).forEach(function(a){
        a.href = "https://wa.me/"+WA+"?text="+encodeURIComponent(msgs[p[1]][l]);
        a.rel = "noopener";
      });
    });
  }
  function setLang(l){
    root.setAttribute("data-lang",l);
    root.setAttribute("lang",l);
    var t=root.getAttribute("data-title-"+l); if(t) document.title=t;
    setLinks(l);
    try{localStorage.setItem("rz-lang",l)}catch(e){}
  }
  var saved=null; try{saved=localStorage.getItem("rz-lang")}catch(e){}
  var nav=(navigator.language||"es").toLowerCase();
  setLang(saved || (nav.indexOf("es")===0 ? "es" : "en"));
  document.getElementById("langBtn").addEventListener("click",function(){
    setLang(root.getAttribute("data-lang")==="es"?"en":"es");
  });

  /* loto de 16 pétalos */
  var petal=document.getElementById("petal");
  if(petal){
    var g=petal.parentNode;
    for(var i=1;i<16;i++){
      var c=petal.cloneNode(true); c.removeAttribute("id");
      c.setAttribute("transform","rotate("+(i*22.5)+" 500 500)");
      g.appendChild(c);
    }
  }
  /* diamante kolam */
  var k=document.getElementById("kolam");
  if(k){
    var ns="http://www.w3.org/2000/svg", n=4, step=16;
    for(var r=-n;r<=n;r++){
      var w=n-Math.abs(r);
      for(var q=-w;q<=w;q++){
        var d=document.createElementNS(ns,"circle");
        d.setAttribute("cx",200+q*step); d.setAttribute("cy",200+r*step); d.setAttribute("r",2.6);
        d.setAttribute("opacity",".55");
        k.appendChild(d);
      }
    }
  }
  var yr=document.getElementById("yr"); if(yr) yr.textContent=new Date().getFullYear();
})();

/* Meta Pixel: eventos de clic */
(function(){
  document.addEventListener("click",function(e){
    var a=e.target.closest("a"); if(!a||typeof fbq!=="function") return;
    var h=a.getAttribute("href")||"";
    var page=location.pathname.indexOf("estudio")>-1?"estudio":(location.pathname.indexOf("producciones")>-1?"producciones":"inicio");
    if(h.indexOf("wa.me/")>-1){
      var tipo=a.classList.contains("wa-trial")?"clase_muestra":a.classList.contains("wa-rec")?"grabacion":a.classList.contains("wa-collab")?"colaboracion":a.classList.contains("wa-speak")?"speakeasy":"general";
      fbq("track","Contact",{content_name:tipo,content_category:page});
    } else if(h.indexOf("chat.whatsapp.com")>-1){
      fbq("trackCustom","UnirseJazzClub",{content_category:page});
    } else if(h.indexOf("boletos.rezzonante.com")>-1){
      fbq("trackCustom","ClicBoletos",{content_category:page});
    }
  });
})();
