"""Startseite von myburano.com (Bilder, Farben, Wasser). Wird von build_immobilien.py benutzt."""
import html, json, hashlib, pathlib
_W = pathlib.Path(__file__).resolve().parent.parent
def V(datei):
    'Kurzer Fingerabdruck der Datei, damit Browser nach Änderungen nicht die alte Fassung zeigen.'
    return hashlib.md5((_W/datei).read_bytes()).hexdigest()[:8]
e = html.escape

N = {
'de': dict(
 w_h='Warum Burano?', tag=[('Morgens','Das Wasser liegt still. Nur ein Fischerboot tuckert hinaus.'),('Vormittags','Frischer Fisch, warmes Brot, ein Schwatz. Alles zu Fuß.'),('Mittags','Ein Tisch am Kanal. Und niemand drängt.'),('Nachmittags','Mit der Fähre hinüber. Sand, Wellen, Meer.'),('Gegen sechs','Die Tagesgäste fahren heim. Sie bleiben.'),('Nachts','Keine Autos. Kein Lärm. Nur Wasser.')],
 i_h='Ihre Insel', i_p='Tippen Sie auf ein Zeichen.', inseln=['Burano','Mazzorbo','Torcello','Umgebung'], kat=[('sehen','Sehenswert'),('essen','Essen'),('kaufen','Einkaufen'),('alltag','Alltag'),('faehre','Fähre')],
 o=dict(turm='Schiefer Glockenturm',merl='Spitzenmuseum',mart='Kirche San Martino',platz='Piazza Galuppi',via='Einkaufsstraße Via Galuppi',coop='Supermarkt Coop',fisch='Fischplatz Campo Pescheria',baeck='Bäckerei',bank='Bank',post='Post',spiel='Spielplatz',f_str='Fähre, Anleger B und C',f_tor='Fähre, Anleger A',ponte='Holzbrücke nach Mazzorbo',buero='Unser Büro',f_maz='Fähre Mazzorbo',kat='Kirche Santa Caterina',wein='Weingut und Restaurant Venissa',dom='Kathedrale und Glockenturm zum Hinaufsteigen',fosca='Kirche Santa Fosca',mus='Museum Torcello',teufel='Teufelsbrücke',f_t='Fähre Torcello',strand='Strand Ca’ Savio',flug='Flughafen Marco Polo',jes='Lido di Jesolo',ven='Venedig',mur='Murano'),
 wege=[('Strand','Fähre bis Treporti, dann Bus'),('Supermärkte','Lidl, MD und Crai in Ca’ Savio'),('Jesolo','Mit dem Bus ab Punta Sabbioni'),('Flughafen','Wassertaxi, oder Linienboot über Murano')],
 nav=[('haeuser','Häuser'),('warum','Warum Burano'),('insel','Inselkarte'),('wasser','Fähre & Strand'),('achtel','⅛ Miteigentum'),('service','Service'),('kontakt','Kontakt')],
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
 w_h='Perché Burano?', tag=[('La mattina','L’acqua è ferma. Solo una barca da pesca esce piano.'),('A metà mattina','Pesce fresco, pane caldo, due chiacchiere. Tutto a piedi.'),('A pranzo','Un tavolo sul canale. E nessuna fretta.'),('Il pomeriggio','Di là con il vaporetto. Sabbia, onde, mare.'),('Verso le sei','I visitatori tornano a casa. Voi restate.'),('La notte','Niente auto. Niente rumore. Solo acqua.')],
 i_h='La vostra isola', i_p='Toccate un simbolo.', inseln=['Burano','Mazzorbo','Torcello','Dintorni'], kat=[('sehen','Da vedere'),('essen','Mangiare'),('kaufen','Spesa'),('alltag','Ogni giorno'),('faehre','Vaporetto')],
 o=dict(turm='Campanile pendente',merl='Museo del Merletto',mart='Chiesa di San Martino',platz='Piazza Galuppi',via='Via Galuppi, negozi',coop='Supermercato Coop',fisch='Campo Pescheria',baeck='Panificio',bank='Banca',post='Posta',spiel='Parco giochi',f_str='Vaporetto, pontili B e C',f_tor='Vaporetto, pontile A',ponte='Ponte di legno per Mazzorbo',buero='Il nostro ufficio',f_maz='Vaporetto Mazzorbo',kat='Chiesa di Santa Caterina',wein='Venissa, vigna e ristorante',dom='Cattedrale e campanile con salita',fosca='Chiesa di Santa Fosca',mus='Museo di Torcello',teufel='Ponte del Diavolo',f_t='Vaporetto Torcello',strand='Spiaggia di Ca’ Savio',flug='Aeroporto Marco Polo',jes='Lido di Jesolo',ven='Venezia',mur='Murano'),
 wege=[('Spiaggia','Vaporetto per Treporti, poi bus'),('Supermercati','Lidl, MD e Crai a Ca’ Savio'),('Jesolo','In bus da Punta Sabbioni'),('Aeroporto','Taxi acqueo, o linea via Murano')],
 nav=[('haeuser','Case'),('warum','Perché Burano'),('insel','Mappa'),('wasser','Vaporetto e mare'),('achtel','⅛ Comproprietà'),('service','Servizi'),('kontakt','Contatti')],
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
 w_h='Why Burano?', tag=[('Morning','The water lies still. One fishing boat putters out.'),('Mid-morning','Fresh fish, warm bread, a chat. All on foot.'),('Lunch','A table by the canal. And nobody rushes you.'),('Afternoon','Across by ferry. Sand, waves, sea.'),('Around six','The day visitors head home. You stay.'),('Night','No cars. No noise. Just water.')],
 i_h='Your island', i_p='Tap a symbol.', inseln=['Burano','Mazzorbo','Torcello','Around'], kat=[('sehen','Sights'),('essen','Eating'),('kaufen','Shopping'),('alltag','Everyday'),('faehre','Ferry')],
 o=dict(turm='Leaning bell tower',merl='Lace museum',mart='Church of San Martino',platz='Piazza Galuppi',via='Via Galuppi, shopping street',coop='Coop supermarket',fisch='Campo Pescheria, fish square',baeck='Bakery',bank='Bank',post='Post office',spiel='Playground',f_str='Ferry, piers B and C',f_tor='Ferry, pier A',ponte='Wooden bridge to Mazzorbo',buero='Our office',f_maz='Mazzorbo ferry',kat='Church of Santa Caterina',wein='Venissa vineyard and restaurant',dom='Cathedral and bell tower you can climb',fosca='Church of Santa Fosca',mus='Torcello museum',teufel='Devil’s Bridge',f_t='Torcello ferry',strand='Ca’ Savio beach',flug='Marco Polo airport',jes='Lido di Jesolo',ven='Venice',mur='Murano'),
 wege=[('Beach','Ferry to Treporti, then bus'),('Supermarkets','Lidl, MD and Crai in Ca’ Savio'),('Jesolo','By bus from Punta Sabbioni'),('Airport','Water taxi, or public boat via Murano')],
 nav=[('haeuser','Houses'),('warum','Why Burano'),('insel','Island map'),('wasser','Ferry & beach'),('achtel','⅛ Ownership'),('service','Service'),('kontakt','Contact')],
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

# Orte aus OpenStreetMap (Stand 1.1.2027; Venedig, Murano, Flughafen nur ungefähre Ortsmitte): Insel, Kategorie, Zeichen, Breite, Länge, Textschlüssel oder Name
ORTE = [
 (0,'sehen','🔔',45.48403,12.41848,'@turm'),(0,'sehen','🧵',45.48473,12.41872,'@merl'),(0,'sehen','⛪',45.48418,12.41881,'@mart'),(0,'sehen','⛲',45.48453,12.41870,'@platz'),(0,'sehen','🌉',45.48785,12.41423,'@ponte'),
 (0,'kaufen','🛍️',45.48526,12.41790,'@via'),(0,'kaufen','🛒',45.48633,12.41523,'@coop'),(0,'kaufen','🐟',45.48475,12.41683,'@fisch'),(0,'kaufen','🥖',45.48551,12.41775,'@baeck'),
 (0,'essen','🍽️',45.48510,12.41811,'Trattoria da Romano'),(0,'essen','🍽️',45.48475,12.41636,'Trattoria al Gatto Nero'),(0,'essen','🍽️',45.48623,12.41595,'Riva Rosa'),(0,'essen','🍽️',45.48565,12.41762,'Ristorante ai Pescatori'),(0,'essen','🍽️',45.48461,12.41910,'Osteria al Museo'),(0,'essen','🍕',45.48600,12.41729,'Principe Pizzeria'),(0,'essen','🐙',45.48723,12.41664,'Fritto Misto'),(0,'essen','☕',45.48694,12.41642,'Bar Primavera'),(0,'essen','🍽️',45.48531,12.42056,'Ristorante Da Forner'),
 (0,'alltag','🏦',45.48478,12.41795,'@bank'),(0,'alltag','📮',45.48564,12.42042,'@post'),(0,'alltag','🛝',45.48613,12.41327,'@spiel'),(0,'alltag','🏠',45.48466,12.42024,'@buero'),
 (0,'faehre','⛴️',45.48760,12.41646,'@f_str'),(0,'faehre','⛴️',45.48770,12.41523,'@f_tor'),
 (1,'faehre','⛴️',45.48813,12.40954,'@f_maz'),(1,'sehen','⛪',45.48401,12.40575,'@kat'),(1,'essen','🍇',45.48830,12.41125,'@wein'),(1,'essen','🍽️',45.48809,12.40992,'Trattoria alla Maddalena'),(1,'essen','🍽️',45.48708,12.40669,'Trattoria ai Cacciatori'),(1,'sehen','🌉',45.48785,12.41423,'@ponte'),(1,'alltag','🛝',45.48910,12.41260,'@spiel'),(1,'kaufen','🛒',45.48633,12.41523,'@coop'),
 (2,'faehre','⛴️',45.49506,12.41220,'@f_t'),(2,'sehen','🌉',45.49677,12.41611,'@teufel'),(2,'sehen','🔔',45.49834,12.41932,'@dom'),(2,'sehen','⛪',45.49814,12.41873,'@fosca'),(2,'sehen','🏛️',45.49847,12.41825,'@mus'),(2,'essen','🍽️',45.49727,12.41672,'Osteria al Ponte del Diavolo'),(2,'essen','🍽️',45.49671,12.41566,'Al Trono di Attila'),(2,'essen','🍽️',45.49800,12.41719,'Villa 600'),(2,'alltag','🛝',45.49659,12.41446,'@spiel'),
 (3,'sehen','🏖️',45.44499,12.46110,'@strand'),(3,'alltag','✈️',45.50530,12.35190,'@flug'),(3,'kaufen','🎡',45.50330,12.63244,'@jes'),(3,'sehen','🛶',45.43750,12.33580,'@ven'),(3,'sehen','🏺',45.45850,12.35250,'@mur'),(3,'kaufen','🛒',45.45581,12.47090,'Lidl'),(3,'kaufen','🛒',45.45761,12.47368,'MD'),(3,'kaufen','🛒',45.45297,12.45834,'Crai'),
 (3,'alltag','🏠',45.48540,12.41680,'Burano'),
]
STRANDBILD = 'w-kitesurfer-adria'
ICON = ['<circle cx="21" cy="21" r="13"/><path d="M31 31l12 12"/>','<path d="M8 40L32 8l8 32M16 29h22"/>','<path d="M10 38l4-12L34 6l8 8-20 20zM8 44h32"/>','<path d="M8 10h26v10H8zM34 15h6v10H22v6M19 31h6v13h-6z"/>','<path d="M24 41S6 31 6 18a9 9 0 0 1 18-3 9 9 0 0 1 18 3c0 13-18 23-18 23z"/>','<path d="M8 20h26v10a11 11 0 0 1-11 11h-4A11 11 0 0 1 8 30zM34 23h4a5 5 0 0 1 0 11h-5M15 13V7M22 13V5M29 13V7"/>']
FL = [('#f6b21b','#01111F'),('#22b5b0','#01111F'),('#d6382f','#fff'),('#1f6fd1','#fff'),('#ef6fa0','#01111F'),('#1a7f50','#fff')]
HAUS = [('#f6b21b',270,'#1c6b45','ferien'),('#d6382f',310,'#14532f','zweit'),('#1f6fd1',250,'#fff','erst'),('#1f9d63',330,'#7a2f16','achtel'),('#ef6fa0',285,'#1c6b45','buchen'),('#f0812e',255,'#14406b','offen')]

def wand(r, n):
    F = [('burano-bunte-haeuser','br',2),('h-spiegelung','ho',1),('h-fondamenta','ho',3),('q-rotes-haus','',4),('l-waesche','',None),('h-gelbes-haus','ho',5),('l-restaurants','ho',None),('h-kanalhaeuser','ho',6),('w-anleger-burano','',None),('h-madonna','',7)]
    return ''.join(f'<button type="button" class="{c}"><img src="{r}fotos/{a}.jpg" alt="{e(n["alt"][k] if k is not None else "Burano")}" loading="lazy"></button>' for a,c,k in F)

def _f(titel, autor, liz, datei):
    return f'<a href="https://commons.wikimedia.org/wiki/File:{datei}" rel="noopener">{titel}</a>, {autor} (<a href="https://creativecommons.org/licenses/{liz[0]}" rel="noopener">{liz[1]}</a>)'
S4, S3 = ('by-sa/4.0','CC BY-SA 4.0'), ('by-sa/3.0','CC BY-SA 3.0')
FREMD = [('Via Vigna','Marco Ober',S4,'Via_vigna_House_entrance_in_Burano,_detail.jpg'),('Houses of Burano','Marco Ober',S4,'Houses_of_Burano_painted_with_complementary_colours.jpg'),
 ('Burano von der Fähre','Zairon',S4,'Venezia_Blick_von_der_F%C3%A4hre_auf_die_Isola_Burano_07.jpg'),('Anleger Burano','GodeNehler',S4,'Venedig_ACTV_Stop_Burano-4349.jpg'),('Kitesurfer an der Adria bei Lignano','Nem80',S3,'KItesurfing_Lignano.JPG'),('Venice Market','Modris Putns',S3,'Venice_Market,_Rialto_-_panoramio.jpg')]
FOTOS = '; '.join(_f(*x) for x in FREMD) + '.'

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
    TB = ['h-boote-lagune','w-scampi','l-osteria-am-kanal','STRAND','w-burano-von-der-faehre','l-stiller-kanal']
    tag = ''.join(f'<article><img src="{r}fotos/{b if b != "STRAND" else STRANDBILD}.jpg" alt="" loading="lazy"><div><h3>{e(a)}</h3><p>{e(x)}</p></div></article>' for b,(a,x) in zip(TB, n['tag']))
    reiter = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if i==0 else "false"}" data-i="{i}">{e(x)}</button>' for i,x in enumerate(n['inseln']))
    ZK = dict(sehen='🔔',essen='🍽️',kaufen='🛒',alltag='🏠',faehre='⛴️')
    filt = ''.join(f'<button type="button" aria-pressed="true" data-k="{k}"><span aria-hidden="true">{ZK[k]}</span> {e(x)}</button>' for k,x in n['kat'])
    orte = [[i,k,z,la,lo,n['o'][x[1:]] if x[0]=='@' else x] for i,k,z,la,lo,x in ORTE]
    wege = ''.join(f'<div><b>{e(a)}</b><span>{e(x)}</span></div>' for a,x in n['wege'])
    fc = ['#FFD166','#8fe3c8','#ffb3b3','#a9dcf3']
    fa = ''.join(f'<div style="--c:{fc[i]}"><strong>{a} <small>{e(b)}</small></strong><b>{e(c)}</b><span>{e(d)}</span></div>' for i,(a,b,c,d) in enumerate(n['fa']))
    ac = ''.join(f'<i style="--c:{c};--h:{h}%"{" class=du" if i==4 else ""}>{"<u>"+e(n["du"])+"</u>" if i==4 else ""}</i>' for i,(c,h) in enumerate([('#f6b21b',70),('#1f6fd1',82),('#1f9d63',64),('#ef6fa0',78),('#FFD166',72),('#22b5b0',84),('#8a5cc4',66),('#f0812e',76)]))
    f3 = ''.join(f'<div><b>{a}</b>{e(b)}</div>' for a,b in n['f3'])
    fl = ''.join(f'<div style="--c:{FL[i][0]};--t:{FL[i][1]}"><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[i]}</svg><span><h3>{e(a)}</h3><p>{e(b)}</p></span></div>' for i,(a,b) in enumerate(n['fl']))
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in t['faq'])
    zweck = t['zweck'][:3] + [('achtel', n['achtelw'])] + t['zweck'][3:]
    js = dict(t['js'], lang={'de':'de-DE','it':'it-IT','en':'en-IE'}[l], orte=orte, awa=n['awa'])
    js['hinweise'] = dict(js['hinweise'], achtel=n['achteli'])
    W1 = '<svg class="welle{k}" viewBox="0 0 2400 64" preserveAspectRatio="none" aria-hidden="true"><path fill="{c}" d="M0 34' + ''.join(f'q75 {-30 if i%2==0 else 30} 150 0' for i in range(16)) + 'V64H0z"/></svg>'
    def s(i): return t[i]
    return kopf + ld_teile + f'''<header class="kopf"><div class="w"><a class="logo" href="#">MY <b>Burano</b></a><nav aria-label="{t['menue']}">{nav}</nav><span class="spr" role="navigation" aria-label="{t['sprache']}">{spr}</span></div></header>
<main>
<section class="auftakt">{dia}<div class="w"><h1>{e(n['h1a'])} <em>{e(n['h1b'])}</em></h1><p>{e(n['sub'])}</p><div class="btns"><a class="btn" href="#suche">{e(n['b1'])}</a><a class="btn glas" href="#achtel">{e(n['b2'])}</a></div></div>
{W1.replace('{k}',' b').replace('{c}','#00B4D8')}{W1.replace('{k}','').replace('{c}','#8fd8f2')}</section>

<section class="zeile" id="haeuser"><h2>{e(n['z_h'])}</h2><p class="sub">{e(n['z_p'])}</p>
<div class="gasse">{haus}</div><div class="kai"></div>
<div class="wasser" aria-hidden="true"><div class="gasse">{spiegel}</div><svg class="boot" viewBox="0 0 140 46"><path fill="#fff" d="M4 22h132l-16 20H22z"/><path fill="#d6382f" d="M4 22h132l-4 6H9z"/><path fill="#1f6fd1" d="M46 8h42l8 14H40z"/><path stroke="#5d3517" stroke-width="3" d="M108 22V2"/></svg></div></section>

<section class="warum" id="warum"><h2>{e(n['w_h'])}</h2><div class="tag" tabindex="0">{tag}</div></section>

<section class="inselk" id="insel"><div class="w"><h2>{e(n['i_h'])}</h2><div class="reiter" role="tablist">{reiter}</div><div class="filt">{filt}</div></div>
<div class="ikarte"><div class="karte" id="karte" role="region" aria-label="{e(n['karte'])}"></div><div class="oliste"><p>{e(n['i_p'])}</p><ul id="oliste"></ul></div></div></section>

<section class="wand" id="farben">{wand(r,n)}</section>
<dialog class="gross" id="gross"><img src="data:," alt=""><button class="btn" type="button">{e(n['zu'])}</button></dialog>

<section class="meer" id="wasser"><div class="w"><h2>{e(n['m_h'])}</h2><div class="faehren">{fa}</div><div class="wege">{wege}</div></div></section>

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
''' + fuss(l, r).replace('</p></div></footer>', ' ' + {'de':'Fotos (zugeschnitten, Farben angepasst): ','it':'Foto (ritagliate, colori ritoccati): ','en':'Photos (cropped, colours adjusted): '}[l] + FOTOS + '</p></div></footer>') + f'''<script type="application/json" id="texte">{json.dumps(js,ensure_ascii=False)}</script>
<script src="{r}insel.js?v={V('insel.js')}"></script>
</body>
</html>
'''
