"""Startseite von myburano.com (Bilder, Farben, Wasser). Wird von build_immobilien.py benutzt."""
import html, json
e = html.escape

N = {
'de': dict(
 nav=[('haeuser','Häuser'),('farben','Farben'),('wasser','Wasser & Strand'),('achtel','⅛ Miteigentum'),('service','Service'),('kontakt','Kontakt')],
 h1a='Wohnen, wo die', h1b='Farben tanzen', sub='Ihr Haus auf Burano, Mazzorbo oder Torcello.', b1='Mein Haus finden', b2='Ein Achtel besitzen',
 z_h='Welches Haus ist Ihres?', z_p='Tippen Sie auf eine Tür.', haus=['Ferienhaus','Zweitwohnsitz','Erstwohnsitz','Ein Achtel','Urlaub buchen','Noch offen'],
 worte=['Rot','Morgens still','Blau','Gelb'],
 alt=['Kanal auf Burano mit bunten Häusern, der in die Lagune führt','Gelbe und orange Häuser spiegeln sich im Kanal','Bunte Häuserreihe auf Burano','Uferweg mit rosa, gelben und grünen Häusern','Rotes Haus mit Blumen am Fenster und weißem Türvorhang','Gelbes Haus am Wasser in der Morgensonne','Bunte Häuser am Kanal mit Booten','Madonna an einer roten Hauswand','Blaue Boote vor rosa und weißen Häusern','Platz auf Burano mit Brunnen'],
 m_h='Rundherum nur Wasser', fa=[('15','Min.','Richtung Strand','Fähre bis Treporti, dann Bus ans Meer'),('5','Min.','Torcello','Linie 9'),('32','Min.','Murano','Linie 12'),('45','Min.','Venedig','Linie 12')],
 venedig='Venedig', strand='Strand', karte='Karte der Lagune mit Burano, Mazzorbo, Torcello, Murano, Venedig und Strand',
 a_1='Ein Achtel', a_2='Burano gehört Ihnen', a_p='Ein Haus, acht Eigentümer. Ihre Wochen, Ihr Schlüssel, Ihr Name im Grundbuch.', du='Ihr Achtel', hp='Preis des Hauses', f3=[('45','Tage im Jahr'),('7','Tage am Stück, mindestens'),('⅛','im Grundbuch')], a_b='Achtel anfragen', a_k='Rechenbeispiel. Notar, Steuern und laufende Kosten kommen hinzu.', awa='Guten Tag, ich interessiere mich für ein Achtel Miteigentum auf Burano.',
 s_h='Wir sind schon da', fl=[('Finden','Büro mitten auf Burano'),('Planen','Architekten von hier'),('Kaufen','Notar an Ihrer Seite'),('Renovieren','Handwerker der Lagune'),('Umsorgen','Reinigung und Service'),('Frühstücken','Frisch ins Haus gebracht')],
 f_h='Träumen Sie konkret', w_art='Haus oder Wohnung?', wei='Weiter', zur='Zurück', w_gut='Gut zu wissen', zu='Schließen', e_h='Kommen Sie auf die Insel', e_p='Wir zeigen Ihnen Burano. Terra Nova 112.', achtelw='Ein Achtel', achteli='Sie teilen sich ein Haus mit sieben weiteren Eigentümern und nutzen es bis zu 45 Tage im Jahr.'),
'it': dict(
 nav=[('haeuser','Case'),('farben','Colori'),('wasser','Acqua e spiaggia'),('achtel','⅛ Comproprietà'),('service','Servizi'),('kontakt','Contatti')],
 h1a='Vivere dove', h1b='danzano i colori', sub='La vostra casa a Burano, Mazzorbo o Torcello.', b1='Trova la mia casa', b2='Possedere un ottavo',
 z_h='Qual è la vostra casa?', z_p='Toccate una porta.', haus=['Casa vacanze','Seconda casa','Prima casa','Un ottavo','Prenota vacanza','Da decidere'],
 worte=['Rosso','Silenzio','Blu','Giallo'],
 alt=['Canale di Burano con case colorate verso la laguna','Case gialle e arancioni riflesse nel canale','Fila di case colorate a Burano','Fondamenta con case rosa, gialle e verdi','Casa rossa con fiori alla finestra e tenda bianca','Casa gialla sull’acqua al mattino','Case colorate sul canale con barche','Madonna su una parete rossa','Barche blu davanti a case rosa e bianche','Piazza di Burano con fontana'],
 m_h='Intorno, solo acqua', fa=[('15','min','Verso la spiaggia','Vaporetto per Treporti, poi bus al mare'),('5','min','Torcello','Linea 9'),('32','min','Murano','Linea 12'),('45','min','Venezia','Linea 12')],
 venedig='Venezia', strand='Spiaggia', karte='Mappa della laguna con Burano, Mazzorbo, Torcello, Murano, Venezia e spiaggia',
 a_1='Un ottavo di', a_2='Burano è vostro', a_p='Una casa, otto proprietari. Le vostre settimane, la vostra chiave, il vostro nome nel registro.', du='Il vostro', hp='Prezzo della casa', f3=[('45','giorni all’anno'),('7','giorni minimo di fila'),('⅛','nel registro')], a_b='Chiedi un ottavo', a_k='Esempio di calcolo. Si aggiungono notaio, imposte e spese correnti.', awa='Buongiorno, sono interessato a un ottavo in comproprietà a Burano.',
 s_h='Noi siamo già qui', fl=[('Trovare','Ufficio nel cuore di Burano'),('Progettare','Architetti del posto'),('Comprare','Il notaio al vostro fianco'),('Rinnovare','Artigiani della laguna'),('Curare','Pulizie e servizi'),('Colazione','Fresca a casa vostra')],
 f_h='Sognate in concreto', w_art='Casa o appartamento?', wei='Avanti', zur='Indietro', w_gut='Buono a sapersi', zu='Chiudi', e_h='Venite sull’isola', e_p='Vi mostriamo Burano. Terra Nova 112.', achtelw='Un ottavo', achteli='Dividete una casa con altri sette proprietari e la usate fino a 45 giorni all’anno.'),
'en': dict(
 nav=[('haeuser','Houses'),('farben','Colours'),('wasser','Water & beach'),('achtel','⅛ Ownership'),('service','Service'),('kontakt','Contact')],
 h1a='Live where the', h1b='colours dance', sub='Your house on Burano, Mazzorbo or Torcello.', b1='Find my house', b2='Own an eighth',
 z_h='Which house is yours?', z_p='Tap a door.', haus=['Holiday let','Second home','Main home','One eighth','Book a stay','Not sure yet'],
 worte=['Red','Quiet mornings','Blue','Yellow'],
 alt=['Canal on Burano with colourful houses leading to the lagoon','Yellow and orange houses reflected in the canal','Row of colourful houses on Burano','Waterside path with pink, yellow and green houses','Red house with flowers at the window and a white door curtain','Yellow house by the water in the morning sun','Colourful houses on the canal with boats','Madonna on a red house wall','Blue boats in front of pink and white houses','Square on Burano with a fountain'],
 m_h='Water all around', fa=[('15','min','Towards the beach','Ferry to Treporti, then bus to the sea'),('5','min','Torcello','Line 9'),('32','min','Murano','Line 12'),('45','min','Venice','Line 12')],
 venedig='Venice', strand='Beach', karte='Map of the lagoon with Burano, Mazzorbo, Torcello, Murano, Venice and the beach',
 a_1='An eighth of', a_2='Burano is yours', a_p='One house, eight owners. Your weeks, your key, your name in the land register.', du='Your eighth', hp='Price of the house', f3=[('45','days a year'),('7','days in a row, minimum'),('⅛','in the land register')], a_b='Ask about an eighth', a_k='Sample calculation. Notary, taxes and running costs are extra.', awa='Hello, I am interested in a one-eighth share of a house on Burano.',
 s_h='We are already here', fl=[('Find','Office in the heart of Burano'),('Plan','Local architects'),('Buy','A notary at your side'),('Renovate','Trades of the lagoon'),('Care','Cleaning and service'),('Breakfast','Brought fresh to your door')],
 f_h='Dream in detail', w_art='House or flat?', wei='Next', zur='Back', w_gut='Good to know', zu='Close', e_h='Come to the island', e_p='We will show you Burano. Terra Nova 112.', achtelw='One eighth', achteli='You share a house with seven other owners and use it up to 45 days a year.'),
}
ICON = ['<circle cx="21" cy="21" r="13"/><path d="M31 31l12 12"/>','<path d="M8 40L32 8l8 32M16 29h22"/>','<path d="M10 38l4-12L34 6l8 8-20 20zM8 44h32"/>','<path d="M8 10h26v10H8zM34 15h6v10H22v6M19 31h6v13h-6z"/>','<path d="M24 41S6 31 6 18a9 9 0 0 1 18-3 9 9 0 0 1 18 3c0 13-18 23-18 23z"/>','<path d="M8 20h26v10a11 11 0 0 1-11 11h-4A11 11 0 0 1 8 30zM34 23h4a5 5 0 0 1 0 11h-5M15 13V7M22 13V5M29 13V7"/>']
FL = [('#f6b21b','#01111F'),('#22b5b0','#01111F'),('#d6382f','#fff'),('#1f6fd1','#fff'),('#ef6fa0','#01111F'),('#1a7f50','#fff')]
HAUS = [('#f6b21b',270,'#1c6b45','ferien'),('#d6382f',310,'#14532f','zweit'),('#1f6fd1',250,'#fff','erst'),('#1f9d63',330,'#7a2f16','achtel'),('#ef6fa0',285,'#1c6b45','buchen'),('#f0812e',255,'#14406b','offen')]

def wand(r, n):
    F = [('burano-bunte-haeuser','br'),('h-spiegelung','ho'),('#d6382f',0),('h-fondamenta','ho'),('q-rotes-haus',''),('#0077B6',1),('#f6b21b',3),('h-gelbes-haus','ho'),('h-boote-lagune','ho'),('h-kanalhaeuser','ho'),('#22a7c9',2),('h-madonna','ho mad'),('q-piazza','pia')]
    A = dict(zip(['q-kanal-lagune','h-spiegelung','burano-bunte-haeuser','h-fondamenta','q-rotes-haus','h-gelbes-haus','h-kanalhaeuser','h-madonna','h-boote-lagune','q-piazza'], n['alt']))
    return ''.join(f'<div style="--c:{a}"><span>{e(n["worte"][b])}</span></div>' if a[0]=='#' else f'<button type="button" class="{b}"><img src="{r}fotos/{a}.jpg" alt="{e(A[a])}" loading="lazy"></button>' for a,b in F)

def baue(l, t, r, url, kopf, ld_teile, hilf, WA, TEL, TELA):
    n = N[l]; f = t['f']; chips, wahl, fuss = hilf
    haus = ''
    for (c,h,laden,z),name in zip(HAUS, n['haus']):
        ziel = {'achtel':'#achtel','buchen':r+'burano/'}.get(z, '#suche')
        dz = f' data-zweck="{z}"' if ziel=='#suche' else ''
        haus += f'<a class="haus" href="{ziel}"{dz} style="--c:{c};--h:{h}px;--l:{laden}"><span class="fen"><i></i><i></i></span><span class="fen u"><i></i><i></i></span><span class="schild">{e(name)}</span><span class="tuer"></span></a>'
    spiegel = ''.join(f'<span class="haus" style="--c:{c};--h:{h}px;--l:{la}"><span class="fen"><i></i><i></i></span><span class="fen u"><i></i><i></i></span><span class="tuer"></span></span>' for c,h,la,_ in HAUS)
    spr = ''.join(f'<a href="{r}{p}index.html" hreflang="{x}"{" aria-current=true" if x==l else ""}>{x.upper()}</a>' for x,p in (('de',''),('it','it/'),('en','en/')))
    nav = ''.join(f'<a href="#{i}">{e(x)}</a>' for i,x in n['nav'])
    D = [('q-kanal-lagune','h-fondamenta',0),('q-spiegelung','h-spiegelung',1),('burano-bunte-haeuser','h-gelbes-haus',2),('q-blau-orange','h-boote-lagune',8)]
    dia = ''.join(f'<div class="dia{" an" if i==0 else ""}"><picture><source media="(orientation:portrait)" srcset="{r}fotos/{b}.jpg"><img src="{r}fotos/{a}.jpg" alt="{e(n["alt"][k]) if i==0 else ""}" {"fetchpriority=high" if i==0 else "loading=lazy"}></picture></div>' for i,(a,b,k) in enumerate(D))
    fc = ['#FFD166','#8fe3c8','#ffb3b3','#a9dcf3']
    fa = ''.join(f'<div style="--c:{fc[i]}"><strong>{a} <small>{e(b)}</small></strong><b>{e(c)}</b><span>{e(d)}</span></div>' for i,(a,b,c,d) in enumerate(n['fa']))
    ac = ''.join(f'<i style="--c:{c};--h:{h}%"{" class=du" if i==4 else ""}>{"<u>"+e(n["du"])+"</u>" if i==4 else ""}</i>' for i,(c,h) in enumerate([('#f6b21b',70),('#1f6fd1',82),('#1f9d63',64),('#ef6fa0',78),('#FFD166',72),('#22b5b0',84),('#8a5cc4',66),('#f0812e',76)]))
    f3 = ''.join(f'<div><b>{a}</b>{e(b)}</div>' for a,b in n['f3'])
    fl = ''.join(f'<div style="--c:{FL[i][0]};--t:{FL[i][1]}"><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[i]}</svg><span><h3>{e(a)}</h3><p>{e(b)}</p></span></div>' for i,(a,b) in enumerate(n['fl']))
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in t['faq'])
    zweck = t['zweck'][:3] + [('achtel', n['achtelw'])] + t['zweck'][3:]
    js = dict(t['js'], lang={'de':'de-DE','it':'it-IT','en':'en-IE'}[l], venedig=n['venedig'], strand=n['strand'], awa=n['awa'])
    js['hinweise'] = dict(js['hinweise'], achtel=n['achteli'])
    W1 = '<svg class="welle{k}" viewBox="0 0 2400 64" preserveAspectRatio="none" aria-hidden="true"><path fill="{c}" d="M0 34' + ''.join(f'q75 {-30 if i%2==0 else 30} 150 0' for i in range(16)) + 'V64H0z"/></svg>'
    def s(i): return t[i]
    return kopf + ld_teile + f'''<header class="kopf"><div class="w"><a class="logo" href="#">My<b>Burano</b></a><nav aria-label="{t['menue']}">{nav}</nav><span class="spr" role="navigation" aria-label="{t['sprache']}">{spr}</span></div></header>
<main>
<section class="auftakt">{dia}<div class="w"><h1>{e(n['h1a'])} <em>{e(n['h1b'])}</em></h1><p>{e(n['sub'])}</p><div class="btns"><a class="btn" href="#suche">{e(n['b1'])}</a><a class="btn glas" href="#achtel">{e(n['b2'])}</a></div></div>
{W1.replace('{k}',' b').replace('{c}','#00B4D8')}{W1.replace('{k}','').replace('{c}','#8fd8f2')}</section>

<section class="zeile" id="haeuser"><h2>{e(n['z_h'])}</h2><p class="sub">{e(n['z_p'])}</p>
<div class="gasse">{haus}</div><div class="kai"></div>
<div class="wasser" aria-hidden="true"><div class="gasse">{spiegel}</div><svg class="boot" viewBox="0 0 140 46"><path fill="#fff" d="M4 22h132l-16 20H22z"/><path fill="#d6382f" d="M4 22h132l-4 6H9z"/><path fill="#1f6fd1" d="M46 8h42l8 14H40z"/><path stroke="#5d3517" stroke-width="3" d="M108 22V2"/></svg></div></section>

<section class="wand" id="farben">{wand(r,n)}</section>
<dialog class="gross" id="gross"><img src="data:," alt=""><button class="btn" type="button">{e(n['zu'])}</button></dialog>

<section class="meer" id="wasser"><div class="w"><h2>{e(n['m_h'])}</h2><div class="faehren">{fa}</div></div></section>
<div class="karte" id="karte" role="region" aria-label="{e(n['karte'])}"></div>

<section class="achtel" id="achtel"><div class="w g"><div><h2>{e(n['a_1'])} <em>{e(n['a_2'])}</em></h2><p class="sub">{e(n['a_p'])}</p><div class="acht" aria-hidden="true">{ac}</div></div>
<div class="rech"><label for="preis"><span>{e(n['hp'])}</span><strong id="ganz"></strong></label><input type="range" id="preis" min="200000" max="1000000" step="20000" value="720000"><output id="teil" for="preis"></output><div class="f">{f3}</div><a class="btn" id="awa" href="{WA}" target="_blank" rel="noopener">{e(n['a_b'])}</a><small>{e(n['a_k'])}</small></div></div></section>

<section class="hand" id="service"><div class="w"><h2>{e(n['s_h'])}</h2></div><div class="fliesen">{fl}</div></section>

<section class="suche" id="suche"><div class="w"><form class="box" id="auftrag" novalidate><h2>{e(n['f_h'])}</h2><div class="punkte" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
<fieldset class="st an"><legend>{e(f['zweck'])}</legend><div class="chips">{chips('zweck',zweck,'radio')}</div><p class="info" id="hinweis" aria-live="polite"></p></fieldset>
<div class="st"><fieldset><legend>{e(f['insel'])}</legend><div class="chips">{chips('insel',t['insel'])}</div></fieldset><fieldset><legend>{e(n['w_art'])}</legend><div class="chips">{chips('art',t['art'])}{chips('zustand',t['zustand'])}</div></fieldset></div>
<fieldset class="st"><legend>{e(f['wunsch'])}</legend><div class="chips">{chips('wunsch',t['wunsch'])}</div></fieldset>
<div class="st">{wahl('groesse',t)}{wahl('budget',t)}{wahl('zeit',t)}</div>
<div class="st"><fieldset><legend>{e(f['hilfe'])}</legend><div class="chips">{chips('hilfe',t['hilfe'])}</div></fieldset><label class="t">{e(f['name'])}<input type="text" id="name" autocomplete="name"></label><label class="t">{e(f['tel'])}<input type="tel" id="tel" autocomplete="tel"></label><label class="t">{e(f['notiz'])}<textarea id="notiz" rows="2" maxlength="1200"></textarea></label><p class="liste" id="liste"></p><a class="btn" id="wa" href="{WA}" target="_blank" rel="noopener">{e(t['wa'])}</a><p class="klein">{e(t['klein'])} <a href="{r}datenschutz.html">{e(t['ds'])}</a></p></div>
<p class="fehler" id="fehler" role="alert"></p><div class="nav2"><button class="btn z" type="button" id="zur">{e(n['zur'])}</button><button class="btn" type="button" id="wei">{e(n['wei'])}</button></div></form></div></section>

<section class="wissen" id="fragen"><div class="w"><h2>{e(n['w_gut'])}</h2>{fq}<p class="stand">{e(t['stand'])}</p></div></section>

<section class="ende" id="kontakt"><div class="w"><h2>{e(n['e_h'])}</h2><p>{e(n['e_p'])}</p><div class="btns"><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn glas" href="tel:{TEL}">{TELA}</a></div></div></section>
</main>
''' + fuss(l, r).replace('</p></div></footer>', ' Foto: <a href="https://commons.wikimedia.org/wiki/File:Via_vigna_House_entrance_in_Burano,_detail.jpg" rel="noopener">1</a>, <a href="https://commons.wikimedia.org/wiki/File:Houses_of_Burano_painted_with_complementary_colours.jpg" rel="noopener">2</a> Marco Ober (<a href="https://creativecommons.org/licenses/by-sa/4.0" rel="noopener">CC BY-SA 4.0</a>).</p></div></footer>') + f'''<script type="application/json" id="texte">{json.dumps(js,ensure_ascii=False)}</script>
<script src="{r}insel.js"></script>
</body>
</html>
'''
