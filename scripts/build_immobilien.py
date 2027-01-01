#!/usr/bin/env python3
"""Baut die Immobilienseiten von myburano.com (DE, IT, EN), dazu robots.txt und sitemap.xml.
Texte unten ändern, dann:  python3 scripts/build_immobilien.py
Kontakt-E-Mail: Umgebungsvariable MYBURANO_MAIL setzen. Ohne sie erscheint kein E-Mail-Knopf."""
import json, html, os, pathlib, datetime
W = pathlib.Path(__file__).resolve().parent.parent
B = 'https://myburano.com/'
HEUTE = datetime.date.today().isoformat()
TEL, TELA = '+393774128760', '+39 377 412 8760'
MAIL = os.environ.get('MYBURANO_MAIL', '')
WA = 'https://wa.me/393774128760'
e = html.escape
FARBE = {'ferien': '#FFD166', 'zweit': '#00B4D8', 'erst': '#FF6B6B'}

T = {}
T['de'] = dict(
 pfad='', locale='de_DE', titel='Haus kaufen auf Burano, Mazzorbo und Torcello | MyBurano',
 desc='Haus oder Wohnung auf Burano, Mazzorbo oder Torcello kaufen: als Ferienwohnung, Zweitwohnsitz oder Erstwohnsitz. Mit Büro, Architekten und Handwerkern vor Ort.',
 buero='Büro auf Burano: Terra Nova 112', nav=[('suche','Suchauftrag'),('nutzung','Nutzung'),('service','Leistungen'),('inseln','Inseln'),('fragen','Fragen'),('kontakt','Kontakt')],
 h1='Ihr Haus auf Burano, Mazzorbo oder Torcello', intro='Sagen Sie uns, was Sie suchen und wofür. Unser Büro auf Burano sucht mit, prüft die Unterlagen und begleitet Kauf, Umbau und Betreuung.',
 frage='Wofür suchen Sie?', ziel={'ferien':('Ferienwohnung','Selbst nutzen und an Gäste vermieten'),'zweit':('Zweitwohnsitz','Ihr eigenes Haus für freie Wochen'),'erst':('Erstwohnsitz','Ganz auf die Insel ziehen')},
 bild1='Reihe bunter Häuser auf Burano in Gelb, Grün, Rosa und Blau',
 s_h='Ihr Suchauftrag', s_p='Je genauer Ihre Angaben, desto gezielter können wir vor Ort suchen. Pflicht ist nur die erste Frage.',
 f=dict(zweck='Wofür suchen Sie?', insel='Auf welcher Insel?', objekt='Was soll es sein?', groesse='Wohnfläche', budget='Budget für den Kauf', zeit='Wann möchten Sie kaufen?', wunsch='Was ist Ihnen wichtig?', hilfe='Wobei sollen wir helfen?', notiz='Was sollten wir noch wissen?', name='Ihr Name', mail='E-Mail', tel='Telefon oder WhatsApp'),
 zweck=[('ferien','Ferienwohnung'),('zweit','Zweitwohnsitz'),('erst','Erstwohnsitz'),('offen','Noch offen')],
 insel=['Burano','Mazzorbo','Torcello'], art=['Haus','Wohnung'], zustand=['Bezugsfertig','Zum Renovieren'],
 groesse=['bis 60 m²','60 bis 90 m²','90 bis 120 m²','über 120 m²'], budget=['bis 200.000 €','200.000 bis 350.000 €','350.000 bis 500.000 €','500.000 bis 750.000 €','über 750.000 €'], zeit=['So bald wie möglich','In den nächsten 6 Monaten','In 6 bis 12 Monaten','Ich informiere mich erst'],
 wunsch=['Kanallage','Blick auf die Lagune','Garten oder Hof','Dachterrasse','Bootsliegeplatz','Ruhige Gasse','Erdgeschoss ohne Treppen'],
 hilfe=['Besichtigung','Architekt','Handwerker','Notar','Genehmigungen','Reinigung','Gästeservice','Frühstück'],
 egal='Keine Angabe', z_h='Ihre Angaben', wa='Per WhatsApp senden', em='Per E-Mail senden', klein='WhatsApp öffnet sich mit dem fertigen Text. Gesendet wird erst, wenn Sie dort auf Senden tippen.', ds='Datenschutz',
 js=dict(zweck='Nutzung',insel='Insel',objekt='Objekt',groesse='Wohnfläche',budget='Budget',zeit='Zeitpunkt',wunsch='Wünsche',hilfe='Hilfe bei',notiz='Notiz',name='Name',kontakt='Kontakt',leer='Noch nichts ausgewählt.',fehlt='Bitte wählen Sie zuerst, wofür Sie suchen.',anrede='Guten Tag, hier ist mein Suchauftrag:',betreff='Suchauftrag Immobilie in der Lagune',
  hinweise=dict(ferien='Für die Vermietung an Gäste braucht das Haus eine Anmeldung und eine Kennnummer. Wir prüfen vor dem Kauf, ob das beim Objekt möglich ist.',zweit='Beim Zweitwohnsitz fallen höhere Kaufsteuern an als beim Erstwohnsitz. Wir rechnen die Nebenkosten mit Ihnen durch.',erst='Wer den Wohnsitz rechtzeitig in die Gemeinde Venedig verlegt, zahlt unter bestimmten Bedingungen deutlich weniger Kaufsteuer.',offen='Kein Problem. Wir besprechen mit Ihnen, welche Nutzung zu Ihrem Plan passt.')),
 n_h='Drei Wege, ein Haus in der Lagune zu nutzen', n_p='Die geplante Nutzung entscheidet über Steuern, Papiere und darüber, welches Haus passt. Deshalb fragen wir zuerst danach.',
 nutz={'ferien':('Ferienwohnungen sind auf Burano weiterhin möglich. Der Weg ist aufwendiger als früher und verlangt mehr Papiere. Wir bereiten sie mit Ihnen vor.',['Anmeldung als touristische Vermietung und Kennnummer CIN','Sicherheitsausstattung im Haus, etwa Gas- und CO-Melder und Feuerlöscher','Reinigung, Gästeservice und Frühstück über uns']),
  'zweit':('Ein eigenes Haus für Wochenenden, Sommer und Winter. Wenn Sie nicht da sind, schauen wir nach dem Rechten.',['Überblick über Kaufnebenkosten und laufende Gemeindesteuer','Umbau mit Architekt und Handwerkern von hier','Haus gereinigt und vorbereitet, wenn Sie ankommen']),
  'erst':('Leben unter Nachbarn statt Urlaub auf Zeit. Wir helfen beim Kauf und bei den Schritten danach.',['Prüfung, ob der Steuervorteil für die erste Wohnung greift','Hilfe bei Steuernummer und Anmeldung des Wohnsitzes','Kontakte im Alltag, vom Installateur bis zum Bootsbauer'])},
 mehr='Mehr dazu',
 h_h='Alles aus einer Hand, direkt auf der Insel', h_p='Sie brauchen in Italien nicht fünf verschiedene Ansprechpartner zu suchen. Unser Büro koordiniert alle Beteiligten.',
 hand=[('Suchen und besichtigen','Wir hören uns auf den Inseln um, schauen Häuser vorab an und gehen mit Ihnen durch die Räume.'),('Prüfen und planen','Architekten vor Ort beurteilen Substanz, Pläne und Genehmigungen und schätzen den Umbau.'),('Kaufen beim Notar','Wir vermitteln Notare und bereiten den Termin mit Ihnen vor. Die Wahl des Notars liegt bei Ihnen.'),('Umbauen und renovieren','Handwerker, die die Häuser der Lagune kennen, mit einem Ansprechpartner für Sie.'),('Reinigen und betreuen','Wir organisieren Reinigungs- und Servicekräfte für Eigentümer und Gäste.'),('Frühstück ins Haus','Auf Wunsch versorgen wir Ihr Haus und Ihre Gäste mit Frühstück.')],
 bild2='Haus auf Burano mit abgeplatztem Putz und alten Fensterläden',
 i_h='Drei Inseln, drei Arten zu wohnen', inseln=[('Burano','Bunte Häuser, Kanäle und Nachbarschaft. Hier liegt unser Büro. Die meisten Häuser sind schmal und haben zwei oder drei Etagen. Wer die Fassade streichen will, braucht eine Genehmigung für die Farbe.'),('Mazzorbo','Nur eine Holzbrücke von Burano entfernt, mit Gärten, Weinberg und viel Ruhe. Gut für alle, die Grün am Haus suchen.'),('Torcello','Die stille Insel mit der alten Kathedrale und wenigen Bewohnern. Häuser kommen selten auf den Markt, deshalb lohnt ein Suchauftrag.')],
 bilder=['Uferplatz auf Burano mit Blick auf die Lagune','Kanal auf Burano mit Booten und bunten Häusern','Hausfassaden auf Burano mit Wäscheleine'],
 q_h='Häufige Fragen', faq=[('Kann ich auf Burano noch eine Ferienwohnung kaufen und vermieten?','Ja, das ist zurzeit möglich. Nötig sind unter anderem eine Anmeldung als touristische Vermietung und die nationale Kennnummer CIN. Die Stadt Venedig darf die Vermietung stärker begrenzen und berät darüber. Wir klären den aktuellen Stand vor jedem Kauf.'),
  ('Wie hoch sind die Kaufsteuern?','Beim Kauf von privat beträgt die Registersteuer in der Regel 9 Prozent, mit dem Vorteil für die erste Wohnung 2 Prozent. Berechnet wird sie meist auf den Katasterwert, der oft unter dem Kaufpreis liegt. Dazu kommen Notar und weitere Gebühren.'),
  ('Was gilt für den Erstwohnsitz?','Für den Steuervorteil müssen Sie unter anderem innerhalb von 18 Monaten nach dem Kauf in der Gemeinde Venedig gemeldet sein. Burano, Mazzorbo und Torcello gehören dazu.'),
  ('Dürfen Ausländer in der Lagune kaufen?','EU-Bürger kaufen wie Italiener und brauchen eine italienische Steuernummer. Bei Käufern aus anderen Ländern hängt es vom Herkunftsland oder vom Aufenthaltstitel ab. Das klären wir vorab.'),
  ('Warum sehe ich hier keine lange Liste von Häusern?','Auf den kleinen Inseln wechselt vieles über persönliche Kontakte den Besitzer. Mit Ihrem Suchauftrag wissen wir genau, worauf wir achten sollen.')],
 stand='Stand Januar 2027. Die Angaben zu Steuern und Vermietung sind ein Überblick und ersetzen keine Beratung durch Notar oder Steuerberater.',
 k_h='Sprechen Sie mit uns auf Burano', k_p='Auf Deutsch, Italienisch oder Englisch. Schreiben Sie uns oder kommen Sie im Büro vorbei.', anruf='Anrufen', start='Suchauftrag starten',
 links=[('burano/','Ferien auf Burano buchen'),('shop/','Burano Shop'),('https://myvenezia.com','Unterkünfte in der Lagune'),('https://friesh-stack.github.io/venezia/','Geschichte der Lagune'),('https://ostseebad-mönchgut.de','Ferien auf Rügen'),('datenschutz.html#impressum','Impressum'),('datenschutz.html','Datenschutz')], sig='Ein friesh-stack Projekt', sprache='Sprache', menue='Hauptmenü')

T['it'] = dict(
 pfad='it/', locale='it_IT', titel='Case in vendita a Burano, Mazzorbo e Torcello | MyBurano',
 desc='Comprare casa a Burano, Mazzorbo o Torcello: come casa vacanze, seconda casa o prima casa. Con ufficio, architetti e artigiani sul posto.',
 buero='Ufficio a Burano: Terra Nova 112', nav=[('suche','Richiesta'),('nutzung','Utilizzo'),('service','Servizi'),('inseln','Isole'),('fragen','Domande'),('kontakt','Contatti')],
 h1='La vostra casa a Burano, Mazzorbo o Torcello', intro='Diteci che cosa cercate e per quale uso. Il nostro ufficio a Burano cerca con voi, controlla i documenti e vi segue in acquisto, lavori e gestione.',
 frage='Per quale uso cercate?', ziel={'ferien':('Casa vacanze','Per voi e da affittare agli ospiti'),'zweit':('Seconda casa','Una casa vostra per il tempo libero'),'erst':('Prima casa','Trasferirsi a vivere sull’isola')},
 bild1='Fila di case colorate a Burano in giallo, verde, rosa e blu',
 s_h='La vostra richiesta', s_p='Più dettagli ci date, più la ricerca sul posto sarà mirata. Solo la prima domanda è obbligatoria.',
 f=dict(zweck='Per quale uso cercate?', insel='Su quale isola?', objekt='Che cosa cercate?', groesse='Superficie', budget='Budget per l’acquisto', zeit='Quando vorreste comprare?', wunsch='Che cosa è importante per voi?', hilfe='In che cosa possiamo aiutarvi?', notiz='Che cos’altro dovremmo sapere?', name='Nome', mail='E-mail', tel='Telefono o WhatsApp'),
 zweck=[('ferien','Casa vacanze'),('zweit','Seconda casa'),('erst','Prima casa'),('offen','Da decidere')],
 insel=['Burano','Mazzorbo','Torcello'], art=['Casa','Appartamento'], zustand=['Pronta da abitare','Da ristrutturare'],
 groesse=['fino a 60 m²','da 60 a 90 m²','da 90 a 120 m²','oltre 120 m²'], budget=['fino a 200.000 €','da 200.000 a 350.000 €','da 350.000 a 500.000 €','da 500.000 a 750.000 €','oltre 750.000 €'], zeit=['Appena possibile','Entro 6 mesi','Tra 6 e 12 mesi','Per ora mi informo'],
 wunsch=['Sul canale','Vista laguna','Giardino o corte','Altana o terrazza','Posto barca','Calle tranquilla','Piano terra senza scale'],
 hilfe=['Visita','Architetto','Artigiani','Notaio','Permessi','Pulizie','Accoglienza ospiti','Colazione'],
 egal='Nessuna indicazione', z_h='I vostri dati', wa='Invia con WhatsApp', em='Invia per e-mail', klein='Si apre WhatsApp con il testo già pronto. Il messaggio parte solo quando premete Invia.', ds='Privacy (in tedesco)',
 js=dict(zweck='Utilizzo',insel='Isola',objekt='Immobile',groesse='Superficie',budget='Budget',zeit='Tempi',wunsch='Desideri',hilfe='Aiuto per',notiz='Note',name='Nome',kontakt='Contatto',leer='Ancora nessuna scelta.',fehlt='Scegliete prima per quale uso cercate.',anrede='Buongiorno, ecco la mia richiesta:',betreff='Richiesta immobile in laguna',
  hinweise=dict(ferien='Per affittare agli ospiti servono una comunicazione e un codice identificativo. Prima dell’acquisto verifichiamo se per l’immobile è possibile.',zweit='Per la seconda casa le imposte d’acquisto sono più alte che per la prima. Calcoliamo insieme le spese accessorie.',erst='Chi trasferisce per tempo la residenza nel Comune di Venezia paga, a certe condizioni, imposte molto più basse.',offen='Nessun problema. Vediamo insieme quale uso si adatta al vostro progetto.')),
 n_h='Tre modi di vivere una casa in laguna', n_p='L’uso previsto decide imposte, documenti e quale casa fa per voi. Per questo è la nostra prima domanda.',
 nutz={'ferien':('A Burano le case vacanze sono ancora possibili. Il percorso è più impegnativo di un tempo e richiede più documenti. Li prepariamo con voi.',['Comunicazione di locazione turistica e codice CIN','Dotazioni di sicurezza, come rilevatori di gas e CO ed estintori','Pulizie, accoglienza e colazione con noi']),
  'zweit':('Una casa vostra per fine settimana, estate e inverno. Quando non ci siete, la teniamo d’occhio noi.',['Quadro chiaro di spese d’acquisto e imposta comunale','Lavori con architetto e artigiani del posto','Casa pulita e pronta al vostro arrivo']),
  'erst':('Vivere tra vicini, non da turisti. Vi aiutiamo nell’acquisto e nei passi successivi.',['Verifica delle agevolazioni prima casa','Aiuto per codice fiscale e residenza','Contatti per ogni giorno, dall’idraulico al cantiere nautico'])},
 mehr='',
 h_h='Un solo riferimento, direttamente sull’isola', h_p='Non dovete cercare cinque interlocutori diversi. Il nostro ufficio coordina tutti.',
 hand=[('Cercare e visitare','Chiediamo sulle isole, vediamo le case in anticipo e le visitiamo con voi.'),('Verificare e progettare','Gli architetti sul posto valutano struttura, planimetrie e permessi e stimano i lavori.'),('Comprare dal notaio','Vi mettiamo in contatto con notai e prepariamo con voi l’appuntamento. La scelta del notaio è vostra.'),('Ristrutturare','Artigiani che conoscono le case della laguna, con un unico referente per voi.'),('Pulire e gestire','Organizziamo personale per pulizie e servizi, per proprietari e ospiti.'),('Colazione a casa','Su richiesta portiamo la colazione a voi e ai vostri ospiti.')],
 bild2='Casa a Burano con intonaco scrostato e vecchie persiane',
 i_h='Tre isole, tre modi di abitare', inseln=[('Burano','Case colorate, canali e vita di vicinato. Qui c’è il nostro ufficio. Le case sono spesso strette, su due o tre piani. Per ridipingere la facciata serve l’autorizzazione per il colore.'),('Mazzorbo','A un ponte di legno da Burano, con orti, vigna e molta quiete. Ideale per chi cerca verde intorno a casa.'),('Torcello','L’isola silenziosa con l’antica cattedrale e pochi abitanti. Le case in vendita sono rare, per questo conviene lasciarci una richiesta.')],
 bilder=['Riva di Burano con vista sulla laguna','Canale di Burano con barche e case colorate','Facciate di Burano con panni stesi'],
 q_h='Domande frequenti', faq=[('Si può ancora comprare e affittare una casa vacanze a Burano?','Sì, al momento è possibile. Servono tra l’altro la comunicazione di locazione turistica e il codice nazionale CIN. Il Comune di Venezia può introdurre limiti più severi e ne sta discutendo. Verifichiamo la situazione prima di ogni acquisto.'),
  ('Quanto sono le imposte d’acquisto?','Comprando da un privato l’imposta di registro è di norma del 9 per cento, del 2 per cento con le agevolazioni prima casa. Di solito si calcola sul valore catastale, spesso inferiore al prezzo. Si aggiungono notaio e altre spese.'),
  ('Che cosa vale per la prima casa?','Per le agevolazioni occorre, tra l’altro, avere la residenza nel Comune di Venezia entro 18 mesi dall’acquisto. Burano, Mazzorbo e Torcello ne fanno parte.'),
  ('Gli stranieri possono comprare in laguna?','I cittadini UE comprano come gli italiani e hanno bisogno del codice fiscale. Per gli altri dipende dal Paese di origine o dal titolo di soggiorno. Lo chiariamo prima.'),
  ('Perché non vedo un lungo elenco di case?','Nelle isole piccole molte case passano di mano tramite contatti personali. Con la vostra richiesta sappiamo che cosa cercare.')],
 stand='Aggiornato a gennaio 2027. Le informazioni su imposte e affitti sono indicative e non sostituiscono il notaio o il commercialista.',
 k_h='Parlate con noi a Burano', k_p='In italiano, tedesco o inglese. Scriveteci o passate in ufficio.', anruf='Chiama', start='Invia una richiesta',
 links=[('burano/','Prenotare una vacanza a Burano'),('shop/','Burano Shop'),('https://myvenezia.com','Alloggi in laguna'),('https://friesh-stack.github.io/venezia/','Storia della laguna'),('datenschutz.html#impressum','Note legali (in tedesco)'),('datenschutz.html','Privacy (in tedesco)')], sig='Un progetto friesh-stack', sprache='Lingua', menue='Menu principale')

T['en'] = dict(
 pfad='en/', locale='en_GB', titel='Buy a house on Burano, Mazzorbo or Torcello | MyBurano',
 desc='Buy a house or flat on Burano, Mazzorbo or Torcello as a holiday home, second home or main residence. With an office, architects and tradespeople on the island.',
 buero='Office on Burano: Terra Nova 112', nav=[('suche','Your search'),('nutzung','Use'),('service','Services'),('inseln','Islands'),('fragen','Questions'),('kontakt','Contact')],
 h1='Your house on Burano, Mazzorbo or Torcello', intro='Tell us what you are looking for and how you will use it. Our office on Burano searches with you, checks the paperwork and sees you through purchase, renovation and upkeep.',
 frage='How will you use it?', ziel={'ferien':('Holiday let','For yourself and for paying guests'),'zweit':('Second home','Your own house for free weeks'),'erst':('Main residence','Moving to the island for good')},
 bild1='Row of colourful houses on Burano in yellow, green, pink and blue',
 s_h='Tell us what you need', s_p='The more detail you give, the better we can search on the islands. Only the first question is required.',
 f=dict(zweck='How will you use it?', insel='Which island?', objekt='What are you looking for?', groesse='Living space', budget='Purchase budget', zeit='When would you like to buy?', wunsch='What matters to you?', hilfe='What can we help with?', notiz='Anything else we should know?', name='Your name', mail='Email', tel='Phone or WhatsApp'),
 zweck=[('ferien','Holiday let'),('zweit','Second home'),('erst','Main residence'),('offen','Not sure yet')],
 insel=['Burano','Mazzorbo','Torcello'], art=['House','Flat'], zustand=['Ready to move in','To renovate'],
 groesse=['up to 60 m²','60 to 90 m²','90 to 120 m²','over 120 m²'], budget=['up to €200,000','€200,000 to €350,000','€350,000 to €500,000','€500,000 to €750,000','over €750,000'], zeit=['As soon as possible','Within 6 months','In 6 to 12 months','Just finding out for now'],
 wunsch=['On a canal','Lagoon view','Garden or courtyard','Roof terrace','Boat mooring','Quiet lane','Ground floor, no stairs'],
 hilfe=['Viewings','Architect','Tradespeople','Notary','Permits','Cleaning','Guest service','Breakfast'],
 egal='Not specified', z_h='Your details', wa='Send by WhatsApp', em='Send by email', klein='WhatsApp opens with the text ready. Nothing is sent until you press Send there.', ds='Privacy (in German)',
 js=dict(zweck='Use',insel='Island',objekt='Property',groesse='Living space',budget='Budget',zeit='Timing',wunsch='Wishes',hilfe='Help with',notiz='Note',name='Name',kontakt='Contact',leer='Nothing selected yet.',fehlt='Please choose how you will use the property first.',anrede='Hello, here is what I am looking for:',betreff='Property search in the lagoon',
  hinweise=dict(ferien='Letting to guests requires a registration and an ID code. Before you buy, we check whether this is possible for the property.',zweit='Purchase taxes are higher for a second home than for a main residence. We work through the extra costs with you.',erst='If you move your residence to the municipality of Venice in time, you may pay far less purchase tax, subject to conditions.',offen='No problem. We will talk through which use fits your plans.')),
 n_h='Three ways to use a house in the lagoon', n_p='How you plan to use the house decides the taxes, the paperwork and which property suits you. That is why we ask first.',
 nutz={'ferien':('Holiday lets are still possible on Burano. It takes more effort and more paperwork than it used to. We prepare it with you.',['Registration as a tourist let and the national CIN code','Safety equipment such as gas and CO detectors and fire extinguishers','Cleaning, guest service and breakfast through us']),
  'zweit':('A house of your own for weekends, summer and winter. We keep an eye on it while you are away.',['Clear overview of purchase costs and annual municipal tax','Renovation with a local architect and local trades','House cleaned and ready when you arrive']),
  'erst':('Living among neighbours, not as a visitor. We help with the purchase and the steps that follow.',['Check whether the main-home tax relief applies','Help with your Italian tax code and registering your residence','Everyday contacts, from plumber to boatyard'])},
 mehr='',
 h_h='One contact for everything, right on the island', h_p='You do not need to find five different people in Italy. Our office coordinates everyone involved.',
 hand=[('Search and view','We ask around on the islands, look at houses in advance and walk through them with you.'),('Check and plan','Local architects assess the structure, plans and permits and estimate the building work.'),('Buy at the notary','We put you in touch with notaries and prepare the appointment with you. The choice of notary is yours.'),('Renovate','Tradespeople who know lagoon houses, with one contact for you.'),('Clean and look after','We arrange cleaning and service staff for owners and guests.'),('Breakfast at home','On request we bring breakfast to you and your guests.')],
 bild2='House on Burano with flaking plaster and old shutters',
 i_h='Three islands, three ways to live', inseln=[('Burano','Colourful houses, canals and close neighbours. Our office is here. Most houses are narrow, with two or three floors. Repainting a façade needs approval for the colour.'),('Mazzorbo','Just a wooden bridge away from Burano, with gardens, a vineyard and plenty of quiet. Good if you want green around the house.'),('Torcello','The silent island with its ancient cathedral and few residents. Houses rarely come up for sale, so it pays to leave us your search.')],
 bilder=['Waterfront square on Burano facing the lagoon','Canal on Burano with boats and colourful houses','House fronts on Burano with a washing line'],
 q_h='Common questions', faq=[('Can I still buy and let a holiday home on Burano?','Yes, at the moment you can. Among other things you need to register the property as a tourist let and obtain the national CIN code. The city of Venice may set tighter limits and is discussing them. We check the current position before every purchase.'),
  ('How much is purchase tax?','When you buy from a private seller, registration tax is normally 9 per cent, or 2 per cent with main-home relief. It is usually based on the cadastral value, which is often below the price. Notary and other fees come on top.'),
  ('What applies to a main residence?','To get the tax relief you must, among other conditions, be registered as resident in the municipality of Venice within 18 months of buying. Burano, Mazzorbo and Torcello are part of it.'),
  ('Can foreigners buy in the lagoon?','EU citizens buy on the same terms as Italians and need an Italian tax code. For others it depends on their home country or residence permit. We clarify this in advance.'),
  ('Why is there no long list of houses here?','On the small islands many homes change hands through personal contacts. Your search tells us exactly what to look out for.')],
 stand='As of January 2027. The information on tax and letting is an overview and does not replace advice from a notary or tax adviser.',
 k_h='Talk to us on Burano', k_p='In English, German or Italian. Write to us or drop by the office.', anruf='Call', start='Start your search',
 links=[('burano/','Book a holiday on Burano'),('shop/','Burano Shop'),('https://myvenezia.com','Stays in the lagoon'),('https://friesh-stack.github.io/venezia/','History of the lagoon'),('datenschutz.html#impressum','Legal notice (in German)'),('datenschutz.html','Privacy (in German)')], sig='A friesh-stack project', sprache='Language', menue='Main menu')

# Deutsche Unterseiten: Datei, Zweck, Menüname, Titel, Beschreibung, H1, Bild, Bildtext, Einleitung, Abschnitte
U = [
 ('ferienwohnung-burano-kaufen.html','ferien','Ferienwohnung kaufen','Ferienwohnung auf Burano kaufen und vermieten | MyBurano','Ferienwohnung auf Burano kaufen: welche Papiere Sie zum Vermieten brauchen, was sich ändern kann und wie wir Reinigung, Gästeservice und Frühstück übernehmen.','Ferienwohnung auf Burano kaufen','burano-kanal-boote','Kanal auf Burano mit Booten','Eine Ferienwohnung auf Burano können Sie selbst nutzen und in der übrigen Zeit an Gäste vermieten. Das ist weiterhin möglich, braucht aber mehr Vorbereitung als früher.',
  [('Welche Papiere brauchen Sie?','Die Wohnung wird als touristische Vermietung angemeldet, bevor die ersten Gäste kommen. Dazu gehört die nationale Kennnummer CIN. Sie muss am Haus und in jeder Anzeige stehen. Gäste werden gemeldet, und die Ortstaxe wird abgeführt. Im Haus sind Gas- und CO-Melder sowie Feuerlöscher Pflicht.'),
   ('Was kann sich ändern?','Ein nationales Gesetz erlaubt der Stadt Venedig, die Vermietung stärker zu begrenzen, etwa ab 120 Tagen im Jahr. Nach Presseberichten war bis November 2026 keine solche Regelung beschlossen. Planen Sie deshalb so, dass sich das Haus auch mit weniger Gästetagen für Sie lohnt. Vor dem Kauf fragen wir den aktuellen Stand ab.'),
   ('Worauf achten wir beim Haus?','Auf einen gültigen Grundriss im Kataster, auf die Abwasserlösung und darauf, ob das Haus bei Hochwasser geschützt ist. Ein Architekt von hier schaut sich das vor dem Notartermin an.'),
   ('Wer kümmert sich um die Gäste?','Wir organisieren Reinigungs- und Servicekräfte und bringen auf Wunsch Frühstück ins Haus. Wie das aussieht, zeigt unsere eigene Ferienwohnung Blue Lagune auf Burano.')]),
 ('zweitwohnsitz-burano.html','zweit','Zweitwohnsitz','Zweitwohnsitz auf Burano: Haus in der Lagune kaufen | MyBurano','Zweitwohnsitz auf Burano, Mazzorbo oder Torcello: Kaufsteuern, laufende Kosten und wie wir Ihr Haus betreuen, wenn Sie nicht da sind.','Ein Zweitwohnsitz auf Burano','burano-hausfassaden','Hausfassaden auf Burano mit Wäscheleine','Ein eigenes Haus in der Lagune, in das Sie fahren, wann Sie möchten. Sie behalten Ihren Hauptwohnsitz, wir kümmern uns vor Ort.',
  [('Mit welchen Steuern rechnen Sie?','Beim Kauf von privat beträgt die Registersteuer in der Regel 9 Prozent. Grundlage ist meist der Katasterwert, der oft unter dem Kaufpreis liegt. Für Zweitwohnungen fällt außerdem jedes Jahr die Gemeindesteuer IMU an.'),
   ('Was passiert, wenn Sie nicht da sind?','Salzluft und Feuchtigkeit setzen Häusern in der Lagune zu. Regelmäßiges Lüften und Nachsehen hilft. Wir organisieren Kontrolle, Reinigung und kleine Reparaturen.'),
   ('Können Sie später vermieten?','Oft ja, wenn das Haus die Voraussetzungen erfüllt. Sagen Sie uns gleich im Suchauftrag, ob das für Sie infrage kommt. Dann achten wir von Anfang an darauf.')]),
 ('erstwohnsitz-burano.html','erst','Erstwohnsitz','Auf Burano wohnen: Erstwohnsitz in der Lagune | MyBurano','Nach Burano ziehen: Steuervorteil für die erste Wohnung, Anmeldung in der Gemeinde Venedig und Hilfe bei Kauf und Umbau.','Ganz auf Burano wohnen','burano-kanal-fondamenta','Uferweg und Kanal auf Burano','Abends, wenn die Tagesgäste abgereist sind, gehört die Insel den Bewohnern. Wenn Sie dazugehören möchten, begleiten wir Sie beim Kauf und beim Ankommen.',
  [('Wie viel Kaufsteuer sparen Sie?','Mit dem Vorteil für die erste Wohnung sinkt die Registersteuer beim Kauf von privat von 9 auf 2 Prozent. Dafür gelten Bedingungen. Sie müssen zum Beispiel innerhalb von 18 Monaten in der Gemeinde Venedig gemeldet sein und dürfen dort keine andere Wohnung besitzen. Ob es bei Ihnen passt, prüft der Notar.'),
   ('Welche Schritte kommen auf Sie zu?','Sie brauchen eine italienische Steuernummer, ein Konto für die Zahlung und nach dem Einzug die Anmeldung bei der Gemeinde. Wir sagen Ihnen, in welcher Reihenfolge das sinnvoll ist.'),
   ('Wie lebt es sich auf der Insel?','Burano ist autofrei. Einkäufe und Umzüge laufen über Boot und Handkarren, nach Venedig fährt der Vaporetto. Kommen Sie am besten auch einmal im Winter zu Besuch, bevor Sie sich entscheiden.')]),
 ('immobilien-mazzorbo.html','','Mazzorbo','Haus kaufen auf Mazzorbo, Lagune von Venedig | MyBurano','Haus oder Wohnung auf Mazzorbo kaufen: die grüne Insel neben Burano. Suchauftrag, Architekten und Handwerker vor Ort.','Haus kaufen auf Mazzorbo','burano-uferplatz-lagune','Uferplatz auf Burano mit Blick auf die Lagune','Mazzorbo liegt direkt neben Burano, eine lange Holzbrücke verbindet die Inseln. Hier gibt es Gärten, einen Weinberg und mehr Abstand zwischen den Häusern.',
  [('Für wen passt Mazzorbo?','Für alle, die Ruhe und Grün suchen und trotzdem zu Fuß auf Burano einkaufen oder essen möchten.'),
   ('Worauf achten wir?','Auf Grundstücksgrenzen, Zugang zum Wasser und die Frage, was im Garten gebaut werden darf. Das klären Architekt und Gemeinde vor dem Kauf.'),
   ('Wie finden wir Ihr Haus?','Das Angebot ist klein. Mit Ihrem Suchauftrag fragen wir gezielt nach und melden uns, sobald etwas passt.')]),
 ('immobilien-torcello.html','','Torcello','Haus kaufen auf Torcello, Lagune von Venedig | MyBurano','Immobilien auf Torcello: seltene Häuser auf der stillen Insel der Lagune. Mit Suchauftrag und Begleitung durch unser Büro auf Burano.','Haus kaufen auf Torcello','burano-kanal-zur-lagune','Kanal auf Burano, der in die Lagune führt','Torcello gehört zu den ältesten Siedlungen der Lagune. Heute leben dort nur wenige Menschen, zwischen Kathedrale, Kanälen und Wiesen.',
  [('Für wen passt Torcello?','Für Menschen, die Stille suchen und denen kurze Wege nicht so wichtig sind. Geschäfte und Nachbarschaft finden Sie eine kurze Bootsfahrt entfernt auf Burano.'),
   ('Worauf achten wir?','Auf Denkmal- und Landschaftsschutz, auf Anschlüsse und darauf, wie Baumaterial zum Haus kommt. Das beeinflusst Kosten und Dauer eines Umbaus stark.'),
   ('Wie finden wir Ihr Haus?','Häuser auf Torcello werden selten angeboten. Ein Suchauftrag mit klaren Angaben ist hier der beste Weg.')]),
]
MEHR = {'ferien':U[0][0],'zweit':U[1][0],'erst':U[2][0]}

def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</','<\\/') + '</script>'
FIRMA = {'@context':'https://schema.org','@type':'LocalBusiness','@id':B+'#firma','name':'MyBurano','url':B,'image':B+'fotos/vorschau.jpg','telephone':TEL,
 'address':{'@type':'PostalAddress','streetAddress':'Terra Nova 112','postalCode':'30142','addressLocality':'Burano, Venezia','addressCountry':'IT'},'areaServed':['Burano','Mazzorbo','Torcello'],'knowsLanguage':['de','it','en']}

def kopf(l, r, url, titel, desc, alt, extra=''):
    t = T[l]
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title>
<meta name="claude:search" content="{e(desc)} Immobilienseite mit Suchauftrag zum Anklicken, Fotos bunter Häuser, Lagunenblau und Gold.">
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
{alt}<meta property="og:type" content="website"><meta property="og:site_name" content="MyBurano"><meta property="og:title" content="{e(titel)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{B}fotos/vorschau.jpg"><meta property="og:locale" content="{t['locale']}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#01111F">
<link rel="icon" href="{r}icon-192.png">
<link rel="preload" href="{r}fonts/outfit.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}immo.css">
{extra}</head>
<body>
'''
def start(l, r): return r + T[l]['pfad'] + 'index.html'
def leiste(l, r, heim):
    t = T[l]
    spr = ''.join(f'<a href="{start(x,r)}" hreflang="{x}"{" aria-current=true" if x==l else ""}>{n}</a>' for x,n in (('de','Deutsch'),('it','Italiano'),('en','English')))
    nav = ''.join(f'<a href="{heim}#{i}">{e(n)}</a>' for i,n in t['nav'])
    return f'''<div class="oben"><div class="w"><span>{e(t['buero'])} · <a href="tel:{TEL}">{TELA}</a></span><span class="spr" role="navigation" aria-label="{t['sprache']}">{spr}</span></div></div>
<header class="kopf"><div class="w"><a class="logo" href="{heim or '#'}">My<b>Burano</b></a><nav aria-label="{t['menue']}">{nav}</nav></div></header>
'''
def fuss(l, r):
    t = T[l]
    li = list(t['links'])
    if l == 'de': li = [(u[0], u[2]) for u in U] + li
    a = ''.join(f'<a href="{h if h.startswith("http") else r+h}">{e(n)}</a>' for h,n in li)
    return f'<footer><div class="w"><div class="l">{a}</div><p>MyBurano, Terra Nova 112, 30142 Burano (VE). {e(t["sig"])}.</p></div></footer>\n'

def chips(name, werte, typ='checkbox'):
    o = ''
    for w in werte:
        v, n = w if isinstance(w, tuple) else (w, w)
        o += f'<label><input type="{typ}" name="{name}" value="{e(v)}"><span>{e(n)}</span></label>'
    return o
def wahl(i, t):
    return f'<label for="{i}">{e(t["f"][i])}<select id="{i}"><option value="">{e(t["egal"])}</option>' + ''.join(f'<option>{e(x)}</option>' for x in t[i]) + '</select></label>'

def startseite(l):
    t = T[l]; r = '../' if t['pfad'] else ''; f = t['f']; url = B + t['pfad']
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{B}{T[x]["pfad"]}">\n' for x in T) + f'<link rel="alternate" hreflang="x-default" href="{B}en/">\n'
    faq = {'@context':'https://schema.org','@type':'FAQPage','inLanguage':l,'mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in t['faq']]}
    h = kopf(l, r, url, t['titel'], t['desc'], alt, ld(FIRMA)+ld(faq)+'\n') + leiste(l, r, '')
    ziele = ''.join(f'<a href="#suche" data-zweck="{k}" style="--c:{FARBE[k]}"><strong>{e(a)}</strong><span>{e(b)}</span></a>' for k,(a,b) in t['ziel'].items())
    nutz = ''
    for k,(p,li) in t['nutz'].items():
        m = f'<a class="mehr" href="{MEHR[k]}">{t["mehr"]}: {e(t["ziel"][k][0])}</a>' if t['mehr'] else ''
        nutz += f'<article style="--c:{FARBE[k]}"><h3>{e(t["ziel"][k][0])}</h3><div><p>{e(p)}</p><ul class="haken">' + ''.join(f'<li>{e(x)}</li>' for x in li) + f'</ul>{m}</div></article>\n'
    hand = ''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in t['hand'])
    ins = ''
    for n,p in t['inseln']:
        m = f'<a class="mehr" href="immobilien-{n.lower()}.html">{t["mehr"]}: {n}</a>' if t['mehr'] and n!='Burano' else ''
        ins += f'<div><h3>{n}</h3><p>{e(p)}</p>{m}</div>'
    fot = ''.join(f'<img src="{r}fotos/{d}.jpg" alt="{e(a)}" width="{w}" height="{hh}" loading="lazy">' for (d,w,hh),a in zip((('burano-uferplatz-lagune',1200,676),('burano-kanal-zur-lagune',577,640),('burano-hausfassaden',656,720)), t['bilder']))
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in t['faq'])
    em = f'<a class="btn leer" id="em" data-an="{e(MAIL)}" href="mailto:{e(MAIL)}">{e(t["em"])}</a>' if MAIL else ''
    h += f'''<main>
<div class="hero"><img src="{r}fotos/burano-bunte-haeuser.jpg" alt="{e(t['bild1'])}" width="1400" height="788" fetchpriority="high"><div class="w">
<h1>{e(t['h1'])}</h1><p>{e(t['intro'])}</p>
<h2>{e(t['frage'])}</h2><div class="ziele">{ziele}</div>
</div></div>

<section id="suche" class="suche"><form id="auftrag" class="w" novalidate>
<div class="kopfz"><h2>{e(t['s_h'])}</h2><p class="lead">{e(t['s_p'])}</p></div>
<div>
<fieldset><legend>{e(f['zweck'])}</legend><div class="chips">{chips('zweck',t['zweck'],'radio')}</div><p class="info" id="hinweis" aria-live="polite"></p></fieldset>
<fieldset><legend>{e(f['insel'])}</legend><div class="chips">{chips('insel',t['insel'])}</div></fieldset>
<fieldset><legend>{e(f['objekt'])}</legend><div class="chips">{chips('art',t['art'])}{chips('zustand',t['zustand'])}</div></fieldset>
<fieldset><div class="feld">{wahl('groesse',t)}{wahl('budget',t)}{wahl('zeit',t)}</div></fieldset>
<fieldset><legend>{e(f['wunsch'])}</legend><div class="chips">{chips('wunsch',t['wunsch'])}</div></fieldset>
<fieldset><legend>{e(f['hilfe'])}</legend><div class="chips">{chips('hilfe',t['hilfe'])}</div></fieldset>
<fieldset><label class="voll" for="notiz">{e(f['notiz'])}<textarea id="notiz" maxlength="1200"></textarea></label></fieldset>
<fieldset><div class="feld"><label for="name">{e(f['name'])}<input type="text" id="name" autocomplete="name"></label><label for="tel">{e(f['tel'])}<input type="tel" id="tel" autocomplete="tel"></label><label for="mail">{e(f['mail'])}<input type="email" id="mail" autocomplete="email"></label></div></fieldset>
</div>
<div class="zettel"><h3>{e(t['z_h'])}</h3><dl id="liste"></dl>
<a class="btn gold" id="wa" href="{WA}" target="_blank" rel="noopener">{e(t['wa'])}</a>{em}
<p class="fehler" id="fehler" role="alert"></p>
<small>{e(t['klein'])} <a href="{r}datenschutz.html" style="color:#fff">{e(t['ds'])}</a></small></div>
</form></section>

<section id="nutzung" class="weiss"><div class="w"><h2>{e(t['n_h'])}</h2><p class="lead">{e(t['n_p'])}</p><div class="nutz">
{nutz}</div></div></section>

<section id="service" class="hand"><div class="w"><h2>{e(t['h_h'])}</h2><p class="lead">{e(t['h_p'])}</p>
<div class="g"><img src="{r}fotos/burano-haus-zum-renovieren.jpg" alt="{e(t['bild2'])}" width="507" height="720" loading="lazy"><ol>{hand}</ol></div></div></section>

<section id="inseln"><div class="w"><h2>{e(t['i_h'])}</h2><div class="inseln">{ins}</div><div class="fotos">{fot}</div></div></section>

<section id="fragen" class="weiss"><div class="w"><h2>{e(t['q_h'])}</h2><div class="faq">{fq}</div><p class="stand">{e(t['stand'])}</p></div></section>

<section id="kontakt" class="kontakt"><div class="w"><div><h2>{e(t['k_h'])}</h2><p class="lead">{e(t['k_p'])}</p><div class="btns"><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn leer" href="tel:{TEL}">{e(t['anruf'])}</a></div></div>
<address><strong>MyBurano</strong><br>Terra Nova 112<br>30142 Burano (VE)<br>{TELA}{'<br>'+e(MAIL) if MAIL else ''}</address></div></section>
</main>
''' + fuss(l, r) + f'''<script type="application/json" id="texte">{json.dumps(t['js'],ensure_ascii=False)}</script>
<script src="{r}suchauftrag.js"></script>
</body>
</html>
'''
    z = W / t['pfad']; z.mkdir(exist_ok=True); (z/'index.html').write_text(h, encoding='utf-8')
    return url

def unterseite(u):
    d, zweck, menue, titel, desc, h1, bild, balt, ein, abs_ = u
    t = T['de']; url = B + d
    brot = {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'MyBurano','item':B},{'@type':'ListItem','position':2,'name':menue,'item':url}]}
    ziel = f'index.html?zweck={zweck}#suche' if zweck else 'index.html#suche'
    text = ''.join(f'<h2>{e(a)}</h2><p>{e(b)}</p>' for a,b in abs_)
    ferien = '<p style="margin-top:12px"><a href="burano/">Ferienwohnung Blue Lagune ansehen</a></p>' if zweck == 'ferien' else ''
    h = kopf('de', '', url, titel, desc, '', ld(brot)+'\n') + leiste('de', '', 'index.html') + f'''<main><div class="w">
<p class="brot"><a href="index.html">MyBurano</a> / {e(menue)}</p>
<div class="unter"><div class="text"><h1>{e(h1)}</h1><p class="lead" style="font-size:19px">{e(ein)}</p>{text}{ferien}<p class="stand">{e(t['stand'])}</p></div>
<aside><img src="fotos/{bild}.jpg" alt="{e(balt)}"><a class="btn" href="{ziel}">{e(t['start'])}</a><a class="btn leer" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></aside></div>
</div></main>
''' + fuss('de', '') + '</body>\n</html>\n'
    (W/d).write_text(h, encoding='utf-8'); return url

if __name__ == '__main__':
    urls = [startseite(l) for l in T] + [unterseite(u) for u in U] + [B+'burano/', B+'burano/buchen.html', B+'shop/']
    (W/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>{HEUTE}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    (W/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {B}sitemap.xml\n')
    print(len(urls), 'Adressen')
