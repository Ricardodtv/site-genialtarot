/* Rádio Genial do Mestre Alberto — motor e botão 3D (pedido dele 16/12/2026). Todos ouvem o mesmo ponto da emissão. */
(function(){
if(window.GTRadio)return;
var B=(document.currentScript&&document.currentScript.dataset.base)||"/radio-som/",V="1";
var a=new Audio();a.preload="none";var G=null,T=0,D0=0,DIA="",pre=null,i=-1,on=false,ouv=[],err=0;
/* a música de fundo do site cala-se enquanto a rádio toca */
var P=HTMLMediaElement.prototype,play=P.play,fundo=[];
P.play=function(){if(this!==a&&(this.loop||this.id=="bg-audio")){if(fundo.indexOf(this)<0)fundo.push(this);if(on)return Promise.reject(new DOMException("rádio ligada","AbortError"))}return play.apply(this,arguments)};
function cala(){[].forEach.call(document.querySelectorAll("audio"),function(e){if(e!==a&&e.loop)e.pause()});fundo.forEach(function(e){e.pause()});dispatchEvent(new CustomEvent("gtradio",{detail:on}))}
function avisa(){ouv.forEach(function(f){f(R)})}
/* a emissão de cada dia (horóscopo e locutora) vem de /radio-dia/; se falhar, entra a emissão de reserva */
function hoje(){try{return new Intl.DateTimeFormat("en-CA",{timeZone:"Europe/Lisbon",year:"numeric",month:"2-digit",day:"2-digit"}).format(new Date())}catch(e){return new Date().toISOString().slice(0,10)}}
function busca(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()})}
function carrega(){var h=hoje();if(G&&DIA==h)return Promise.resolve();return busca("/radio-dia/"+h+"/grelha.json").catch(function(){if(G)return null;return busca(B+"grelha.json?v="+V)}).then(function(j){DIA=h;if(j){G=j.grelha;T=j.total;D0=j.d0||0}})}
function som(x){return x.u||"/radio-dia/som/"+x.f}
function segue(){if(DIA==hoje()){var k=(i+1)%G.length,n=agora();if(G[k].tipo=="musica"){if(n.i==k&&n.p>1.5){poe(k,n.p);return}}var at=atraso(k);if(at>90||at<-90){poe(n.i,n.p);return}poe(k,0);return}carrega().then(function(){if(on){var n=agora();poe(n.i,0)}}).catch(function(){poe((i+1)%G.length,0)})}
function quando(s){if(!G)return 0;var n=agora(),e=-n.p;for(var k=0;k<G.length;k++){var x=G[(n.i+k)%G.length];if(x.tipo=="hor"&&x.si===s)return Date.now()+Math.max(0,e)*1000;e+=x.d}return 0}
/* segundos que o ouvinte leva de atraso em relação à emissão, ao começar a peça k */
function atraso(k){var n=agora(),a=n.p,j;for(j=0;j<n.i;j++)a+=G[j].d;for(j=0;j<k;j++)a-=G[j].d;return a>T/2?a-T:a<-T/2?a+T:a}
function agora(){var p=(Date.now()/1000-D0)%T,k=0;while(k<G.length-1&&p>=G[k].d){p-=G[k].d;k++}return{i:k,p:p}}
function media(){if(!("mediaSession" in navigator)||!G||!G[i])return;var x=G[i];
 navigator.mediaSession.metadata=new MediaMetadata({title:x.t,artist:x.tipo=="voz"?"Mestre Alberto":x.tipo=="musica"?"Música Genial Tarot":"Rádio Genial",album:"Rádio Genial",artwork:[{src:"/mestre-avatar@2x.jpg",sizes:"512x512",type:"image/jpeg"}]});
 try{navigator.mediaSession.setActionHandler("play",liga);navigator.mediaSession.setActionHandler("pause",para)}catch(e){}}
function poe(k,p){i=k;pre=null;a.src=som(G[k]);if(p>1)a.addEventListener("loadedmetadata",function(){try{a.currentTime=Math.min(p,Math.max(0,a.duration-.5))}catch(e){}},{once:true});
 var q=a.play();if(q)q.then(function(){err=0}).catch(function(e){if(e&&e.name=="NotAllowedError"){on=false;avisa()}});media();avisa()}
function liga(){on=true;cala();avisa();if(G){var n=agora();poe(n.i,n.p);return}
 return carrega().then(function(){if(!on)return;var n=agora();poe(n.i,n.p)}).catch(function(){on=false;R.falha=true;avisa()})}
function para(){on=false;a.pause();try{sessionStorage.removeItem("gtradio")}catch(e){}avisa()}
a.addEventListener("ended",function(){if(on)segue()});
a.addEventListener("timeupdate",function(){if(!pre&&G&&a.duration-a.currentTime<9){pre=new Audio();pre.preload="auto";pre.src=som(G[(i+1)%G.length])}});
a.addEventListener("playing",function(){R.falha=false;try{sessionStorage.setItem("gtradio","1")}catch(e){}});
a.addEventListener("error",function(){if(!on)return;if(++err<4)setTimeout(function(){if(on)segue()},800);else{on=false;R.falha=true;avisa()}});
var R=window.GTRadio={liga:liga,para:para,troca:function(){on?para():liga()},ouve:function(f){ouv.push(f);f(R)},carrega:carrega,agora:agora,quando:quando,get grelha(){return G},som:a,falha:false,
 get ligada(){return on},get faixa(){return G&&G[on?i:agora().i]},get seguinte(){return G&&G[((on?i:agora().i)+1)%G.length]}};
/* ---- botão ---- */
if(!document.getElementById("radio-pagina")){
var c=document.createElement("style");c.textContent=`
.gtr{position:fixed;left:14px;bottom:calc(88px + env(safe-area-inset-bottom));z-index:9000;display:flex;align-items:center;font-family:Inter,system-ui,sans-serif;filter:drop-shadow(0 14px 18px rgba(8,0,24,.5))}
.gtr button{font:inherit;cursor:pointer;border:0;margin:0}
.gtr-b{position:relative;width:84px;height:84px;border-radius:50%;flex:none;padding:0;z-index:2;background:linear-gradient(160deg,#fff3cd,#f2c96b 35%,#b07a22 75%,#7a4d10);box-shadow:0 9px 0 #5f3a0a,0 12px 16px rgba(0,0,0,.5),inset 0 2px 2px #fffbe8;transition:transform .12s,box-shadow .12s;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.gtr-b:active,.gtr.on .gtr-b{transform:translateY(5px);box-shadow:0 4px 0 #5f3a0a,0 6px 9px rgba(0,0,0,.5),inset 0 2px 2px #fffbe8}
.gtr-b:focus-visible,.gtr-l:focus-visible{outline:3px solid #fff;outline-offset:3px}
.gtr-b>span{position:absolute;inset:8px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 36% 24%,#a86cf0,#5a1fa8 45%,#250748 90%);box-shadow:inset 0 -8px 14px rgba(0,0,0,.55),inset 0 5px 9px rgba(255,255,255,.35)}
.gtr-b>span:after{content:"";position:absolute;left:17%;right:17%;top:6%;height:32%;border-radius:50%;background:linear-gradient(rgba(255,255,255,.6),rgba(255,255,255,0))}
.gtr-b svg{width:32px;height:32px;fill:#ffe9b0;filter:drop-shadow(0 2px 2px rgba(0,0,0,.6))}.gtr .i2{display:none}.gtr.on .i1{display:none}.gtr.on .i2{display:block}
.gtr-o{position:absolute;left:42px;top:50%;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;border:3px solid #ffd777;opacity:0;pointer-events:none;animation:gtro 2.8s ease-out infinite}.gtr-o+.gtr-o{animation-delay:1.4s}
@keyframes gtro{0%{transform:scale(.95);opacity:.75}100%{transform:scale(1.65);opacity:0}}
.gtr-l{position:relative;z-index:1;margin-left:-26px!important;padding:9px 18px 9px 36px;border-radius:0 18px 18px 0;text-align:left;color:#fff;text-decoration:none;max-width:210px;background:linear-gradient(180deg,#4a1c86,#22073f);border:2px solid #d9a441;border-left:0;box-shadow:0 6px 0 #14032a,inset 0 1px 0 rgba(255,255,255,.35)}
.gtr-l b{display:block;font:700 15px/1.15 Cinzel,Georgia,serif;color:#ffe2a0;white-space:nowrap}
.gtr-l small{display:flex;align-items:center;gap:6px;font-size:12px;line-height:1.3;margin-top:3px;color:#fff;overflow:hidden}.gtr-l small span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.gtr-l i{flex:none;width:9px;height:9px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 9px 2px #ff3b3b;animation:gtrl 1.5s ease-in-out infinite}@keyframes gtrl{50%{opacity:.35}}
@media(max-width:520px){.gtr{left:8px;transform:scale(.86);transform-origin:left bottom}.gtr-l{max-width:178px}}
@media(max-width:760px){.gtr:not(.on){display:none}.gtr.on{left:8px;transform:scale(.72);transform-origin:left bottom}.gtr .gtr-l{display:none}}
.gtr-rev .gtr{display:none}
.gtc{position:relative;display:grid;grid-template-columns:150px 1fr auto;gap:1.1rem;align-items:center;text-align:left;width:min(60rem,100%);margin:1.2rem auto 1.6rem;padding:12px 24px 12px 12px;border-radius:24px;color:#fff;font-family:Inter,system-ui,sans-serif;background:linear-gradient(165deg,#6a2cb3,#2b0b52 55%,#170530);border:2px solid #d9a441;box-shadow:0 9px 0 #12032a,0 22px 36px rgba(0,0,0,.5),inset 0 2px 0 rgba(255,255,255,.35)}
.gtc img{width:150px;height:140px;object-fit:cover;border-radius:16px;display:block}.gtc .gtc-t b{display:block;font:700 clamp(1.35rem,4vw,1.9rem)/1.1 Cinzel,Georgia,serif;color:#ffe2a0;margin:.45rem 0 .25rem}.gtc p{margin:0 0 .3rem;line-height:1.35;color:#fff;font-size:1rem}.gtc a{color:#ffe2a0;font-size:.9rem}
.gtc-ar{display:inline-flex;align-items:center;gap:7px;padding:3px 11px;border-radius:7px;background:#b3111d;border:1px solid #ff9a9a;box-shadow:0 0 16px rgba(255,43,59,.75);font:800 .74rem/1.4 Inter,sans-serif;letter-spacing:.1em;text-transform:uppercase}.gtc-ar em{font-style:normal}.gtc-ar i{width:8px;height:8px;border-radius:50%;background:#fff;animation:gtrl 1.5s infinite}
.gtc .i2{display:none}.gtc.on .i1{display:none}.gtc.on .i2{display:block}.gtc.on .gtr-b{transform:translateY(5px);box-shadow:0 4px 0 #5f3a0a,0 6px 9px rgba(0,0,0,.5),inset 0 2px 2px #fffbe8}
.gtc.rv{margin:0 auto 1rem;padding:8px 14px 10px 8px;grid-template-columns:74px 1fr auto;gap:.7rem}.gtc.rv img{width:74px;height:74px}.gtc.rv .gtr-b{width:62px;height:62px}.gtc.rv .gtr-b svg{width:22px}.gtc.rv .gtc-t b{font-size:1.1rem;margin:.25rem 0 .1rem}.gtc.rv p{font-size:.85rem}.gtc.rv a{display:none}
@media(max-width:560px){.gtc:not(.rv){grid-template-columns:1fr auto;gap:.7rem;padding:12px 16px 16px 14px;width:calc(100% - 4px)}.gtc:not(.rv) img{grid-column:1/-1;width:100%;height:150px;object-position:50% 45%}}
@media(prefers-reduced-motion:reduce){.gtc-ar i,.gtr *{animation:none!important}}.gtr.gtr-x{opacity:0;pointer-events:none;visibility:hidden}@media print{.gtr{display:none}}`;document.head.appendChild(c);
var d=document.createElement("div");d.className="gtr";d.innerHTML='<span class="gtr-o"></span><span class="gtr-o"></span><button class="gtr-b" type="button"><span><svg class="i1" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg><svg class="i2" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h4.2v14H6zM13.8 5H18v14h-4.2z"/></svg></span></button><a class="gtr-l" href="/radio"><b>Rádio Genial</b><small><i></i><span></span></small></a>';
var mete=function(){document.body.appendChild(d);var b=d.querySelector("button"),t=d.querySelector("small span");b.addEventListener("click",R.troca);
 R.ouve(function(){d.classList.toggle("on",on);b.setAttribute("aria-label",on?"Parar a Rádio Genial":"Ouvir a Rádio Genial");t.textContent=R.falha?"Sem ligação. Tente outra vez":on&&G&&G[i]?G[i].t:"No ar · toque para ouvir"})};
document.body?mete():document.addEventListener("DOMContentLoaded",mete);
/* ---- cartão: página inicial (antes do «O meu dia») e índice da Revista ---- */
function cartao(){var rev=document.getElementById("revista"),alvo=rev?document.querySelector("#indice .corpo"):/^\/(index(\.html)?)?$/.test(location.pathname)&&document.getElementById("meudia");if(!alvo||document.querySelector(".gtc"))return;
var k=document.createElement("section");k.className="gtc"+(rev?" rv":"");k.setAttribute("aria-label","Rádio Genial");k.innerHTML='<img src="/radio-som/radio-mini.jpg" alt="" width="512" height="480" loading="lazy"><div class="gtc-t"><span class="gtc-ar"><i></i><em></em></span><b>Rádio Genial</b><p></p><a href="/radio">Abrir a rádio</a></div><button type="button" class="gtr-b"><span>'+d.querySelector(".gtr-b>span").innerHTML+'</span></button>';
rev?alvo.insertBefore(k,alvo.firstChild):alvo.parentNode.insertBefore(k,alvo);if("IntersectionObserver" in window)new IntersectionObserver(function(e){d.classList.toggle("gtr-x",e[0].isIntersecting)}).observe(k);k.querySelector("button").addEventListener("click",function(e){e.stopPropagation();R.troca()});
R.ouve(function(){k.classList.toggle("on",on);k.querySelector("button").setAttribute("aria-label",on?"Parar a Rádio Genial":"Ouvir a Rádio Genial");k.querySelector("em").textContent=on?"Está a ouvir":"No ar";k.querySelector("p").textContent=R.falha?"Sem ligação. Toque outra vez.":on&&G&&G[i]?(G[i].s&&G[i].tipo!="hor"?G[i].s+": ":"")+G[i].t:"O horóscopo dos 12 signos, a voz do Mestre Alberto e música calma, 24 horas por dia."});
if(rev){document.documentElement.classList.add("gtr-rev");var s=document.querySelector(".leitura-barra span");if(s){var q=document.createElement("button");q.type="button";s.insertBefore(q,s.firstChild);q.addEventListener("click",function(e){e.stopPropagation();R.troca()});R.ouve(function(){q.textContent=on?"⏸ Rádio":"📻 Rádio";q.setAttribute("aria-pressed",on?"true":"false")})}}}
document.readyState=="loading"?document.addEventListener("DOMContentLoaded",cartao):cartao()}
/* quem já vinha a ouvir continua na página seguinte, se o navegador deixar */
try{if(sessionStorage.getItem("gtradio")){var volta=true,ev=["pointerup","keydown"],toque=function(e){ev.forEach(function(n){removeEventListener(n,toque,true)});if(!on&&volta&&!(e.target&&e.target.closest&&e.target.closest(".gtr,.gtc,#b,.leitura-barra,a")))liga()};
ev.forEach(function(n){addEventListener(n,toque,true)});liga();R.ouve(function(){if(on&&!a.paused)volta=false})}}catch(e){}
})();
