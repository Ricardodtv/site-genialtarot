/* 13/12/2026, ideia da Banda B aprovada por ele: a frase-gancho no topo do horóscopo diário.
   Tirada só da energia do céu calculado de cada signo (campo «e» de /horoscopo-dia/AAAA-MM-DD.json),
   comparada com a dos outros 11 signos: nunca inventada.
   gtGancho(x, s, nomes, quando) → HTML da frase do signo s; gtSorte(x, nomes, quando) → a linha dos signos com mais sorte. */
(function () {
  function lista(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " e " + a[a.length - 1]; }
  function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  window.gtGancho = function (x, s, nomes, quando) {
    var es = x.s.map(function (y) { return y.e; }), e = es[s];
    var max = Math.max.apply(null, es), min = Math.min.apply(null, es);
    var nMax = es.filter(function (v) { return v === max; }).length;
    var acima = es.filter(function (v) { return v > e; }).length, nome = "<b>" + nomes[s] + "</b>", q = quando || "hoje";
    var t;
    if (max === min) t = cap(q) + " o céu dá a mesma energia aos 12 signos, e " + nome + " não é exceção: o que conta é o que faz com ela.";
    else if (e === max && nMax <= 6) t = cap(q) + " " + nome + " está entre os " + nMax + " signos com mais sorte, com a energia no máximo do dia.";
    else if (e === max) t = cap(q) + " " + nome + " está entre os signos com mais sorte: a energia está no máximo do dia.";
    else if (e === min) t = cap(q) + " " + nome + " está entre os signos com o céu mais exigente: leia com atenção o que pede cuidado.";
    else t = cap(q) + " " + nome + " fica em " + (acima + 1) + ".º lugar entre os 12 signos na energia do dia.";
    return '<p class="gancho">🍀 ' + t + "</p>";
  };
  window.gtSorte = function (x, nomes, quando) {
    var es = x.s.map(function (y) { return y.e; }), max = Math.max.apply(null, es), min = Math.min.apply(null, es);
    if (max === min) return "";
    var top = [];
    es.forEach(function (v, i) { if (v === max) top.push('<a href="#s' + i + '">' + nomes[i] + "</a>"); });
    return '<p class="gancho">🍀 Os signos com mais sorte ' + (quando || "hoje") + ": " + lista(top) + ".</p>";
  };
  if (!document.getElementById("gancho-css")) {
    var st = document.createElement("style"); st.id = "gancho-css";
    st.textContent = ".gancho,.signo p.gancho,#hoje p.gancho{font-family:inherit;font-weight:700;color:var(--ouro,#ffd978);font-size:1.05rem;line-height:1.45;margin:.2rem 0 .6rem;text-align:center}.gancho b{color:inherit}.gancho a{color:inherit;text-decoration:underline}";
    document.head.appendChild(st);
  }
})();
