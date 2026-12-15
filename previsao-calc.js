/* Previsão Pessoal de 3 Meses — o cálculo do RESUMO grátis (15/12/2026). Usa AstroNov (novidades-calc.js) e não muda nada dele.
   Só Sol, Vénus e Marte: são os que o cálculo do site acerta ao dia. A versão completa (PDF) usa o Swiss Ephemeris no cerebro
   (~/previsao-3-meses). Conferido com ele: ~/previsao-3-meses/teste.py. */
(function (raiz) {
  const DIA = 864e5, PASSO = DIA / 2;
  const ASP = { conj: [0], sext: [60, 300], quad: [90, 270], trig: [120, 240], opos: [180] };
  const NAT = { conj: 0, sext: 1, trig: 1, quad: 2, opos: 2 };
  const PESO = { sol: 1, venus: 1.05, marte: 1.15 }, PALVO = { sol: 1.15, lua: 1.2, venus: 1, marte: .95, asc: 1.1 }, PASP = { conj: 1, opos: .9, quad: .9, trig: .85, sext: .7 };
  const volta = (x) => ((x + 180) % 360 + 360) % 360 - 180;
  function zero(f, a, b) { const s = f(a) <= 0; for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if ((f(m) <= 0) === s) a = m; else b = m; } return (a + b) / 2; }
  // nat = AstroNov.natal(...); devolve [{planeta, alvo, asp, nat, quando (ms), forca}] por ordem de data
  function momentos(nat, ini, fim) {
    const t = []; for (let x = ini; x <= fim; x += PASSO) t.push(x);
    const ceus = t.map((x) => AstroNov.ceu(x)), r = [];
    const alvos = ["sol", "venus", "marte"].concat(nat.asc == null ? [] : ["lua", "asc"]);
    for (const p in PESO) for (const a of alvos) for (const k in ASP) for (const g of ASP[k]) {
      const alvo = nat[a] + g, d = ceus.map((c) => volta(c[p] - alvo));
      for (let i = 0; i + 1 < t.length; i++) if ((d[i] <= 0) !== (d[i + 1] <= 0) && Math.abs(d[i]) < 10)
        r.push({ planeta: p, alvo: a, asp: k, nat: NAT[k], quando: zero((x) => volta(AstroNov.ceu(x)[p] - alvo), t[i], t[i + 1]), forca: PESO[p] * PALVO[a] * PASP[k] });
    }
    return r.sort((u, v) => u.quando - v.quando);
  }
  // Luas Novas e Cheias: [{tipo, quando, lon, casa}]
  function luas(nat, ini, fim) {
    const base = nat.asc == null ? Math.floor(nat.sol / 30) * 30 : nat.asc, r = [];
    for (const [tipo, al] of [["nova", 0], ["cheia", 180]]) {
      const f = (x) => { const c = AstroNov.ceu(x); return volta(c.lua - c.sol - al); };
      for (let x = ini; x < fim; x += PASSO) { const a = f(x), b = f(x + PASSO); if (a < 0 && b >= 0 && b - a < 20) { const q = zero(f, x, x + PASSO), l = AstroNov.ceu(q).lua; r.push({ tipo, quando: q, lon: l, casa: Math.floor(AstroNov.norm(l - base) / 30) }); } }
    }
    return r.sort((u, v) => u.quando - v.quando);
  }
  // o mais forte de cada um dos três meses, sem repetir planeta + natureza
  function resumo(lista, limites) {
    const out = [];
    for (let k = 0; k < 3; k++) {
      const m = lista.filter((x) => x.quando >= limites[k] && x.quando < limites[k + 1]).sort((a, b) => b.forca - a.forca);
      const novo = m.find((x) => !out.some((o) => o.nat === x.nat)) || m[0];
      if (novo) out.push(novo);
    }
    return out;
  }
  function maisMeses(ms, n) { const d = new Date(ms), dia = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + n); d.setDate(Math.min(dia, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); return d.getTime(); }
  raiz.Previsao3 = { momentos, luas, resumo, maisMeses };
})(typeof window !== "undefined" ? window : globalThis);
