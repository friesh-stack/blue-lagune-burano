// Startseite MyBurano: Diashow, Fotos groß, Karte, Achtel-Rechner, Suchauftrag.
// Der Suchauftrag öffnet nur WhatsApp mit fertigem Text. Es wird nichts gespeichert.
{
const $ = id => document.getElementById(id);
const T = JSON.parse($('texte').textContent);
const R = document.currentScript.getAttribute('src').replace('insel.js', '');
const ruhig = matchMedia('(prefers-reduced-motion:reduce)').matches;
const WA = 'https://wa.me/393774128760?text=';

// Kopfzeile wird beim Scrollen dunkel
const kopf = document.querySelector('.kopf');
const fest = () => kopf.classList.toggle('fest', scrollY > innerHeight * .7);
addEventListener('scroll', fest, { passive: true }); fest();

// Diashow
const dias = [...document.querySelectorAll('.dia')]; let d = 0;
if (!ruhig) setInterval(() => {
  dias[d].classList.remove('an'); d = (d + 1) % dias.length;
  const im = dias[d].querySelector('img'); im.loading = 'eager'; dias[d].classList.add('an');
}, 5500);

// Spiegelung der Häuser folgt beim Wischen
const g = document.querySelectorAll('.gasse');
g[0].addEventListener('scroll', () => { g[1].scrollLeft = g[0].scrollLeft; }, { passive: true });

// Fotos groß
const gross = $('gross');
document.querySelectorAll('.wand button').forEach(b => b.addEventListener('click', () => {
  const i = b.querySelector('img'), z = gross.querySelector('img'); z.src = i.src; z.alt = i.alt; gross.showModal();
}));
gross.addEventListener('click', () => gross.close());

// Inselkarten: Burano, Mazzorbo, Torcello, Umgebung. Lädt erst, wenn man in die Nähe scrollt.
const karte = $('karte'), liste = $('oliste');
const rt = [...document.querySelectorAll('.reiter button')], fk = [...document.querySelectorAll('.filt button')];
let ins = 0, m, gr;
const eng = innerWidth < 641;
const zeigen = () => {
  const an = new Set(fk.filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.k));
  const P = T.orte.filter(o => o[0] === ins && an.has(o[1]));
  liste.textContent = '';
  if (gr) gr.clearLayers();
  for (const [, k, z, la, lo, n] of P) {
    const li = document.createElement('li'), b = document.createElement('button'), s = document.createElement('span');
    b.type = 'button'; s.textContent = z; b.append(s, ' ' + n); li.append(b); liste.append(li);
    if (!gr) continue;
    const mk = L.marker([la, lo], { icon: L.divIcon({ className: 'ort k-' + k, html: '<i>' + z + '</i>', iconSize: eng ? [28, 28] : [38, 38] }), title: n, alt: n }).addTo(gr);
    mk.bindPopup(document.createTextNode(n).textContent.replace(/[<>&]/g, ''), { closeButton: false, offset: [0, -12] });
    b.addEventListener('click', () => { m.setView([la, lo], ins === 3 ? 12 : 18); mk.openPopup(); });
  }
};
const einpassen = () => {
  const A = T.orte.filter(o => o[0] === ins).map(o => [o[3], o[4]]);
  m.fitBounds(A, { padding: eng ? [18, 18] : [34, 34], maxZoom: 17 });
};
rt.forEach(b => b.addEventListener('click', () => {
  ins = +b.dataset.i; rt.forEach(x => x.setAttribute('aria-selected', x === b)); zeigen(); if (m) einpassen();
}));
fk.forEach(b => b.addEventListener('click', () => { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); zeigen(); }));
zeigen();
const laden = () => {
  const c = document.createElement('link'); c.rel = 'stylesheet'; c.href = R + 'karte/leaflet.css'; document.head.append(c);
  const s = document.createElement('script'); s.src = R + 'karte/leaflet.js'; document.body.append(s);
  s.onload = () => {
    m = L.map(karte, { scrollWheelZoom: false, zoomSnap: .25 }).setView([45.4855, 12.4170], 16);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 19, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' }).addTo(m);
    gr = L.layerGroup().addTo(m); zeigen(); einpassen();
  };
};
const io = new IntersectionObserver(e => { if (e[0].isIntersecting) { io.disconnect(); laden(); } }, { rootMargin: '500px' });
io.observe(karte);

// Achtel
const preis = $('preis');
const euro = n => n.toLocaleString(T.lang, { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 });
const achtel = () => {
  $('ganz').textContent = euro(+preis.value); $('teil').textContent = euro(preis.value / 8);
  $('awa').href = WA + encodeURIComponent(T.awa + ' (' + euro(+preis.value) + ' / 8 = ' + euro(preis.value / 8) + ')');
};
preis.addEventListener('input', achtel); achtel();

// Suchauftrag in Schritten
const f = $('auftrag'), st = [...f.querySelectorAll('.st')], pk = [...f.querySelectorAll('.punkte i')];
const FARBEN = ['#f6b21b', '#d6382f', '#1f9d63', '#1f6fd1', '#ef6fa0'];
let s = 0; f.classList.add('js');
const w = n => [...f.querySelectorAll(`[name="${n}"]:checked`)].map(e => e.nextElementSibling.textContent).join(', ');
const zeilen = () => [
  [T.zweck, w('zweck')], [T.insel, w('insel')], [T.objekt, [w('art'), w('zustand')].filter(Boolean).join(', ')], [T.wunsch, w('wunsch')],
  [T.groesse, $('groesse').value], [T.budget, $('budget').value], [T.zeit, $('zeit').value], [T.hilfe, w('hilfe')],
  [T.notiz, $('notiz').value.trim()], [T.name, $('name').value.trim()], [T.kontakt, $('tel').value.trim()]
].filter(z => z[1]);
const neu = () => {
  const r = f.querySelector('[name=zweck]:checked'), z = zeilen();
  $('hinweis').textContent = r ? T.hinweise[r.value] : '';
  if (r) $('fehler').textContent = '';
  $('liste').textContent = z.map(x => x[1]).join(' · ');
  $('wa').href = WA + encodeURIComponent(T.anrede + '\n\n' + z.map(([k, v]) => k + ': ' + v).join('\n'));
};
const zeige = n => {
  s = Math.max(0, Math.min(st.length - 1, n));
  st.forEach((x, i) => x.classList.toggle('an', i === s));
  pk.forEach((x, i) => x.style.background = i <= s ? FARBEN[i] : '');
  $('zur').style.visibility = s ? 'visible' : 'hidden';
  $('wei').hidden = s === st.length - 1; $('wei').style.display = s === st.length - 1 ? 'none' : '';
};
const ok = () => { if (f.querySelector('[name=zweck]:checked')) return true; $('fehler').textContent = T.fehlt; zeige(0); return false; };
$('wei').addEventListener('click', () => { if (ok()) zeige(s + 1); });
$('zur').addEventListener('click', () => zeige(s - 1));
$('wa').addEventListener('click', e => { if (!ok()) e.preventDefault(); });
f.addEventListener('input', neu); f.addEventListener('submit', e => e.preventDefault());
const waehlen = z => { const r = f.querySelector(`[name=zweck][value="${z}"]`); if (r) { r.checked = true; neu(); zeige(0); } };
document.querySelectorAll('[data-zweck]').forEach(a => a.addEventListener('click', () => waehlen(a.dataset.zweck)));
zeige(0); neu();
const q = new URLSearchParams(location.search).get('zweck');
if (/^(ferien|zweit|erst|achtel|offen)$/.test(q || '')) waehlen(q);
}
