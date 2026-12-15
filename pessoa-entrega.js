/* pessoa-entrega.js — 15/12/2026, «O Meu Céu» (/o-meu-ceu).
   A página O Meu Céu guarda as pessoas só no aparelho e, quando se abre um mapa, deixa aqui a pessoa escolhida.
   Os dados de nascimento NUNCA vão no endereço (ficariam nos registos dos servidores): passam pelo sessionStorage e apagam-se logo ao ler.
   Carrega-se ANTES do código de cada ferramenta, que lê window.gtPessoa em vez de location.search. */
(function () {
  var t = null;
  try { t = JSON.parse(sessionStorage.getItem("gt_ceu_ir")); sessionStorage.removeItem("gt_ceu_ir"); } catch (e) {}
  if (!t || !t.a || Date.now() - t.quando > 6e4 || t.para !== location.pathname.replace(/\.html$/, "")) return;
  function texto(p, email) {
    var q = new URLSearchParams();
    q.set("nome", p.nome); if (email) q.set("email", email);
    q.set("data", p.data[2] + "/" + p.data[1] + "/" + p.data[0]);
    if (!p.semhora) q.set("hora", String(p.hora[0]).padStart(2, "0") + ":" + String(p.hora[1]).padStart(2, "0"));
    q.set("cidade", p.cid[0]);
    return q.toString();
  }
  window.gtPessoa = texto(t.a, t.email); window.gtCid = t.a.cid;
  if (t.b) { window.gtPessoa2 = texto(t.b); window.gtCid2 = t.b.cid; }
  // sem hora: marca «Não sei a hora» na pessoa certa (suf = "" ou "2")
  window.gtAbrir = function () {
    [[t.a, ""], [t.b, "2"]].forEach(function (x) {
      var c = x[0] && x[0].semhora && document.getElementById("semhora" + x[1]);
      if (c) { c.checked = true; c.dispatchEvent(new Event("change")); }
    });
  };
})();
