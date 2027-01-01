// Suchauftrag: sammelt die Angaben im Browser und öffnet WhatsApp oder E-Mail mit fertigem Text.
// Es wird nichts automatisch verschickt und nichts gespeichert.
{
const f = document.getElementById('auftrag');
if (f) {
  const T = JSON.parse(document.getElementById('texte').textContent);
  const TEL = '393774128760';
  const $ = id => document.getElementById(id);
  const werte = n => [...f.querySelectorAll(`[name="${n}"]:checked`)].map(e => e.nextElementSibling.textContent);

  const zeilen = () => [
    [T.zweck, werte('zweck').join(', ')],
    [T.insel, werte('insel').join(', ')],
    [T.objekt, [...werte('art'), ...werte('zustand')].join(', ')],
    [T.groesse, $('groesse').value],
    [T.budget, $('budget').value],
    [T.zeit, $('zeit').value],
    [T.wunsch, werte('wunsch').join(', ')],
    [T.hilfe, werte('hilfe').join(', ')],
    [T.notiz, $('notiz').value.trim()],
    [T.name, $('name').value.trim()],
    [T.kontakt, [$('mail').value.trim(), $('tel').value.trim()].filter(Boolean).join(', ')]
  ].filter(z => z[1]);

  const zeigen = () => {
    const dl = $('liste'); dl.textContent = '';
    const z = zeilen();
    if (!z.length) { const d = document.createElement('dd'); d.textContent = T.leer; dl.append(d); }
    for (const [k, v] of z) {
      const b = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = k; dd.textContent = v; b.append(dt, dd); dl.append(b);
    }
    const w = f.querySelector('[name=zweck]:checked');
    $('hinweis').textContent = w ? T.hinweise[w.value] : '';
    const text = T.anrede + '\n\n' + z.map(([k, v]) => k + ': ' + v).join('\n');
    $('wa').href = 'https://wa.me/' + TEL + '?text=' + encodeURIComponent(text);
    if ($('em')) $('em').href = 'mailto:' + $('em').dataset.an + '?subject=' + encodeURIComponent(T.betreff) + '&body=' + encodeURIComponent(text);
    if (w) $('fehler').textContent = '';
  };
  const pruefen = e => {
    if (!f.querySelector('[name=zweck]:checked')) {
      e.preventDefault(); $('fehler').textContent = T.fehlt;
      f.querySelector('[name=zweck]').focus();
    }
  };
  const waehlen = z => { const r = f.querySelector(`[name=zweck][value="${z}"]`); if (r) { r.checked = true; zeigen(); } };
  document.querySelectorAll('[data-zweck]').forEach(a => a.addEventListener('click', () => waehlen(a.dataset.zweck)));
  f.addEventListener('input', zeigen); f.addEventListener('change', zeigen);
  f.addEventListener('submit', e => e.preventDefault());
  $('wa').addEventListener('click', pruefen); $('em')?.addEventListener('click', pruefen);
  // Von den Unterseiten: index.html?zweck=ferien#suche
  const z = new URLSearchParams(location.search).get('zweck');
  if (/^(ferien|zweit|erst|offen)$/.test(z || '')) waehlen(z);
  zeigen();
}
}
