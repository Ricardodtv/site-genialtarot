/* Rádio Genial do Mestre Alberto — motor e botão 3D (pedido dele 16/12/2026). Todos ouvem o mesmo ponto da emissão. */
(function(){
if(window.GTRadio)return;
/* 17/12/2026 (ele: «se a pessoa navegar, o áudio da rádio deve continuar»): com a rádio ligada, as páginas seguintes abrem numa moldura por cima desta, e o leitor fica vivo por trás. Dentro da moldura (PAI), os botões comandam o leitor de fora. */
var PAI=null;try{if(window.parent!==window&&window.frameElement&&window.frameElement.className=="gtr-moldura")PAI=window.parent.GTRadio||null}catch(e){}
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
/* a emissão pode mudar a meio do dia: de 4 em 4 minutos vê se há programação nova e entra nela ao acabar a peça que está a dar */
var NV=null;function troca_g(){if(!NV)return false;var j=NV;NV=null;if(j.dia!=hoje())return false;G=j.grelha;T=j.total;D0=j.d0||0;DIA=j.dia;pre=null;return true}
setInterval(function(){var h=hoje();if(!G||DIA!=h||(document.hidden&&!on))return;fetch("/radio-dia/"+h+"/grelha.json",{cache:"no-cache"}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){if(j.dia==h&&JSON.stringify(j.grelha)!=JSON.stringify(C&&C.g&&C.g.dia==h?C.g.G:G)){NV=j;if(!on){troca_g();avisa()}}}).catch(function(){})},window.GTR_T||240000);
function som(x){return x.u||"/radio-dia/som/"+x.f}
function segue(){if(troca_g()){var z=agora();if(G[z.i].d-z.p<12)poe((z.i+1)%G.length,0);else poe(z.i,z.p>4?z.p:0);return}if(DIA==hoje()){var k=(i+1)%G.length,n=agora();if(G[k].tipo=="musica"){if(n.i==k&&n.p>1.5){poe(k,n.p);return}}var at=atraso(k);if(at>90||at<-90){poe(n.i,n.p);return}if(G[k].tipo=="sinal"){if(at<-.08&&at>-4){setTimeout(function(){if(on)poe(k,0)},-at*1000);return}if(at>.3){poe(k,Math.min(at,5));return}}poe(k,0);return}carrega().then(function(){if(on){var n=agora();poe(n.i,0)}}).catch(function(){poe((i+1)%G.length,0)})}
function quando(s){if(!G)return 0;var n=agora(),e=-n.p;for(var k=0;k<G.length;k++){var x=G[(n.i+k)%G.length];if(x.tipo=="hor"&&x.si===s)return Date.now()+Math.max(0,e)*1000;e+=x.d}return 0}
/* segundos que o ouvinte leva de atraso em relação à emissão, ao começar a peça k */
function atraso(k){var n=agora(),a=n.p,j;for(j=0;j<n.i;j++)a+=G[j].d;for(j=0;j<k;j++)a-=G[j].d;return a>T/2?a-T:a<-T/2?a+T:a}
function agora(){var p=((Date.now()/1000-D0)%T+T)%T,k=0;while(k<G.length-1&&p>=G[k].d){p-=G[k].d;k++}return{i:k,p:p}}
function media(){if(!("mediaSession" in navigator)||!G||!G[i])return;var x=G[i];
 navigator.mediaSession.metadata=new MediaMetadata({title:x.t,artist:x.tipo=="voz"?"Mestre Alberto":x.tipo=="musica"?"Música Genial Tarot":"Rádio Genial",album:"Rádio Genial",artwork:[{src:"/mestre-avatar@2x.jpg",sizes:"512x512",type:"image/jpeg"}]});
 try{navigator.mediaSession.setActionHandler("play",liga);navigator.mediaSession.setActionHandler("pause",para)}catch(e){}}
/* 17/12/2026 (ele: «ao fim de 2 minutos noutros programas a rádio para»): som contínuo. Os ficheiros entram em fila num só som, que nunca acaba; com o leitor antigo, cada troca de ficheiro em segundo plano deixava o telemóvel calar a página. Sem esta função no navegador, fica o leitor antigo. */
var MS=null;try{MS=[window.MediaSource,window.ManagedMediaSource].filter(function(M){return M&&M.isTypeSupported&&M.isTypeSupported("audio/mpeg")})[0]||null}catch(e){}
var C=null,FRENTE=240,BS=16000;          /* C: a fila em curso; 240 s de avanço; 128 kbps = 16 000 bytes por segundo */
function ahead(c){try{var b=c.sb.buffered;return b.length?Math.max(0,b.end(b.length-1)-a.currentTime):0}catch(e){return 0}}
function fimb(c){try{var b=c.sb.buffered;return b.length?b.end(b.length-1):0}catch(e){return 0}}
function onde(g,t){var p=((t-g.D0)%g.T+g.T)%g.T,k=0;while(k<g.G.length-1&&p>=g.G[k].d){p-=g.G[k].d;k++}return{i:k,p:p}}
function quadro(u,o){for(;o<u.length-420;o++)if(u[o]==255&&(u[o+1]&224)==224&&(u[o+2]>>4)==9){var n=417+((u[o+2]>>1)&1);if(u[o+n]==255&&(u[o+n+1]&224)==224)return o}return 0}
function dia1(x){return new Date(Date.parse(x+"T12:00:00Z")+864e5).toISOString().slice(0,10)}
function desliga(){var c=C;C=null;if(c){clearInterval(c.rel);try{URL.revokeObjectURL(c.url)}catch(e){}}}
function corrente(){desliga();var c=C={ms:new MS(),fila:[],g:null,k:-1,buf:null,o:0,oc:false,t0:Date.now(),tocou:false,erros:0};i=-1;
 if(window.ManagedMediaSource&&MS===window.ManagedMediaSource)a.disableRemotePlayback=true;
 c.url=URL.createObjectURL(c.ms);a.src=c.url;
 c.ms.addEventListener("sourceopen",function(){if(C!==c||c.sb)return;try{c.sb=c.ms.addSourceBuffer("audio/mpeg");c.sb.mode="sequence"}catch(e){return antigo(c)}c.sb.addEventListener("updateend",function(){c.oc=false;bombeia(c)});bombeia(c)});
 var q=a.play();if(q)q.catch(function(e){if(C===c&&e&&e.name=="NotAllowedError"){desliga();on=false;avisa()}});
 c.rel=setInterval(function(){if(C!==c)return;if(!c.tocou&&Date.now()-c.t0>15000)return antigo(c);bombeia(c);marca(c)},1000);avisa()}
/* o navegador não aguentou o som contínuo: volta ao leitor antigo */
function antigo(c){if(C!==c)return;desliga();MS=null;if(!on)return;carrega().then(function(){if(on){var n=agora();poe(n.i,n.p)}}).catch(function(){on=false;R.falha=true;avisa()})}
function marca(c){var t=a.currentTime+.05,f=null;while(c.fila.length>1&&c.fila[1].t<=t)c.fila.shift();f=c.fila[0];if(!f||f.t>t||f===c.at)return;c.at=f;if(f.g.G!==G){G=f.g.G;T=f.g.T;D0=f.g.D0;DIA=f.g.dia}i=f.k;media();avisa()}
/* a peça seguinte: a da hora a que vai ouvir-se, para a emissão não se desencontrar */
function proxima(c){var t=Date.now()/1000+ahead(c);
 if(!c.g){if(DIA!=hoje())return carrega().then(function(){c.g={G:G,T:T,D0:D0,dia:DIA};return proxima(c)});c.g={G:G,T:T,D0:D0,dia:DIA}}
 if(NV){var j=NV;NV=null;if(j.dia==c.g.dia){c.g={G:j.grelha,T:j.total,D0:j.d0||0,dia:j.dia};c.k=-1}}
 var g=c.g,n,k,at=0;
 if(c.k<0){n=onde(g,t);k=n.i;if(c.fila.length&&g.G[k].d-n.p<12&&k+1<g.G.length)return{k:k+1,p:0};return{k:k,p:c.fila.length&&n.p<4?0:n.p}}
 k=c.k+1;
 if(k>=g.G.length){if(!g.D0)return{k:0,p:0};var h=dia1(g.dia);return busca("/radio-dia/"+h+"/grelha.json").then(function(j){c.g={G:j.grelha,T:j.total,D0:j.d0||0,dia:h};c.k=-1;return proxima(c)},function(){return{k:0,p:0}})}
 if(g.D0){for(var q=0,s=0;q<k;q++)s+=g.G[q].d;at=t-g.D0-s;if(at>90||at<-90){n=onde(g,t);return{k:n.i,p:n.p}}}
 var x=g.G[k];if(x.tipo=="musica"&&at>1.5&&at<x.d-5)return{k:k,p:at};if(x.tipo=="sinal"&&at>.3)return{k:k,p:Math.min(at,5)};return{k:k,p:0}}
function bombeia(c){if(C!==c||!c.sb||c.oc||c.ms.readyState!="open"||c.sb.updating)return;
 if(a.currentTime>90&&c.sb.buffered.length&&c.sb.buffered.start(0)<a.currentTime-60){c.oc=true;try{c.sb.remove(0,a.currentTime-20)}catch(e){c.oc=false}return}
 if(ahead(c)>FRENTE)return;c.oc=true;
 if(c.buf&&c.o<c.buf.length){var z=Math.min(c.buf.length,c.o+262144);try{c.sb.appendBuffer(c.buf.subarray(c.o,z));c.o=z}catch(e){c.oc=false;if(e.name!="QuotaExceededError")antigo(c)}return}
 var P;Promise.resolve().then(function(){return proxima(c)}).then(function(n){P=n;return fetch(som(c.g.G[n.k]))}).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){if(C!==c)return;var u=new Uint8Array(b),o=0;
  if(u[0]==73&&u[1]==68&&u[2]==51)o=10+(u[6]<<21|u[7]<<14|u[8]<<7|u[9]);o=quadro(u,P.p>.25?Math.min(o+Math.floor(P.p*BS),Math.max(o,u.length-BS)):o);
  c.buf=u;c.o=o;c.k=P.k;c.erros=0;c.fila.push({k:P.k,p:P.p,t:fimb(c),g:c.g});c.oc=false;bombeia(c)
 }).catch(function(){if(C!==c)return;if(P&&++c.erros%4==0)c.k=P.k;          /* quatro falhas seguidas: salta essa peça */
  if(!c.tocou&&c.erros>=3||!P&&!c.tocou&&!G){desliga();on=false;R.falha=true;avisa();return}setTimeout(function(){c.oc=false;bombeia(c)},Math.min(8000,700*(c.erros||1)))})}
function poe(k,p){i=k;pre=null;a.src=som(G[k]);if(p>.25)a.addEventListener("loadedmetadata",function(){try{a.currentTime=Math.min(p,Math.max(0,a.duration-.5))}catch(e){}},{once:true});
 var q=a.play();if(q)q.then(function(){err=0}).catch(function(e){if(e&&e.name=="NotAllowedError"){on=false;avisa()}});media();avisa()}
function liga(){on=true;R.falha=false;cala();avisa();if(MS){corrente();return}if(G){var n=agora();poe(n.i,n.p);return}
 return carrega().then(function(){if(!on)return;var n=agora();poe(n.i,n.p)}).catch(function(){on=false;R.falha=true;avisa()})}
function para(){if(on)setTimeout(function(){manda(1)},0);on=false;desliga();a.pause();try{sessionStorage.removeItem("gtradio")}catch(e){}avisa()}
a.addEventListener("ended",function(){if(on&&!C)segue()});
a.addEventListener("timeupdate",function(){if(C){marca(C);bombeia(C);return}if(!pre&&G&&a.duration-a.currentTime<9){pre=new Audio();pre.preload="auto";pre.src=som(G[(i+1)%G.length])}});
a.addEventListener("playing",function(){R.falha=false;if(C)C.tocou=true;try{sessionStorage.setItem("gtradio","1")}catch(e){}});
a.addEventListener("error",function(){if(!on)return;if(C)return C.tocou&&Date.now()-C.t0>60000?corrente():antigo(C);if(++err<4)setTimeout(function(){if(on)segue()},800);else{on=false;R.falha=true;avisa()}});
var clique=function(){},manda=function(){};
var R=window.GTRadio={liga:liga,para:para,troca:function(o){if(on)return para();clique(typeof o=="string"?o:"pagina");return liga()},ouve:function(f){ouv.push(f);f(R)},carrega:carrega,agora:agora,quando:quando,get grelha(){return G},som:a,falha:false,
 get ligada(){return on},get pos(){return C?(C.at?Math.max(0,a.currentTime-C.at.t+C.at.p):0):a.currentTime},get faixa(){return G&&G[on&&i>=0?i:agora().i]},get seguinte(){return G&&G[((on&&i>=0?i:agora().i)+1)%G.length]}};
if(PAI){var sinc=function(){var b=PAI.base(),era=on;G=PAI.grelha;T=b.T;D0=b.D0;DIA=b.DIA;on=PAI.ligada;i=on&&G?G.indexOf(PAI.faixa):-1;R.falha=PAI.falha;if(on&&!era)cala()};
carrega=function(){return PAI.carrega().then(sinc)};liga=PAI.liga;para=PAI.para;
R=window.GTRadio={liga:liga,para:para,troca:function(o){return PAI.troca(o)},ouve:function(f){ouv.push(f);f(R)},carrega:carrega,agora:agora,quando:quando,get grelha(){return G},get som(){return PAI.som},falha:false,get ligada(){return PAI.ligada},get pos(){return PAI.pos},get faixa(){return PAI.faixa},get seguinte(){return PAI.seguinte},nome:function(n){PAI.nome(n)}};
var doPai=function(){sinc();avisa()};sinc();PAI.ouve(doPai);addEventListener("pagehide",function(){PAI.larga(doPai)});if(PAI.sitio)PAI.sitio(location.href,document.title)}
else{R.base=function(){return{T:T,D0:D0,DIA:DIA}};R.larga=function(f){ouv=ouv.filter(function(x){return x!==f})}}
/* ---- a moldura: navegar sem calar a rádio ---- */
var FORA=/^\/(consultorio|o-teu-ceu|pagar|gerar-pix|api)(\/|\.html|-sala|-pix|$)/;
function ligacao(e){if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return null;var l=e.target&&e.target.closest&&e.target.closest("a[href]");if(!l||l.hasAttribute("download")||l.target&&l.target!="_self")return null;var u;try{u=new URL(l.href)}catch(x){return null}return/^https?:$/.test(u.protocol)?u:null}
function nossa(u){return u.origin==location.origin&&!FORA.test(u.pathname)&&!/\.(?!html$)[a-z0-9]{2,5}$/i.test(u.pathname)}
/* 17/12 (ele): o botão da rádio no topo liga-a logo e abre a página dela na moldura; assim nem o «voltar» do telemóvel a cala */
function paraRadio(u){return u.origin==location.origin&&/^\/radio(\.html)?$/.test(u.pathname)&&!/^\/radio(\.html)?$/.test(location.pathname)}
function mesma(u){return u.origin==location.origin&&u.pathname==location.pathname&&u.search==location.search&&u.hash}
if(PAI)addEventListener("click",function(e){var u=ligacao(e);if(!u)return;if(paraRadio(u)&&!PAI.ligada)PAI.troca("botao");if(nossa(u))return;e.preventDefault();if(u.origin==location.origin)window.parent.location.href=u.href;else window.open(u.href,"_blank","noopener")});
else{var M=null,voltaY=0,voltaT="";
var fs=document.createElement("style");fs.textContent=".gtr-moldura{position:fixed;inset:0;width:100%;height:100%;height:100dvh;border:0;margin:0;z-index:2147483000;background:#170530}html.gtr-casca{overflow:hidden!important}html.gtr-casca>body>*:not(.gtr-moldura){display:none!important}";document.head.appendChild(fs);
var abreM=function(url){var m=M=document.createElement("iframe");m.className="gtr-moldura";m.title="Genial Tarot";m.allow="autoplay; fullscreen; clipboard-write; web-share; microphone; camera; geolocation";m.style.visibility="hidden";
 var mostra=function(){if(M!==m||!m.style.visibility)return;m.style.visibility="";voltaY=scrollY;voltaT=document.title;window.GTRcasca=true;document.documentElement.classList.add("gtr-casca")};
 m.addEventListener("load",function(){if(M!==m)return;mostra();try{var w=m.contentWindow,l=w.location;if(l.href=="about:blank")return;if(FORA.test(l.pathname)){location.replace(l.href);return}history.replaceState({gtr:1},"",l.href);document.title=m.contentDocument.title;w.focus()}catch(x){}});
 setTimeout(mostra,2500);m.src=url;document.body.appendChild(m)};
R.sitio=function(h,t){if(!M)return;try{history.replaceState({gtr:1},"",h)}catch(x){}if(t)document.title=t};
var fechaM=function(){if(!M)return;M.remove();M=null;window.GTRcasca=false;document.documentElement.classList.remove("gtr-casca");if(voltaT)document.title=voltaT;scrollTo(0,voltaY);avisa()};
addEventListener("click",function(e){if(M)return;var u=ligacao(e);if(!u||mesma(u))return;if(!on){if(!paraRadio(u))return;R.troca("botao")}if(u.origin!=location.origin){e.preventDefault();window.open(u.href,"_blank","noopener");return}if(!nossa(u))return;e.preventDefault();history.pushState({gtr:1},"",u.href);abreM(u.href)});
addEventListener("popstate",function(e){var g=e.state&&e.state.gtr;if(M&&!g)fechaM();else if(!M&&g)location.reload()})}
/* ---- «diga olá»: o nome de quem está a ouvir, só se a pessoa o quiser dizer (ele, 17/12: ligar as escutas às pessoas e à Lista VIP) ---- */
function lk(k){try{return localStorage.getItem(k)||""}catch(e){return""}}
function ola(v){if(!v||v.dataset.ola)return;v.dataset.ola=1;v.classList.add("gtr-ola");
 var st=document.createElement("style");st.textContent=".gtr-ola{text-align:left;font-family:Inter,system-ui,sans-serif;color:#fff}.gtr-ola label{display:block;margin:0 0 .45rem;line-height:1.4;font-size:1rem}.gtr-ola form>div{display:flex;gap:.5rem;flex-wrap:wrap}.gtr-ola input{flex:1 1 9rem;min-width:0;min-height:46px;box-sizing:border-box;padding:0 .9rem;border-radius:12px;border:1.5px solid #d9a441;background:#fff;color:#22073f;font:600 1rem Inter,sans-serif}.gtr-ola button{min-height:46px;padding:0 1.1rem;border-radius:12px;border:0;background:linear-gradient(135deg,#ffe2a0,#d9a441);color:#22073f;font:700 1rem Inter,sans-serif;cursor:pointer}.gtr-ola .pi{width:30px;height:30px;min-height:0;padding:0;margin-left:.25rem;border-radius:50%;border:1.5px solid #ffe2a0;background:none;color:#ffe2a0;font:italic 700 .95rem/1 Georgia,serif;vertical-align:middle}.gtr-ola small[hidden]{display:none}.gtr-ola small{display:block;margin-top:.45rem;font-size:.82rem;line-height:1.4;color:#e6d8f7}.gtr-ola small a,.gtr-ola .ap{color:#ffe2a0}.gtr-ola .ap{min-height:0;padding:.3rem 0;background:none;font:500 .85rem Inter,sans-serif;text-decoration:underline}.gtr-ola p{margin:0;font-size:1.02rem}";document.head.appendChild(st);
 function pinta(){var n=lk("gt_nome");if(n){v.innerHTML='<p>💛 Olá, <b></b>! O Mestre Alberto sabe que está aí.</p><button type="button" class="ap">Apagar o meu nome</button>';v.querySelector("b").textContent=n;v.querySelector(".ap").onclick=function(){try{localStorage.removeItem("gt_nome")}catch(e){}R.nome("");pinta()}}
  else{v.innerHTML='<form><label>Está a ouvir? Diga o seu nome ao Mestre Alberto: <button type="button" class="pi" aria-label="Privacidade" aria-expanded="false">i</button></label><div><input name="n" maxlength="40" autocomplete="given-name" placeholder="O seu nome" aria-label="O seu nome"><button>👋 Dizer olá</button></div><small hidden>Só o Mestre vê. O nome fica junto do tempo que ouviu a rádio e do endereço de internet (e de ser da Lista VIP, se for), por 30 dias. <a href="/privacidade">Privacidade</a></small></form>';
   v.querySelector(".pi").onclick=function(){var q=v.querySelector("small");q.hidden=!q.hidden;this.setAttribute("aria-expanded",q.hidden?"false":"true")};
   v.querySelector("form").onsubmit=function(e){e.preventDefault();var x=this.n.value.replace(/[^A-Za-zÀ-ÿ' .-]/g,"").trim().slice(0,40);if(x.length<2){this.n.focus();return}try{localStorage.setItem("gt_nome",x)}catch(z){}R.nome(x);pinta()}}}
 pinta();R.ouve(function(){v.hidden=!on&&!lk("gt_nome")})}
R.ola=ola;
/* as próximas horas: signos que se seguem e momentos especiais, pela ordem da hora (cartão da página principal) */
var ES={"s2-rn0.mp3":["🌙","Música para relaxar"],"s2-rn0T.mp3":["🌙","Música para relaxar"],"s2-relax730.mp3":["🎧","Relaxamento profundo"],"s2-despertar.mp3":["🧠","Despertar o cérebro"],"s2-feast.mp3":["🎉","A hora surpresa"],"s2-superar.mp3":["💪","Superar"],"s2-es0.mp3":["⭐","A energia dos signos em estrelas"],"s2-rc0.mp3":["♈","Horóscopo completo dos 12 signos"]},SG="Carneiro,Touro,Gémeos,Caranguejo,Leão,Virgem,Balança,Escorpião,Sagitário,Capricórnio,Aquário,Peixes".split(",");
function proximas(ms,me){if(!G)return[];var n=agora(),e=-n.p,s=0,q=0,v={},L=[];for(var k=0;k<G.length&&(s<ms||q<me);k++){var x=G[(n.i+k)%G.length],w=ES[x.f]||(/^s2-anu-/.test(x.f)?["📅","O Anuário de hoje"]:0);if(k&&x.tipo=="hor"&&s<ms){s++;L.push([Date.now()+e*1000,"",SG[x.si],x.si])}else if(w&&q<me&&!v[x.f]&&!(n.i+k>=G.length&&/feast|superar/.test(x.f))){v[x.f]=1;q++;L.push([k?Date.now()+e*1000:0,w[0],w[1]])}e+=x.d}return L}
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
@media(max-width:760px){.gtr:not(.on){display:none}.gtr.on{left:8px;bottom:calc(14px + env(safe-area-inset-bottom));transform:scale(.72);transform-origin:left bottom}.gtr .gtr-l{display:none}}
.gtr-rev .gtr{display:none}
.gtc{position:relative;display:grid;grid-template-columns:150px 1fr auto;gap:1.1rem;align-items:center;text-align:left;width:min(60rem,100%);margin:1.2rem auto 1.6rem;padding:12px 24px 12px 12px;border-radius:24px;color:#fff;font-family:Inter,system-ui,sans-serif;background:linear-gradient(165deg,#6a2cb3,#2b0b52 55%,#170530);border:2px solid #d9a441;box-shadow:0 9px 0 #12032a,0 22px 36px rgba(0,0,0,.5),inset 0 2px 0 rgba(255,255,255,.35)}
.gtc img{width:150px;height:140px;object-fit:cover;border-radius:16px;display:block}.gtc .gtc-t b{display:block;font:700 clamp(1.35rem,4vw,1.9rem)/1.1 Cinzel,Georgia,serif;color:#ffe2a0;margin:.45rem 0 .25rem}.gtc p{margin:0 0 .3rem;line-height:1.35;color:#fff;font-size:1rem}.gtc a{color:#ffe2a0;font-size:.9rem}
.gtc-ar{display:inline-flex;align-items:center;gap:7px;padding:3px 11px;border-radius:7px;background:#b3111d;border:1px solid #ff9a9a;box-shadow:0 0 16px rgba(255,43,59,.75);font:800 .74rem/1.4 Inter,sans-serif;letter-spacing:.1em;text-transform:uppercase}.gtc-ar em{font-style:normal}.gtc-ar i{width:8px;height:8px;border-radius:50%;background:#fff;animation:gtrl 1.5s infinite}
.gtc .i2{display:none}.gtc.on .i1{display:none}.gtc.on .i2{display:block}.gtc.on .gtr-b{transform:translateY(5px);box-shadow:0 4px 0 #5f3a0a,0 6px 9px rgba(0,0,0,.5),inset 0 2px 2px #fffbe8}
.gtc.rv{margin:0 auto 1rem;padding:8px 14px 10px 8px;grid-template-columns:74px 1fr auto;gap:.7rem}.gtc.rv img{width:74px;height:74px}.gtc.rv .gtr-b{width:62px;height:62px}.gtc.rv .gtr-b svg{width:22px}.gtc.rv .gtc-t b{font-size:1.1rem;margin:.25rem 0 .1rem}.gtc.rv p{font-size:.85rem}.gtc.rv a{display:none}
.gtc-i{font:italic 700 1.05rem/1 Georgia,serif;width:34px;height:34px;margin-left:.4rem;border-radius:50%;border:2px solid #ffe2a0;background:#d9a441;color:#22073f;cursor:pointer;vertical-align:middle}.gtc-d{margin:auto;border:2px solid #d9a441;border-radius:22px;padding:0;width:min(44rem,94vw);max-height:86vh;background:linear-gradient(165deg,#4a1c86,#170530 60%);color:#fff;font-family:Inter,system-ui,sans-serif}.gtc-d::backdrop{background:rgba(8,0,24,.75)}.gtc-d>div{padding:1.2rem 1.2rem 1.5rem;position:relative}.gtc-d h2{margin:0 2.6rem .5rem 0;font:700 1.35rem/1.2 Cinzel,Georgia,serif;color:#ffe2a0}.gtc-d p{margin:0 0 .8rem;line-height:1.5;color:#fff}.gtc-d a{display:inline-block;margin-top:1rem;color:#ffe2a0}.gtc-x{position:absolute;right:.8rem;top:.8rem;width:40px;height:40px;border-radius:50%;border:1px solid #d9a441;background:#22073f;color:#fff;font-size:1rem;cursor:pointer}.gtc-d li{display:flex;align-items:center;gap:.55rem}.gtc-d li img{width:30px;height:30px;border-radius:50%}.gtc-p{grid-column:1/-1;border-top:1px solid rgba(217,164,65,.5);padding-top:.7rem}.gtc-p h3{margin:0 0 .5rem;font:700 1rem/1.2 Cinzel,Georgia,serif;color:#ffe2a0}.gtc-p ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:.45rem .8rem}.gtc .gtc-p li,.gtc-d .gtc-p li{display:flex;align-items:center;gap:.55rem;margin:0;font-size:1rem;line-height:1.25;color:#fff}.gtc-p time{flex:none;min-width:3.5rem;font-weight:700;color:#ffd777;font-variant-numeric:tabular-nums}.gtc .gtc-p img,.gtc-p li i{flex:none;width:30px;height:30px;border-radius:50%;object-fit:cover;display:grid;place-items:center;font-style:normal;font-size:1.15rem}
.gtc-f{overflow:hidden;margin:0 -12px 0 0;padding:.15rem 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent)}.gtc-p .gtc-f ul{display:flex;width:max-content;gap:0;animation:gtcf 60s linear infinite;will-change:transform}.gtc-f:hover ul,.gtc-f:active ul{animation-play-state:paused}.gtc-p .gtc-f li{flex:none;margin:0 .7rem 0 0;padding:.4rem 1rem .4rem .7rem;border-radius:999px;background:rgba(255,255,255,.1);border:1px solid rgba(255,215,119,.5);white-space:nowrap}.gtc-p .gtc-f time{min-width:0}@keyframes gtcf{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.gtc-o{grid-column:1/-1;border-top:1px solid rgba(217,164,65,.5);padding-top:.8rem}.gtc-o[hidden]{display:none}
.gtc:not(.rv){animation:gtcp 2.4s ease-in-out infinite}.gtc:not(.rv)::before{content:"";position:absolute;inset:-7px;border-radius:30px;border:3px solid #ffd777;pointer-events:none;animation:gtca 2.4s ease-out infinite}.gtc:not(.rv) .gtr-b::after{content:"";position:absolute;inset:-4px;border-radius:50%;border:3px solid #ffd777;pointer-events:none;animation:gtro 2.4s ease-out infinite}
@keyframes gtcp{0%,100%{transform:scale(1);box-shadow:0 9px 0 #12032a,0 22px 36px rgba(0,0,0,.5),0 0 14px 2px rgba(255,199,89,.35),inset 0 2px 0 rgba(255,255,255,.35)}45%{transform:scale(1.018);box-shadow:0 9px 0 #12032a,0 22px 36px rgba(0,0,0,.5),0 0 44px 12px rgba(255,199,89,.8),inset 0 2px 0 rgba(255,255,255,.35)}}
@keyframes gtca{0%,30%{transform:scale(.99);opacity:0}45%{opacity:.9}100%{transform:scale(1.035);opacity:0}}
@media(max-width:560px){.gtc:not(.rv){grid-template-columns:1fr auto;gap:.7rem;padding:12px 16px 16px 14px;width:calc(100% - 4px)}.gtc:not(.rv)>img{grid-column:1/-1;width:100%;height:200px;object-position:50% 40%}}
@media(prefers-reduced-motion:reduce){.gtc-ar i,.gtr *,.gtc,.gtc::before,.gtc .gtr-b::after,.gtc-f ul{animation:none!important}.gtc-f{overflow-x:auto}}.gtr.gtr-x{opacity:0;pointer-events:none;visibility:hidden}@media print{.gtr{display:none}}`;document.head.appendChild(c);
var d=document.createElement("div");d.className="gtr";d.innerHTML='<span class="gtr-o"></span><span class="gtr-o"></span><button class="gtr-b" type="button"><span><svg class="i1" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg><svg class="i2" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h4.2v14H6zM13.8 5H18v14h-4.2z"/></svg></span></button><a class="gtr-l" href="/radio"><b>Rádio Genial</b><small><i></i><span></span></small></a>';
var mete=function(){document.body.appendChild(d);var b=d.querySelector("button"),t=d.querySelector("small span");b.addEventListener("click",function(){R.troca("botao")});
 R.ouve(function(){d.classList.toggle("on",on);b.setAttribute("aria-label",on?"Parar a Rádio Genial":"Ouvir a Rádio Genial");t.textContent=R.falha?"Sem ligação. Tente outra vez":on&&G&&G[i]?G[i].t:"No ar · toque para ouvir"})};
document.body?mete():document.addEventListener("DOMContentLoaded",mete);
/* ---- cartão: página inicial (antes do «O meu dia») e índice da Revista ---- */
function cartao(){var rev=document.getElementById("revista"),alvo=rev?document.querySelector("#indice .corpo"):/^\/(index(\.html)?)?$/.test(location.pathname)&&document.getElementById("meudia");if(!alvo||document.querySelector(".gtc"))return;
var k=document.createElement("section");k.className="gtc"+(rev?" rv":"");k.setAttribute("aria-label","Rádio Genial");k.innerHTML='<img src="/radio-som/estudio-mini.jpg" alt="" width="512" height="480" loading="lazy"><div class="gtc-t"><span class="gtc-ar"><i></i><em></em></span><b>Rádio Genial</b><p></p><a href="/radio">Abrir a rádio</a></div><button type="button" class="gtr-b"><span>'+d.querySelector(".gtr-b>span").innerHTML+'</span></button>'+(rev?"":'<div class="gtc-p" hidden><h3>Nas próximas horas <button type="button" class="gtc-i" aria-label="Ver a programação toda">i</button></h3><div class="gtc-f"><ul></ul></div></div><div class="gtc-o" hidden></div>');
var pr=k.querySelector(".gtc-p"),dl;
if(pr)pr.querySelector(".gtc-i").onclick=function(){if(!dl){dl=document.createElement("dialog");dl.className="gtc-d";dl.innerHTML='<div><button type="button" class="gtc-x" aria-label="Fechar">✕</button><h2>A programação da Rádio Genial</h2><p>Horas do seu país. A cada hora certa, o sinal e as novidades da Joana. Entre os signos: mensagens do Mestre Alberto, música, o Almanaque e sketches.</p><div class="gtc-p"><ul></ul></div><a href="/radio">Abrir a rádio</a></div>';document.body.appendChild(dl);dl.onclick=function(e){if(e.target===dl||e.target.className=="gtc-x")dl.close()}}enche(dl.querySelector("ul"),proximas(24,4));if(dl.showModal)dl.showModal();else dl.setAttribute("open","")};var fx="";function lista(){var L=proximas(7,7),q=L.map(function(x){return(x[0]?new Date(x[0]).toISOString().slice(11,16):"")+x[2]}).join("|"),u=pr.querySelector("ul");if(!L.length||q==fx)return;fx=q;enche(u,L);
[].slice.call(u.children).forEach(function(x){var y=x.cloneNode(true);y.setAttribute("aria-hidden","true");u.appendChild(y)});u.style.animationDuration=Math.max(24,Math.round(u.scrollWidth/2/42))+"s"}
function enche(u,L){if(!L.length)return;u.innerHTML="";L.forEach(function(x){var i=document.createElement("li");i.innerHTML="<time></time>"+(x[1]?"<i>"+x[1]+"</i>":'<img src="/signos/'+("0"+x[3]).slice(-2)+'.webp" alt="" width="30" height="30" loading="lazy">')+"<span></span>";i.querySelector("time").textContent=x[0]?new Date(x[0]).toLocaleTimeString("pt-PT",{hour:"2-digit",minute:"2-digit"}):"Agora";i.querySelector("span").textContent=x[2];u.appendChild(i)});pr.hidden=false}
if(pr){var vi=function(){carrega().then(lista).catch(function(){});setInterval(lista,60000)};if("IntersectionObserver" in window){var ob=new IntersectionObserver(function(e){if(e[0].isIntersecting){ob.disconnect();vi()}},{rootMargin:"300px"});ob.observe(k)}else vi()}
rev?alvo.insertBefore(k,alvo.firstChild):alvo.parentNode.insertBefore(k,alvo);if("IntersectionObserver" in window)new IntersectionObserver(function(e){d.classList.toggle("gtr-x",e[0].isIntersecting)}).observe(k);k.querySelector("button").addEventListener("click",function(e){e.stopPropagation();R.troca(rev?"revista":"cartao")});
R.ouve(function(){k.classList.toggle("on",on);k.querySelector("button").setAttribute("aria-label",on?"Parar a Rádio Genial":"Ouvir a Rádio Genial");k.querySelector("em").textContent=on?"Está a ouvir":"No ar";k.querySelector("p").textContent=R.falha?"Sem ligação. Toque outra vez.":on&&G&&G[i]?(G[i].s&&G[i].tipo!="hor"?G[i].s+": ":"")+G[i].t:"O horóscopo dos 12 signos, a voz do Mestre Alberto e música calma, 24 horas por dia."});
if(!rev)ola(k.querySelector(".gtc-o"));
if(rev){document.documentElement.classList.add("gtr-rev");var s=document.querySelector(".leitura-barra span");if(s){var q=document.createElement("button");q.type="button";s.insertBefore(q,s.firstChild);q.addEventListener("click",function(e){e.stopPropagation();R.troca("revista")});R.ouve(function(){q.textContent=on?"⏸ Rádio":"📻 Rádio";q.setAttribute("aria-pressed",on?"true":"false")})}}}
document.readyState=="loading"?document.addEventListener("DOMContentLoaded",cartao):cartao()}
/* quem liga a rádio e quanto tempo ouve (ele, 17/12): o clique (botão, cartão, página ou revista), o sítio de onde a pessoa veio, o país e o aparelho; depois, um sinal aos 10 s e de minuto a minuto de som. O nome só vai se a pessoa o escreveu (ola) */
(function(){R.nome=R.nome||function(){};if(PAI)return;if(navigator.webdriver){manda=clique=function(){};return}var sg=0,u=0,ja=false,s="",c=0,de="";
function le(k){try{return sessionStorage.getItem(k)||""}catch(e){return ""}}function poe_(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}
s=le("gtrs");ja=!!s;if(!s)s=Math.random().toString(36).slice(2,12);c=+le("gtrc")||0;de=le("gtro");
if(!de){try{var h=document.referrer?new URL(document.referrer).hostname:"";if(h&&!/(^|\.)genialtarot\.com$/.test(h))de=h}catch(e){}if(de)poe_("gtro",de)}
function envia(o){o.s=s;o.c=c;try{navigator.sendBeacon("/api/vivo/radio",JSON.stringify(o))}catch(e){}}
clique=function(onde){c++;sg=0;ja=false;poe_("gtrs",s);poe_("gtrc",c);var g=null;try{g=JSON.parse(le("gt_marca")||"null")}catch(e){}envia({nome:lk("gt_nome"),vip:lk("gt_nome")&&lk("vip-entrou")?1:0,v_:lk("gt_vivo"),q:onde,p:location.pathname.slice(0,60),origem:de,marca:g?String(g[0]).slice(0,20):"",k:g?String(g[1]||"").slice(0,40):""})};
R.nome=function(n){envia(n?{nome:n,vip:lk("vip-entrou")?1:0,v_:lk("gt_vivo")}:{apaga:1,v_:lk("gt_vivo")})};
manda=function(fim){var n=Math.round(sg);if(n<1&&fim!==1)return;sg=0;ja=true;poe_("gtrs",s);envia(fim===1?{n:n,f:1}:{n:n})};
a.addEventListener("timeupdate",function(){var t=a.currentTime,d=t-u;u=t;if(d>0&&d<5)sg+=d;if(sg>=(ja?60:10))manda()});
addEventListener("pagehide",function(){if(ja&&sg>=5)manda()})})();
/* quem já vinha a ouvir continua na página seguinte, se o navegador deixar */
try{if(!PAI&&sessionStorage.getItem("gtradio")){var volta=true,ev=["pointerup","keydown"],toque=function(e){ev.forEach(function(n){removeEventListener(n,toque,true)});if(!on&&volta&&!(e.target&&e.target.closest&&e.target.closest(".gtr,.gtc,#b,.leitura-barra,a")))liga()};
ev.forEach(function(n){addEventListener(n,toque,true)});liga();addEventListener("pageshow",function(e){if(e.persisted&&!on&&sessionStorage.getItem("gtradio")){volta=true;liga()}});R.ouve(function(){if(on&&!a.paused)volta=false})}}catch(e){}
})();
