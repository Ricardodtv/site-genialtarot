/* id-pagina.js — 29/11/2026, pedido dele (carregado pelo vivo.js em todas as páginas):
   1) código fixo e DISCRETO no fundo da página («GT·0417»): ele tira uma foto e eu sei qual é a página
      (registo codigos-paginas.json; «python3 codigos-paginas.py 417» diz qual é);
   2) SEO: nas páginas que não declaram o caminho ao Google (BreadcrumbList), declara-o com os passos que o menu.js
      já mostra no topo («Início › Tema › Página»). Na página inicial não há caminho. */
(function () {
  if (window.__idPagina) return; window.__idPagina = 1;
  var p = location.pathname.replace(/^\/+/, "").replace(/\.html$/, "").replace(/\/index$/, "").replace(/\/+$/, "");
  if (p === "index") p = "";
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var css = ".gt-id{display:block;text-align:center;font:500 10px/1.2 ui-monospace,Menlo,Consolas,monospace;letter-spacing:1.5px;opacity:.38;margin:.6rem auto 4.6rem;padding:0;color:inherit;user-select:all}" ;
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function codigo() {
    fetch("/codigos-paginas.json").then(function (r) { return r.json(); }).then(function (R) {
      var n = R[p]; if (!n) return;
      var d = document.createElement("div"); d.className = "gt-id"; d.textContent = "GT·" + ("000" + n).slice(-4);
      d.setAttribute("aria-hidden", "true");
      var f = document.querySelector("footer"); (f || document.body).appendChild(d);
    }).catch(function () {});
  }

  // O caminho VISÍVEL já o faz o menu.js («Início › Tema › Página», 27/11). Aqui só se declara ao Google (BreadcrumbList)
  // nas páginas que ainda não o declaram, com os mesmos passos que se vêem — para os dois coincidirem.
  function temMigalhasLd() {
    return [].some.call(document.querySelectorAll('script[type="application/ld+json"]'), function (s) { return /"BreadcrumbList"/.test(s.textContent); });
  }
  function declara(tentativa) {
    if (!p || p === "404" || temMigalhasLd()) return;
    var m = document.querySelector(".gtm-migalhas");
    if (!m) { if ((tentativa || 0) < 20) setTimeout(function () { declara((tentativa || 0) + 1); }, 250); return; }
    var it = [].map.call(m.querySelectorAll("a"), function (a) { return { name: a.textContent.trim(), item: new URL(a.getAttribute("href"), location.origin).href }; });
    var b = m.querySelector("b"); if (!b) return;
    it.push({ name: b.textContent.trim(), item: location.origin + "/" + p });
    var ld = document.createElement("script"); ld.type = "application/ld+json";
    ld.textContent = JSON.stringify({ "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: it.map(function (x, k) { return { "@type": "ListItem", position: k + 1, name: x.name, item: x.item }; }) });
    document.head.appendChild(ld);
  }

  function arranca() { codigo(); declara(0); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", arranca); else arranca();
})();
