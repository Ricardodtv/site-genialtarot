/* 🃏 Tiragens vivas (02/12/2026, pedido dele: «caixas mais bonitas e a página mais interactiva» na Tiragem do Amor, depois
   «aplica a mesma interactividade em todos os tipos de tiragens» + «um som bonito ao virar as cartas, o mesmo das outras viragens»).
   Uma só peça para todas as /tiragem-*: o texto continua TODO no HTML (o Google lê o mesmo); isto só dá a forma.
   · as posições (<ul> com <li><b>N. Nome</b> — texto) → cartas com o verso GT, na forma da tiragem, que se viram ao toque
   · o «Um exemplo» → as cartas verdadeiras do exemplo (EX, abaixo: só as que o texto da página nomeia)
   · perguntas frequentes em acordeão; caixas com moldura e a aparecer ao descer
   · som ao virar = window.somVirar do /som-monte.js (o do Escolha um Monte: swish + sininho, volume baixo, respeita «menos movimento»)
   · nas tiragens que já têm mesa própria (em cruz, Templo de Afrodite) só acrescenta o som e as caixas. */
(function () {
  var V = "/cartas/verso-gt.webp", M = "/cartas/menores/";
  var pag = location.pathname.replace(/\.html$/, "").replace(/\/$/, "").split("/").pop();
  var FORMA = { "tiragem-do-amor": "amor", "tiragem-cruz-celta": "celta", "tiragem-ferradura": "ferradura", "tiragem-carta-do-dia": "uma" };
  var EX = {
    "tiragem-do-amor": [["1. Você", M + "queen-of-cups.webp", "Rainha de Copas"], ["2. A outra pessoa", M + "knight-of-wands.webp", "Cavaleiro de Paus"], ["3. O que os une", "/cartas/19-o-sol.webp", "O Sol"], ["4. O que os afasta", M + "seven-of-swords.webp", "Sete de Espadas"], ["5. O caminho", "/cartas/20-o-julgamento.webp", "O Julgamento"]],
    "tiragem-carta-do-dia": [["A energia do dia", M + "four-of-swords.webp", "Quatro de Espadas"]],
    "tiragem-cruz-celta": [["1. A situação", M + "two-of-cups.webp", "Dois de Copas"], ["2. O desafio", M + "five-of-swords.webp", "Cinco de Espadas"], ["3. A base", M + "page-of-cups.webp", "Pajem de Copas"], ["9. Esperanças e medos", M + "eight-of-swords.webp", "Oito de Espadas"], ["10. O desfecho", "/cartas/14-a-temperanca.webp", "A Temperança"]],
    "tiragem-ferradura": [["1. O passado", M + "three-of-wands.webp", "Três de Paus"], ["2. O presente", M + "ace-of-pentacles.webp", "Ás de Ouros"], ["4. O conselho", "/cartas/09-o-eremita.webp", "O Eremita"], ["6. Os obstáculos", M + "nine-of-swords.webp", "Nove de Espadas"], ["7. O desfecho", M + "six-of-wands.webp", "Seis de Paus"]],
    "tiragem-sim-ou-nao": [["1. A resposta", "/cartas/19-o-sol.webp", "O Sol"], ["2. O que ajuda", M + "six-of-cups.webp", "Seis de Copas"], ["3. O que trava", M + "four-of-pentacles.webp", "Quatro de Ouros"]],
    "tiragem-tres-cartas": [["1. Passado", M + "five-of-pentacles.webp", "Cinco de Ouros"], ["2. Presente", M + "eight-of-pentacles.webp", "Oito de Ouros"], ["3. Futuro", M + "ten-of-pentacles.webp", "Dez de Ouros"]]
  };
  var st = document.createElement("style"); st.textContent = ".cartao{position:relative;overflow:hidden;transition:transform .35s,box-shadow .35s;border:1px solid transparent;\n  background:linear-gradient(160deg,oklch(0.29 0.09 265),oklch(0.20 0.07 272)) padding-box,linear-gradient(135deg,oklch(0.85 0.13 88 / .8),oklch(0.62 0.17 330 / .5) 40%,oklch(0.72 0.13 255 / .4) 70%,oklch(0.85 0.13 88 / .8)) border-box}\n.cartao::before{content:\"\";position:absolute;inset:-40% -10% auto auto;width:22rem;height:22rem;border-radius:50%;pointer-events:none;background:radial-gradient(circle,oklch(0.65 0.2 0 / .18),transparent 65%)}\n.cartao:hover{transform:translateY(-3px);box-shadow:0 28px 70px #000a,0 0 40px oklch(0.65 0.2 0 / .18)}\n.cartao.texto h2{display:flex;align-items:center;gap:.6rem}\n.cartao.texto h2::before{content:\"♥\";flex:none;display:grid;place-items:center;width:2.2rem;height:2.2rem;border-radius:50%;font-size:1rem;color:oklch(0.22 0.06 270);background:var(--grad-ouro);box-shadow:0 0 18px oklch(0.85 0.13 88 / .45)}\n.av-rev{opacity:0;transform:translateY(24px);transition:opacity .7s,transform .7s}.av-rev.av-vis{opacity:1;transform:none}\n/* as 5 posições: cartas em cruz que se viram */\n.av-mesa{--w:8.5rem;display:flex;flex-wrap:wrap;gap:.8rem;justify-content:center;align-items:flex-start;margin:1rem 0 .4rem}.av-mesa .av-c{width:var(--w)}.av-mesa[data-forma=amor]{display:grid;grid-template-columns:repeat(3,var(--w));grid-template-areas:\". c5 .\" \"c1 c3 c2\" \". c4 .\"}.av-mesa[data-forma=celta]{--w:6.6rem;display:grid;grid-template-columns:repeat(4,var(--w));grid-template-areas:\". c5 . c10\" \"c4 c1 c6 c9\" \". c3 . c8\" \". . . c7\";gap:.7rem 1.1rem}.av-mesa[data-forma=celta] .av-c[data-n=\"2\"]{grid-area:c1;z-index:2;transform:rotate(90deg) scale(.78);transition:transform .6s}.av-mesa[data-forma=ferradura]{--w:6.8rem;gap:.6rem}.av-mesa[data-forma=ferradura] .av-c{margin-top:calc(var(--d,0) * 2.2rem)}.av-mesa[data-forma=uma]{--w:10rem}\n.av-c{perspective:900px;cursor:pointer;aspect-ratio:3/5;border:0;padding:0;background:none;font:inherit;color:inherit}\n.av-c .in{position:relative;display:block;width:100%;height:100%;transition:transform .7s cubic-bezier(.2,.8,.2,1);transform-style:preserve-3d}\n.av-c.virada .in{transform:rotateY(180deg)}\n.av-c .f,.av-c .t{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:.8rem;overflow:hidden;border:2px solid oklch(0.85 0.13 88 / .8);box-shadow:0 10px 28px #0009}\n.av-c .f img{width:100%;height:100%;object-fit:cover;display:block}\n.av-c .f b{position:absolute;left:50%;bottom:.5rem;transform:translateX(-50%);display:grid;place-items:center;width:2rem;height:2rem;border-radius:50%;font-family:var(--titulo);color:oklch(0.22 0.06 270);background:var(--grad-ouro);box-shadow:0 0 14px oklch(0.85 0.13 88 / .6)}\n.av-c .t{transform:rotateY(180deg);display:flex;flex-direction:column;justify-content:center;gap:.35rem;padding:.6rem;text-align:center;background:linear-gradient(160deg,oklch(0.42 0.15 350),oklch(0.24 0.09 290))}\n.av-c .t strong{font-family:var(--titulo);font-size:.92rem;color:var(--ouro);line-height:1.15}\n.av-c .t span{font-size:.74rem;line-height:1.3;color:var(--lavanda)}\n.av-c:not(.virada) .f{animation:av-brilho 2.8s ease-in-out infinite}\n.av-c:hover .in{box-shadow:none}.av-c:not(.virada):hover .in{transform:translateY(-6px) rotate(-1.5deg)}\n@keyframes av-brilho{50%{box-shadow:0 10px 28px #0009,0 0 26px oklch(0.85 0.13 88 / .55)}}\n.av-dica{text-align:center;font-size:.85rem;color:var(--suave);margin:.2rem 0 1rem}\n.av-dica button{font:inherit;font-weight:700;color:var(--ouro);background:none;border:1px solid oklch(0.85 0.13 88 / .5);border-radius:999px;padding:.25rem .8rem;cursor:pointer;margin-left:.4rem}\n/* o exemplo com as cartas verdadeiras */\n.av-ex{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin:.8rem 0 1rem}\n.av-ex .av-c{width:6.4rem}\n.av-ex .av-c .t{padding:0}.av-ex .av-c .t img{width:100%;height:100%;object-fit:cover}\n.av-ex figcaption{font-size:.72rem;text-align:center;color:var(--suave);margin-top:.3rem;font-weight:700;letter-spacing:.04em}\n.av-ex figure{margin:0}\n/* perguntas: acordeão */\n.av-q h3{cursor:pointer;margin:.6rem 0 0;padding:.85rem 2.6rem .85rem 1rem;border-radius:1rem;background:var(--vidro);border:1px solid var(--borda);position:relative;font-size:1.02rem;transition:border-color .25s,background .25s}\n.av-q h3::after{content:\"+\";position:absolute;right:1rem;top:50%;transform:translateY(-50%);font-size:1.4rem;color:var(--ouro);transition:transform .3s}\n.av-q h3:hover{border-color:var(--ouro)}\n.av-q h3.aberta{background:oklch(0.85 0.13 88 / .1);border-color:oklch(0.85 0.13 88 / .6)}.av-q h3.aberta::after{transform:translateY(-50%) rotate(45deg)}\n.av-q h3+p{max-height:0;overflow:hidden;opacity:0;margin:0;padding:0 1rem;transition:max-height .45s,opacity .45s,padding .45s}\n.av-q h3.aberta+p{max-height:20rem;opacity:1;padding:.7rem 1rem .4rem}\n/* outras tiragens: pastilhas com brilho */\n.ligas a{transition:transform .25s,box-shadow .25s,border-color .25s,background .25s}\n.ligas a:hover{transform:translateY(-3px);background:oklch(0.85 0.13 88 / .12);box-shadow:0 8px 24px oklch(0.85 0.13 88 / .25)}\n.cta{transition:transform .25s,box-shadow .25s;animation:av-pulsa 2.4s infinite}.cta:hover{transform:scale(1.05)}\n@keyframes av-pulsa{0%{box-shadow:0 0 0 0 oklch(0.85 0.13 88 / .6)}70%{box-shadow:0 0 0 14px oklch(0.85 0.13 88 / 0)}100%{box-shadow:0 0 0 0 oklch(0.85 0.13 88 / 0)}}\n@media (max-width:30rem){.av-mesa{--w:6.3rem;gap:.5rem}.av-mesa[data-forma=celta]{--w:4.3rem;gap:.45rem .7rem}.av-mesa[data-forma=ferradura]{--w:4.2rem;gap:.35rem}.av-mesa[data-forma=ferradura] .av-c{margin-top:calc(var(--d,0) * 1.3rem)}.av-mesa[data-forma=celta] .av-c .t span,.av-mesa[data-forma=ferradura] .av-c .t span{display:none}.av-mesa[data-forma=uma]{--w:8rem}.av-c .t span{font-size:.66rem}.av-ex .av-c{width:5.4rem}}\n@media (prefers-reduced-motion:reduce){.av-rev{opacity:1;transform:none}.cta,.av-c .f{animation:none}.av-c .in{transition:none}}"; st.textContent += ".av-leg{display:none}.av-mesa[data-forma=celta]+.av-leg{display:block;min-height:3.2rem;margin:.8rem auto 0;max-width:30rem;padding:.6rem .9rem;border-radius:.9rem;text-align:center;background:oklch(0.85 0.13 88 / .08);border:1px solid oklch(0.85 0.13 88 / .35);color:var(--lavanda)}.av-mesa[data-forma=celta]+.av-leg strong{display:block;font-family:var(--titulo);color:var(--ouro)}.av-mesa[data-forma=celta]+.av-leg:empty::before{content:'Toque numa carta: o significado aparece aqui.';color:var(--suave);font-size:.85rem}.av-c .t .nn,.av-leg .nn{display:none}@media (max-width:40rem){.av-mesa[data-forma=ferradura]{flex-wrap:nowrap;gap:.25rem}.av-mesa[data-forma=ferradura] .av-c{width:calc((100% - 1.5rem) / 7);margin-top:calc(var(--d,0) * .9rem)}.av-mesa[data-forma=celta]{grid-template-columns:repeat(4,minmax(0,1fr));max-width:19rem;margin-left:auto;margin-right:auto;gap:.4rem .6rem}.av-mesa[data-forma=celta] .av-c{width:100%}.av-mesa[data-forma=celta] .av-c .t span,.av-mesa[data-forma=ferradura] .av-c .t span{display:none}.av-mesa[data-forma=celta] .av-c .t strong,.av-mesa[data-forma=ferradura] .av-c .t strong{display:none}.av-mesa[data-forma=celta] .av-c .t .nn,.av-mesa[data-forma=ferradura] .av-c .t .nn{display:block;font:700 1.3rem var(--titulo);font-style:normal;color:var(--ouro)}.av-mesa[data-forma=celta] .av-c .t,.av-mesa[data-forma=ferradura] .av-c .t{padding:.2rem}.av-mesa[data-forma=ferradura] .av-c .f b{width:1.3rem;height:1.3rem;font-size:.7rem;bottom:.25rem}.av-leg{display:block;min-height:3.2rem;margin:.6rem auto 0;max-width:22rem;padding:.6rem .9rem;border-radius:.9rem;text-align:center;background:oklch(0.85 0.13 88 / .08);border:1px solid oklch(0.85 0.13 88 / .35);font-size:.9rem;color:var(--lavanda)}.av-leg:empty::before{content:'Toque numa carta: o significado aparece aqui.';color:var(--suave);font-size:.82rem}.av-leg strong{display:block;font-family:var(--titulo);color:var(--ouro)}}"; st.textContent += ".av-dia{text-align:center}.av-dia-et{font-size:.78rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--ouro);margin:0}.av-dia-par{display:flex;gap:1.2rem;justify-content:center;align-items:flex-start;margin:1rem auto .6rem;max-width:26rem}.av-dia-f{flex:1;margin:0;max-width:12rem}.av-dia-f figcaption{font-size:.8rem;font-weight:700;color:var(--suave);margin-top:.45rem}.av-dia-c{width:100%}.av-dia-c .t{padding:0}.av-dia-c .t img{width:100%;height:100%;object-fit:cover}.av-dia-c.a-girar .in{animation:av-gira 1.2s cubic-bezier(.3,.7,.2,1)}@keyframes av-gira{0%{transform:rotateY(0) scale(1)}50%{transform:rotateY(540deg) scale(1.12)}100%{transform:rotateY(900deg) scale(1)}}.av-dia-viva{opacity:0;transform:translateY(12px);transition:opacity .8s,transform .8s}.av-dia-viva.av-vis{opacity:1;transform:none}.av-dia-txt{max-width:40rem;margin:0 auto;text-align:left}.av-dia-txt .chave{font-family:var(--titulo);font-size:1.5rem;color:var(--ouro);text-align:center;margin:.4rem 0}.av-dia-ch{text-align:center;font-weight:700;color:var(--azul-claro);margin:0 0 .6rem}.av-dia-txt p{font-size:1.05rem}.av-dia-bt{font:inherit;font-weight:800;color:oklch(0.22 0.06 270);background:var(--grad-ouro);border:0;border-radius:999px;padding:.8rem 1.5rem;cursor:pointer;animation:av-pulsa 2.4s infinite}"; document.head.appendChild(st);
  // o som: o mesmo das outras viragens do site
  if (!window.somVirar) { var sm = document.createElement("script"); sm.src = "/som-monte.js"; sm.defer = true; document.head.appendChild(sm); }
  var nVira = 0;
  function som() { try { window.somVirar && window.somVirar(nVira++ % 3); } catch (e) {} }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function carta(n, tras, lbl) {
    var b = document.createElement("button"); b.type = "button"; b.className = "av-c"; b.setAttribute("aria-label", lbl); if (n) b.dataset.n = n;
    b.innerHTML = '<span class="in"><span class="f"><img src="' + V + '" alt="" loading="lazy">' + (n ? "<b>" + n + "</b>" : "") + '</span><span class="t">' + tras + "</span></span>";
    b.addEventListener("click", function () { b.classList.toggle("virada"); if (b.classList.contains("virada")) som(); });
    return b;
  }
  function vira(cs, dt, abrir) { [].forEach.call(cs, function (c, i) { setTimeout(function () { var antes = c.classList.contains("virada"); c.classList.toggle("virada", abrir); if (abrir && !antes) som(); }, i * dt); }); }
  // 1) as posições
  [].some.call(document.querySelectorAll(".cartao ul"), function (ul) {
    var lis = [].filter.call(ul.children, function (li) { var b = li.querySelector("b"); return b && /^\s*\d+\./.test(b.textContent); });
    if (!lis.length || lis.length !== ul.children.length) return false;
    var forma = FORMA[pag] || "linha", mesa = document.createElement("div"); mesa.className = "av-mesa"; mesa.dataset.forma = forma;
    var meio = (lis.length - 1) / 2, leg = document.createElement("p"); leg.className = "av-leg"; leg.setAttribute("aria-live", "polite");
    lis.forEach(function (li, i) {
      var b = li.querySelector("b"), n = i + 1, t = b.textContent.replace(/^\s*\d+\.\s*/, ""), d = li.textContent.replace(b.textContent, "").replace(/^\s*—\s*/, "");
      var c = carta(n, "<em class=\"nn\">" + n + "</em><strong>" + n + ". " + esc(t) + "</strong><span>" + esc(d) + "</span>", "Posição " + n + ": " + t + " — tocar para virar");
      if (forma === "amor" || forma === "celta") c.style.gridArea = (forma === "celta" && n === 2) ? "c1" : "c" + n;
      c.addEventListener("click", function () { if (c.classList.contains("virada")) leg.innerHTML = c.querySelector(".t").innerHTML; });
      if (forma === "ferradura") c.style.setProperty("--d", (meio - Math.abs(i - meio)).toFixed(2));
      mesa.appendChild(c);
    });
    var dica = document.createElement("p"); dica.className = "av-dica";
    dica.innerHTML = (lis.length > 1 ? "Toque em cada carta para ver o que significa a posição." : "Toque na carta para a virar.") + '<button type="button">' + (lis.length > 1 ? "Virar todas" : "Virar") + "</button>";
    dica.querySelector("button").onclick = function () { var cs = mesa.querySelectorAll(".av-c"); vira(cs, 180, ![].every.call(cs, function (c) { return c.classList.contains("virada"); })); };
    ul.style.display = "none"; ul.parentNode.insertBefore(mesa, ul); ul.parentNode.insertBefore(leg, ul); ul.parentNode.insertBefore(dica, ul);
    return true;
  });
  // 2) o exemplo
  if (EX[pag]) [].some.call(document.querySelectorAll(".cartao h2"), function (h) {
    if (!/exemplo/i.test(h.textContent)) return false;
    var box = document.createElement("div"); box.className = "av-ex";
    EX[pag].forEach(function (x) {
      var f = document.createElement("figure"), c = carta(x[0].replace(/\D.*$/, ""), '<img src="' + x[1] + '" alt="' + esc(x[2]) + '" loading="lazy">', x[0] + ": " + x[2]);
      f.appendChild(c); var fc = document.createElement("figcaption"); fc.textContent = x[0]; f.appendChild(fc); box.appendChild(f);
    });
    var dica = document.createElement("p"); dica.className = "av-dica"; dica.innerHTML = 'Vire as cartas do exemplo.<button type="button">Revelar a tiragem</button>';
    dica.querySelector("button").onclick = function () { vira(box.querySelectorAll(".av-c"), 260, true); };
    h.parentNode.insertBefore(box, h.nextSibling); h.parentNode.insertBefore(dica, box);
    return true;
  });
  // 3) as mesas próprias (em cruz, Templo de Afrodite): o som quando cada lugar abre
  if ("MutationObserver" in window) [].forEach.call(document.querySelectorAll(".lugar"), function (l) {
    new MutationObserver(function () { var a = l.classList.contains("aberta"); if (a && !l._av) som(); l._av = a; }).observe(l, { attributes: true, attributeFilter: ["class"] });
  });
  // 4) perguntas frequentes → acordeão (a primeira aberta)
  [].forEach.call(document.querySelectorAll(".cartao.texto"), function (s) {
    var h = s.querySelector("h2"); if (!h || !/perguntas/i.test(h.textContent)) return;
    var qs = [].filter.call(s.querySelectorAll("h3"), function (q) { var p = q.nextElementSibling; return p && p.tagName === "P"; });
    if (!qs.length) return; s.classList.add("av-q");
    qs.forEach(function (q, i) { q.setAttribute("role", "button"); q.tabIndex = 0; if (!i) q.classList.add("aberta");
      var t = function () { q.classList.toggle("aberta"); }; q.addEventListener("click", t);
      q.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); t(); } }); });
  });
  // 5) as caixas aparecem ao descer
  if ("IntersectionObserver" in window && !(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("av-vis"); io.unobserve(e.target); } }); }, { threshold: .05 });
    [].forEach.call(document.querySelectorAll(".cartao"), function (c) { if (c.getBoundingClientRect().top > innerHeight) { c.classList.add("av-rev"); io.observe(c); } });
  }

  // 6) /tiragem-carta-do-dia (02/12, ele: «a carta do dia para girar e dar uma explicação, e ao lado a mesma carta viva para carregar e
  //    ouvir»). A MESMA carta para toda a gente no mesmo dia (dia de Lisboa → uma das 78); o texto é o da página da carta (cartas-dia.json,
  //    tirado das 78 páginas — nada inventado); a carta viva é a do Tarot Vivo (/cartas-vivas, tarot-vivo.js).
  if (pag === "tiragem-carta-do-dia") (function () {
    var alvo = document.querySelector(".cartao.texto"); if (!alvo) return;
    var hoje = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Lisbon" }).format(new Date());
    var dataPT = new Intl.DateTimeFormat("pt-PT", { timeZone: "Europe/Lisbon", weekday: "long", day: "numeric", month: "long" }).format(new Date());
    var sec = document.createElement("section"); sec.className = "cartao av-dia"; sec.id = "carta-de-hoje";
    sec.innerHTML = '<p class="av-dia-et">✨ ' + esc(dataPT) + '</p><h2>A carta de hoje</h2><p class="av-dica">A mesma carta para todos os que nos visitam hoje. Toque nela para a revelar.</p>'
      + '<div class="av-dia-par"><figure class="av-dia-f"><button type="button" class="av-c av-dia-c" aria-label="Revelar a carta de hoje"><span class="in"><span class="f"><img src="' + V + '" alt=""></span><span class="t"></span></span></button><figcaption>A carta</figcaption></figure>'
      + '<figure class="av-dia-f av-dia-viva" hidden></figure></div><div class="av-dia-txt" aria-live="polite"></div>'
      + '<p class="av-dica"><button type="button" class="av-dia-bt">✨ Revelar a carta de hoje</button></p>';
    alvo.parentNode.insertBefore(sec, alvo);
    var C = null, c = sec.querySelector(".av-dia-c");
    fetch("/cartas-dia.json").then(function (r) { return r.json(); }).then(function (L) {
      var h = 0; for (var i = 0; i < hoje.length; i++) h = (h * 31 + hoje.charCodeAt(i) * 7 + 13) % 1000003;
      C = L[(h * 2654435761 % 4294967296) % L.length];
      c.querySelector(".t").innerHTML = '<img src="' + C.i + '" alt="' + esc(C.n) + ', a carta de hoje">';
    }).catch(function () { sec.remove(); });
    function revelar() {
      if (!C || c.classList.contains("virada")) return;
      c.classList.add("a-girar"); som();
      setTimeout(function () { c.classList.add("virada"); som(); }, 650);
      setTimeout(function () {
        sec.querySelector(".av-dia-txt").innerHTML = '<p class="chave">' + esc(C.n) + '</p>' + (C.c ? '<p class="av-dia-ch">' + esc(C.c) + '</p>' : "") + '<p>' + esc(C.t) + '</p><p><a href="/' + C.s + '">Tudo sobre ' + esc(C.n) + ' →</a></p>';
        var v = sec.querySelector(".av-dia-viva");
        v.innerHTML = '<div class="tv-q"><span class="tv-selo">VIVA</span><video class="tv-v" data-src="/cartas-vivas/' + C.s + '.mp4" poster="/cartas-vivas/' + C.s + '.jpg" muted loop playsinline preload="none" aria-label="A carta viva: ' + esc(C.n) + '"></video><button class="tv-som" type="button">🔊 Ouvir a carta</button></div><figcaption>A carta viva ✨</figcaption>';
        v.hidden = false; v.classList.add("av-vis");
        var liga = function () { window.tarotVivoLiga && window.tarotVivoLiga(v.querySelector("video")); };
        if (window.tarotVivoLiga) liga(); else { var t = document.createElement("script"); t.src = "/tarot-vivo.js"; t.onload = liga; document.head.appendChild(t); }
        sec.querySelector(".av-dia-bt").parentNode.hidden = true;
      }, 1500);
    }
    c.addEventListener("click", function (e) { e.stopImmediatePropagation(); revelar(); }, true);
    sec.querySelector(".av-dia-bt").onclick = revelar;
  })();
})();
