"""Erzeugt alle HTML-Seiten (DE / EN / PT) in public/.

Texte, Kontaktdaten und Menü stehen nur hier. Nach einer Änderung einfach ausführen:
    python3 build.py
Shop-Artikel und Preise stehen NICHT hier, sondern in public/assets/catalog.js.
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'public')
DOMAIN = 'https://castelomotorhomesandcaravanrepairs.com'

NAME = 'Castelo Motorhomes and Caravan Repairs'
TEL_M, TEL_M_H = '+351920323532', '+351 920 323 532'
WA, WA_H = '351920323532', '+351 920 323 532'
MAIL = 'caravantechnologypera@hotmail.com'
NIF = 'PT297662414'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Areias+de+Pera+700A%2C+8365-201+P%C3%AAra%2C+Portugal'
TOWNS = ('Sagres · Lagos · Aljezur · Alvor · Portimão · Monchique · Lagoa · Carvoeiro · Silves · Armação de Pêra · '
         'Albufeira · Vilamoura · Quarteira · Almancil · Loulé · Faro · Olhão · Tavira · Monte Gordo · '
         'Vila Real de Santo António · Beja')

LANGS = ['de', 'en', 'pt']
# Seiten-Adressen je Sprache (DE = alte Webador-Adressen)
SLUGS = {
    'home':     {'de': '/', 'en': '/en/', 'pt': '/pt/'},
    'services': {'de': '/unsere-dienstleistungen', 'en': '/en/services', 'pt': '/pt/servicos'},
    'tech':     {'de': '/technik', 'en': '/en/technology', 'pt': '/pt/tecnica'},
    'shop':     {'de': '/campingshop', 'en': '/en/shop', 'pt': '/pt/loja'},
    'hours':    {'de': '/oeffnungszeiten', 'en': '/en/opening-hours', 'pt': '/pt/horario'},
    'contact':  {'de': '/kontakt', 'en': '/en/contact', 'pt': '/pt/contacto'},
    'legal':    {'de': '/impressum', 'en': '/en/legal', 'pt': '/pt/informacao-legal'},
    'shipping': {'de': '/versand', 'en': '/en/shipping', 'pt': '/pt/envio'},
    'booking':  {'de': '/termin', 'en': '/en/appointment', 'pt': '/pt/marcacao'},
    # Vorlage für Artikelseiten – der Server setzt {{ID}}, {{TITLE}}, {{DESC}}, {{BODY}} ein
    'item':     {'de': '/campingshop/artikel/{{ID}}', 'en': '/en/shop/item/{{ID}}', 'pt': '/pt/loja/artigo/{{ID}}'},
}
NAV_KEYS = ['home', 'services', 'tech', 'shop', 'hours', 'contact']

LOGO = '<img class="logo" src="/img/logo.png" alt="" width="28" height="56">'
WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.7-.5z"/></svg>'

# ---------------------------------------------------------------- Texte
T = {
'de': dict(
    nav=['Home', 'Leistungen', 'Technik', 'Campingshop', 'Öffnungszeiten', 'Kontakt'],
    langname='Deutsch', skip='Zum Inhalt springen', menu='Menü', mainmenu='Hauptmenü', cart='Warenkorb',
    tagline='&amp; Caravan Repairs · Algarve', place='Areias de Pera 700A, 8365-201 Pêra (Silves), Portugal',
    workshop='Werkstatt', mobile='Telefon', email='E-Mail', location='Standort',
    f_about='Reparatur, Elektrik und Umbau von Wohnmobilen und Wohnwagen an der Algarve – seit 20 Jahren.',
    f_contact='Kontakt', f_hours='Öffnungszeiten', f_pages='Seiten', f_legal='Impressum &amp; Datenschutz', f_ship='Versand &amp; Lieferung',
    f_towns='Wir betreuen Camper aus der ganzen Algarve:', partner='Offizieller Fachhändler von', imprint='Impressum', privacy='Datenschutz',
    hours_short=['Mo – Do: 10:00 – 17:00', 'Fr: 10:00 – 13:00', 'Sa, So: geschlossen'],
    days=['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'], closed='geschlossen',
    wa_label='Per WhatsApp schreiben', close='Schließen', sum='Summe',
    cart_note='inkl. 23 % MwSt., zzgl. Versand – Paketversand kostenfrei ab 120 € (Festland).',
    checkout='Zur Kasse', continue_shop='Weiter einkaufen',
    fr_note='Ihr Warenkorb enthält Speditionsware. Die Versandkosten nennen wir Ihnen auf Anfrage – bitte fragen Sie diese Artikel bei uns an.', fr_btn='Spedition anfragen (WhatsApp)', fr_mail='per E-Mail anfragen', fr_msg='Hallo, bitte um ein Angebot für die Lieferung per Spedition:',
    btn_appt='Termin anfragen', btn_call='Anrufen:',
    cta_t='Ihr Fahrzeug braucht Hilfe?', cta_p='Rufen Sie uns an, schreiben Sie per WhatsApp oder nutzen Sie das Kontaktformular.',
    form=dict(h='Termin oder Frage', name='Name *', email='E-Mail *', phone='Telefon / WhatsApp', vehicle='Fahrzeug',
              vehicle_ph='z. B. Fiat Ducato, Hymer, Bj. 2015', msg='Ihre Nachricht *', msg_ph='Was ist das Problem? Wann passt es Ihnen?',
              hp='Dieses Feld leer lassen', send='Nachricht senden',
              note='Ihre Angaben verwenden wir nur, um Ihre Anfrage zu beantworten. Mehr dazu im'),
),
'en': dict(
    nav=['Home', 'Services', 'Technology', 'Camping shop', 'Opening hours', 'Contact'],
    langname='English', skip='Skip to content', menu='Menu', mainmenu='Main menu', cart='Basket',
    tagline='&amp; Caravan Repairs · Algarve', place='Areias de Pera 700A, 8365-201 Pêra (Silves), Portugal',
    workshop='Workshop', mobile='Phone', email='Email', location='Location',
    f_about='Repairs, electrics and conversions for motorhomes and caravans in the Algarve – for 20 years.',
    f_contact='Contact', f_hours='Opening hours', f_pages='Pages', f_legal='Legal notice &amp; privacy', f_ship='Shipping &amp; delivery',
    f_towns='We look after campers from all over the Algarve:', partner='Official dealer of', imprint='Legal notice', privacy='Privacy',
    hours_short=['Mon – Thu: 10:00 – 17:00', 'Fri: 10:00 – 13:00', 'Sat, Sun: closed'],
    days=['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], closed='closed',
    wa_label='Message us on WhatsApp', close='Close', sum='Total',
    cart_note='Incl. 23% VAT, plus delivery – free parcel delivery from €120 (mainland).',
    checkout='Checkout', continue_shop='Continue shopping',
    fr_note='Your basket contains freight items. We will quote the delivery cost on request – please ask us for these items.', fr_btn='Request freight quote (WhatsApp)', fr_mail='ask by email', fr_msg='Hello, please send me a quote for freight delivery of:',
    btn_appt='Request an appointment', btn_call='Call:',
    cta_t='Does your vehicle need help?', cta_p='Give us a call, send a WhatsApp message or use the contact form.',
    form=dict(h='Appointment or question', name='Name *', email='Email *', phone='Phone / WhatsApp', vehicle='Vehicle',
              vehicle_ph='e.g. Fiat Ducato, Hymer, 2015', msg='Your message *', msg_ph='What is the problem? When suits you?',
              hp='Leave this field empty', send='Send message',
              note='We only use your details to answer your enquiry. More in our'),
),
'pt': dict(
    nav=['Início', 'Serviços', 'Técnica', 'Loja de campismo', 'Horário', 'Contacto'],
    langname='Português', skip='Saltar para o conteúdo', menu='Menu', mainmenu='Menu principal', cart='Carrinho',
    tagline='&amp; Caravan Repairs · Algarve', place='Areias de Pera 700A, 8365-201 Pêra (Silves), Portugal',
    workshop='Oficina', mobile='Telefone', email='E-mail', location='Localização',
    f_about='Reparação, eletricidade e transformação de autocaravanas e caravanas no Algarve – há 20 anos.',
    f_contact='Contacto', f_hours='Horário', f_pages='Páginas', f_legal='Informação legal &amp; privacidade', f_ship='Envio &amp; entrega',
    f_towns='Apoiamos campistas de todo o Algarve:', partner='Revendedor oficial', imprint='Informação legal', privacy='Privacidade',
    hours_short=['Seg – Qui: 10:00 – 17:00', 'Sex: 10:00 – 13:00', 'Sáb, Dom: encerrado'],
    days=['Domingo', 'Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira', 'Sexta-feira', 'Sábado'], closed='encerrado',
    wa_label='Enviar mensagem por WhatsApp', close='Fechar', sum='Total',
    cart_note='IVA de 23 % incluído, portes à parte – envio por transportadora grátis a partir de 120 € (continente).',
    checkout='Finalizar compra', continue_shop='Continuar a comprar',
    fr_note='O seu carrinho contém artigos para transitário. Indicamos os portes sob consulta – peça-nos estes artigos diretamente.', fr_btn='Pedir orçamento de transporte (WhatsApp)', fr_mail='pedir por e-mail', fr_msg='Olá, gostaria de um orçamento para entrega por transitário de:',
    btn_appt='Pedir marcação', btn_call='Ligar:',
    cta_t='O seu veículo precisa de ajuda?', cta_p='Ligue-nos, envie uma mensagem por WhatsApp ou use o formulário de contacto.',
    form=dict(h='Marcação ou pergunta', name='Nome *', email='E-mail *', phone='Telefone / WhatsApp', vehicle='Veículo',
              vehicle_ph='p. ex. Fiat Ducato, Hymer, 2015', msg='A sua mensagem *', msg_ph='Qual é o problema? Quando lhe dá jeito?',
              hp='Deixe este campo vazio', send='Enviar mensagem',
              note='Usamos os seus dados apenas para responder ao seu pedido. Saiba mais na'),
),
}


def url(key, lang):
    return SLUGS[key][lang]


def filepath(key, lang):
    s = SLUGS[key][lang].strip('/')
    if key == 'home':
        return os.path.join(ROOT, s, 'index.html') if s else os.path.join(ROOT, 'index.html')
    return os.path.join(ROOT, s + '.html')


def business_jsonld(lang):
    """Strukturierte Daten für Google (Werkstatt mit Adresse, Telefon, Öffnungszeiten)."""
    import json
    data = {
        '@context': 'https://schema.org', '@type': 'AutoRepair',
        '@id': DOMAIN + '/#business', 'name': NAME, 'url': DOMAIN + url('home', lang),
        'image': DOMAIN + '/img/hero-wohnmobil.jpg', 'logo': DOMAIN + '/img/logo-full.png',
        'telephone': TEL_M, 'email': MAIL, 'vatID': NIF, 'priceRange': '€€',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Areias de Pera 700A', 'postalCode': '8365-201',
                    'addressLocality': 'Pêra', 'addressRegion': 'Faro', 'addressCountry': 'PT'},
        'areaServed': 'Algarve',
        'openingHoursSpecification': [
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday'], 'opens': '10:00', 'closes': '17:00'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Friday', 'opens': '10:00', 'closes': '13:00'}],
        'knowsLanguage': ['de', 'en', 'pt'],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'


# Betriebsferien: Hinweis oben auf jeder Seite, verschwindet automatisch nach dem Enddatum
CLOSED_UNTIL = '2027-01-05'
CLOSED_MSG = {
    'de': '<strong>Betriebsferien:</strong> Die Werkstatt ist vom 21.12.2026 bis 04.01.2027 geschlossen. Online-Bestellungen und Nachrichten bearbeiten wir danach. Frohe Weihnachten!',
    'en': '<strong>Holiday closure:</strong> The workshop is closed from 21 Dec 2026 to 4 Jan 2027. We will handle online orders and messages after that. Merry Christmas!',
    'pt': '<strong>Férias:</strong> A oficina está encerrada de 21/12/2026 a 04/01/2027. Encomendas online e mensagens serão tratadas depois. Feliz Natal!',
}


def closed_banner(lang):
    return (f'<div class="closed-banner" id="closed-banner"><div class="wrap">{CLOSED_MSG[lang]}</div></div>'
            f'<script>if(new Date()>=new Date("{CLOSED_UNTIL}T00:00:00"))document.getElementById("closed-banner").remove();</script>')


def page(key, lang, title, desc, body):
    L = T[lang]
    nav = ''.join(f'<li><a href="{url(k, lang)}">{n}</a></li>' for k, n in zip(NAV_KEYS, L['nav']))
    switch = ' '.join(
        f'<a href="{url(key, l)}" hreflang="{l}" lang="{l}"' + (' aria-current="true"' if l == lang else '') + f'>{l.upper()}</a>'
        for l in LANGS)
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{url(key, l)}">' for l in LANGS)
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{DOMAIN}{url(key, "de")}">'
    full_title = title if key == 'home' else f'{title} | Castelo Motorhomes'
    hours = ''.join(f'<li>{h}</li>' for h in L['hours_short'])
    pp = url('legal', lang)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{url(key, lang)}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/img/hero-wohnmobil.jpg">
<link rel="icon" href="/img/favicon-64.png" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
{business_jsonld(lang) if key in ('home', 'contact') else ''}
</head>
<body>
<a class="skip" href="#main">{L['skip']}</a>
<div class="topbar"><div class="wrap">
  <a href="tel:{TEL_M}">☎ {TEL_M_H}</a>
  <a href="https://wa.me/{WA}">WhatsApp</a>
  <a href="mailto:{MAIL}">{MAIL}</a>
  <span class="langs">{switch}</span>
</div></div>
{closed_banner(lang)}
<header class="site"><div class="wrap">
  <a class="brand" href="{url('home', lang)}">{LOGO}<span><b>Castelo Motorhomes</b><small>{L['tagline']}</small></span></a>
  <div class="head-actions">
    <a class="cart-btn cart-mobile" href="{url('shop', lang)}" data-open-cart aria-label="{L['cart']}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M7 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4zm10 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM5.2 4l.4 2H20a1 1 0 0 1 1 1.2l-1.5 7A1 1 0 0 1 18.5 15H8a1 1 0 0 1-1-.8L4.4 3.8 2 3V1l3 .8A1 1 0 0 1 5.2 4z"/></svg><span class="cart-count">0</span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">{L['menu']}</button>
  </div>
  <nav class="main" id="menu" aria-label="{L['mainmenu']}"><ul>{nav}<li><a class="cart-btn" href="{url('shop', lang)}" data-open-cart>{L['cart']} <span class="cart-count">0</span></a></li></ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
  <div class="grid c4">
    <div><h3>Castelo Motorhomes</h3><p>{L['f_about']}</p></div>
    <div><h3>{L['f_contact']}</h3><ul>
      <li><a href="tel:{TEL_M}">{TEL_M_H}</a> ({L['mobile']} / WhatsApp)</li>
      <li><a href="mailto:{MAIL}">{MAIL}</a></li>
      <li>{L['place']}</li></ul></div>
    <div><h3>{L['f_hours']}</h3><ul>{hours}</ul></div>
    <div><h3>{L['f_pages']}</h3><ul>{nav}<li><a href="{url('shipping', lang)}">{L['f_ship']}</a></li><li><a href="{pp}">{L['f_legal']}</a></li></ul></div>
  </div>
  <p class="partner-foot"><span>{L['partner']}</span> <a href="{url('shop', lang)}"><img src="/img/camping-profi-weiss.svg" alt="CAMPING-PROFI" width="120" height="49" loading="lazy"></a></p>
  <p class="towns">{L['f_towns']} {TOWNS}</p>
  <p class="lre"><a href="https://www.livroreclamacoes.pt/Inicio/" target="_blank" rel="noopener"><img src="https://www.livroreclamacoes.pt/Inicio/img/LRE_Theme.Logo_White.png" alt="Livro de Reclamações" width="219" height="40" loading="lazy"></a></p>
  <div class="bottom"><span>© <span data-year>2026</span> {NAME}</span><span><a href="{pp}">{L['imprint']}</a> · <a href="{pp}#datenschutz">{L['privacy']}</a> · <a href="https://www.livroreclamacoes.pt/">Livro de Reclamações</a></span></div>
</div></footer>
<a class="float-wa" href="https://wa.me/{WA}" aria-label="{L['wa_label']}">{WA_ICON}</a>
<div class="drawer-bg" hidden></div>
<aside class="drawer" id="cart" hidden aria-label="{L['cart']}">
  <header><h2>{L['cart']}</h2><button class="x" type="button" aria-label="{L['close']}">×</button></header>
  <div class="items"></div>
  <footer>
    <div class="sum"><span>{L['sum']}</span><span class="sum-value">0,00 €</span></div>
    <div class="freight-note notice" hidden data-wa="{WA}" data-mail="{MAIL}" data-msg="{L['fr_msg']}"><p>{L['fr_note']}</p><p><a class="btn wa small fr-wa" href="https://wa.me/{WA}">{L['fr_btn']}</a> <a class="fr-mail" href="mailto:{MAIL}">{L['fr_mail']}</a></p></div>
    <p class="free-left note" hidden></p>
    <p class="note">{L['cart_note']} <a href="{url('shipping', lang)}">{L['f_ship']}</a></p>
    <button class="btn checkout" type="button">{L['checkout']}</button>
    <a class="btn dark" href="{url('shop', lang)}">{L['continue_shop']}</a>
    <p class="checkout-msg form-msg err" role="status"></p>
  </footer>
</aside>
<script src="/assets/app.js"></script>
</body>
</html>
'''


def hero(lang, cls, eyebrow, h1, lead, actions=True, small=True):
    L = T[lang]
    a = (f'<div class="actions"><a class="btn" href="{url("booking", lang)}">{L["btn_appt"]}</a>'
         f'<a class="btn ghost" href="tel:{TEL_M}">{L["btn_call"]} {TEL_M_H}</a></div>') if actions else ''
    return f'''<section class="hero {cls}{' small' if small else ''}"><div class="wrap">
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  {a}
</div></section>'''


def cta(lang, title=None, text=None):
    L = T[lang]
    return f'''<section class="block"><div class="wrap"><div class="cta">
  <div><h2>{title or L['cta_t']}</h2><p>{text or L['cta_p']}</p></div>
  <div class="actions"><a class="btn" href="{url('booking', lang)}">{L['btn_appt']}</a><a class="btn wa" href="https://wa.me/{WA}">WhatsApp</a></div>
</div></div></section>'''


def form(lang):
    F = T[lang]['form']
    return f'''<form class="contact" novalidate>
  <h2>{F['h']}</h2>
  <div class="row">
    <div><label for="f-name">{F['name']}</label><input id="f-name" name="name" autocomplete="name" required></div>
    <div><label for="f-email">{F['email']}</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
  </div>
  <div class="row">
    <div><label for="f-phone">{F['phone']}</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    <div><label for="f-vehicle">{F['vehicle']}</label><input id="f-vehicle" name="vehicle" placeholder="{F['vehicle_ph']}"></div>
  </div>
  <label for="f-msg">{F['msg']}</label>
  <textarea id="f-msg" name="message" required placeholder="{F['msg_ph']}"></textarea>
  <div class="hp" aria-hidden="true"><label for="f-web">{F['hp']}</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
  <button class="btn" type="submit">{F['send']}</button>
  <p class="form-msg" role="status"></p>
  <p class="note">{F['note']} <a href="{url('legal', lang)}#datenschutz">{T[lang]['privacy']}</a>.</p>
</form>'''


def hours_table(lang):
    L = T[lang]
    rows = []
    for d in [1, 2, 3, 4, 5, 6, 0]:
        t = '10:00 – 17:00' if d in (1, 2, 3, 4) else ('10:00 – 13:00' if d == 5 else L['closed'])
        cls = ' class="closed"' if d in (6, 0) else ''
        rows.append(f'  <tr data-day="{d}"{cls}><td>{L["days"][d]}</td><td>{t}</td></tr>')
    return '<table class="hours">\n' + '\n'.join(rows) + '\n</table>'


SHOPLINK = {'de': 'Passende Teile im Campingshop', 'en': 'Matching parts in our shop', 'pt': 'Peças na nossa loja'}
SHOPCAT = {
    'fahrzeugtechnik': {'de': 'Fahrzeugtechnik', 'en': 'Vehicle technology', 'pt': 'Técnica do veículo'},
    'gas-wasser-und-sanitaer': {'de': 'Gas, Wasser und Sanitär', 'en': 'Gas, water &amp; sanitary', 'pt': 'Gás, água &amp; sanitários'},
    'kuehlen-und-heizen': {'de': 'Kühlen und Heizen', 'en': 'Cooling &amp; heating', 'pt': 'Frio &amp; aquecimento'},
    'solar-energie': {'de': 'Solar &amp; Energie', 'en': 'Solar &amp; power', 'pt': 'Solar &amp; energia'},
    'elektro-und-multimedia-energieversorgung-batterien-und-ladegeraete': {'de': 'Batterien &amp; Ladegeräte', 'en': 'Batteries &amp; chargers', 'pt': 'Baterias &amp; carregadores'},
}


def shoplinks(lang, cats):
    """Kleine Linkzeile von Werkstatt-Seiten zu passenden Shop-Kategorien."""
    links = ' · '.join(f'<a href="{url("shop", lang)}?cat={c}">{SHOPCAT[c][lang]}</a>' for c in cats)
    return f'<p class="shoplink"><span>{SHOPLINK[lang]}:</span> {links}</p>'


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def card(img, alt, w, h, title, text, href, more):
    return (f'<article class="card"><img src="/img/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
            f'<div class="body"><h3>{title}</h3><p>{text}</p><a class="more" href="{href}">{more} →</a></div></article>')


def faq(items):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)


def split(img, alt, w, h, inner, img_left=True, cls='block white', id_=''):
    pic = f'<img class="photo" src="/img/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
    i = f' id="{id_}"' if id_ else ''
    parts = (pic, f'<div>{inner}</div>') if img_left else (f'<div>{inner}</div>', pic)
    return f'<section class="{cls}"{i}><div class="wrap grid c2">\n  {parts[0]}\n  {parts[1]}\n</div></section>'


# ---------------------------------------------------------------- Inhalte je Seite

# Beliebt im Shop – Kacheln auf der Startseite (danach suchen Besucher am häufigsten)
POPULAR = [
    ('sonnensegel', '/img/cp/Artikelabbildungen/1665/image-thumb__1665__KartenbildBreitVolleProduktansicht/33186.a60ea44f.png',
     {'de': ('Sonnensegel', 'Schatten für Stellplatz und Terrasse – Rechteck, Dreieck, verschiedene Größen.'),
      'en': ('Sun sails', 'Shade for your pitch or terrace – rectangular, triangular, various sizes.'),
      'pt': ('Velas de sombra', 'Sombra para o lugar de campismo ou terraço – retangulares, triangulares, vários tamanhos.')}),
    ('trenntoilette', '/img/cp/Artikelabbildungen/29171/image-thumb__29171__KartenbildBreitVolleProduktansicht/75180.93d11fa0.jpg',
     {'de': ('Trenntoiletten', 'Clesana, OGO &amp; Co. – ohne Chemie, ideal für autarkes Reisen. Einbau auf Wunsch bei uns.'),
      'en': ('Separating toilets', 'Clesana, OGO and more – no chemicals, ideal for off-grid travel. Fitting available in our workshop.'),
      'pt': ('Sanitas separadoras', 'Clesana, OGO e outras – sem químicos, ideais para viajar com autonomia. Instalação na nossa oficina.')}),
    ('abwassertank', '/img/cp/Artikelabbildungen/5101/image-thumb__5101__KartenbildBreitVolleProduktansicht/74382.f30a35a9.png',
     {'de': ('Frisch- &amp; Abwasser', 'Tanks, Pumpen, Schläuche und Zubehör für die Wasserversorgung im Wohnmobil.'),
      'en': ('Fresh &amp; waste water', 'Tanks, pumps, hoses and accessories for the water supply in your motorhome.'),
      'pt': ('Água limpa &amp; residual', 'Depósitos, bombas, mangueiras e acessórios para a água da autocaravana.')}),
    ('solaranlage', '/img/og/media/e1/25/f0/1741941412/unbekannt_38b118fec3a23855.jpg',
     {'de': ('Solar &amp; Batterien', 'Komplette Solaranlagen, Module, Laderegler und Lithium-Batterien – auch mit Einbau.'),
      'en': ('Solar &amp; batteries', 'Complete solar kits, panels, charge controllers and lithium batteries – installation available.'),
      'pt': ('Solar &amp; baterias', 'Kits solares completos, painéis, reguladores e baterias de lítio – com instalação.')}),
]
POPULAR_HEAD = {'de': ('Campingshop', 'Beliebt im Shop', 'Danach suchen unsere Kunden gerade am häufigsten – Lieferung in ganz Portugal.', 'Ansehen'),
                'en': ('Camping shop', 'Popular in our shop', 'What our customers are looking for right now – delivered all over Portugal.', 'View'),
                'pt': ('Loja de campismo', 'Mais procurados na loja', 'O que os nossos clientes mais procuram – entrega em todo o Portugal.', 'Ver')}


def popular(lang):
    eye, h, p, more = POPULAR_HEAD[lang]
    cards = ''.join(
        f'<article class="card pop"><a href="{url("shop", lang)}?q={q}" tabindex="-1" aria-hidden="true"><img src="{img}" alt="" width="400" height="300" loading="lazy"></a>'
        f'<div class="body"><h3>{t[lang][0]}</h3><p>{t[lang][1]}</p><a class="more" href="{url("shop", lang)}?q={q}">{more} →</a></div></article>'
        for q, img, t in POPULAR)
    return ('<section class="block"><div class="wrap">\n'
            f'  <div class="section-head"><span class="eyebrow">{eye}</span><h2>{h}</h2><p>{p}</p></div>\n'
            f'  <div class="grid c4">{cards}</div>\n</div></section>\n')

def home(lang):
    u = lambda k: url(k, lang)
    C = {
    'de': dict(
        title='Castelo Motorhomes – Wohnmobil- & Wohnwagen-Werkstatt an der Algarve',
        desc='Reparatur, Elektrik, Solar- und Batterieeinbau für Wohnmobile und Wohnwagen an der Algarve. Seit 20 Jahren, deutschsprachig, mit Onlineshop für Campingzubehör.',
        eyebrow='Wohnmobil- &amp; Caravan-Werkstatt · Algarve', h1='Zuverlässige Reparaturen für Ihr Zuhause auf Rädern',
        lead='Seit 20 Jahren reparieren wir Wohnmobile und Wohnwagen an der Algarve und rüsten sie aus – ehrlich, gründlich und mit hochwertigen Ersatzteilen.',
        s_eye='Unsere Leistungen', s_h='Alles für Wohnmobil und Wohnwagen – aus einer Hand',
        s_p='Ob Elektrik-Panne im Urlaub, Solaranlage vor der nächsten Tour oder ein Umbau nach Ihren Wünschen: Bei uns sind Sie richtig.',
        more='Mehr erfahren',
        cards=[('Werkzeugwand in der Werkstatt', 'Wohnmobil-Reparaturen', 'Fachgerechte Reparaturen mit hochwertigen Ersatzteilen – schnell und präzise, damit Sie bald wieder unterwegs sind.'),
               ('Wohnwagen am Abend', 'Gas, Wasser &amp; Aufbau', 'Gasanlage, Wasserinstallation, Kühlschrank, Heizung und Boiler – dazu Fenster, Dachluken und Dichtungen.'),
               ('Mobile Solarpanels auf einer Wiese', 'Solar, Batterie &amp; Umbau', 'Solaranlagen, Lithium- und AGM-Batterien sowie individuelle Anpassungen und Spezialanfertigungen.')],
        w_eye='Warum Castelo', w_h='Ihr Partner für Reparatur und Ausstattung in Portugal',
        facts=[('20 Jahre', 'Erfahrung mit Reise- und Wohnmobilen'), ('Deutsch', 'Beratung in Ihrer Sprache – auch Englisch und Portugiesisch'),
               ('Ganze Algarve', 'Von Sagres bis Vila Real de Santo António'), ('Onlineshop', 'Über 18.000 Zubehör- und Ersatzteile')],
        a_alt='VW-Bus auf einem Stellplatz', a_eye='Über uns', a_h='Damit Sie sich auf das Wesentliche konzentrieren können: Ihre Reise',
        a_p='Castelo Motorhomes and Caravan Repairs ist Ihr vertrauenswürdiger Partner für Reparaturen und Einbauten an Wohnmobilen und Caravans in Portugal. Mit 20 Jahren Erfahrung bieten wir fachkundige Arbeit, die auf Ihr Fahrzeug und Ihre Bedürfnisse zugeschnitten ist.',
        a_checks=['Nur hochwertige Materialien und Ersatzteile', 'Klare Absprache vor jeder Reparatur', 'Elektrik, Gas, Wasser, Aufbau'],
        a_btn='Alle Leistungen ansehen',
        q_eye='Häufige Fragen', q_h='Gut zu wissen',
        faq=[('Welche Arbeiten übernehmen Sie?', 'Reparaturen an Elektrik, Gas, Wasser und Aufbau, Solaranlagen, Batterieeinbau (AGM und Lithium), Elektrik und individuelle Umbauten. Fragen Sie einfach – wir finden eine Lösung.'),
             ('Wie bekomme ich einen Termin?', f'Per Telefon, WhatsApp oder über unser <a href="{u("contact")}">Kontaktformular</a>. Für größere Reparaturen und Einbauten empfehlen wir einen Termin, damit keine Wartezeit entsteht.'),
             ('Helfen Sie auch Urlaubern mit einer Panne?', 'Ja. Melden Sie sich am besten per WhatsApp mit einer kurzen Beschreibung und einem Foto – wir sagen Ihnen schnell, wann wir helfen können.'),
             ('Bekomme ich bei Ihnen auch Ersatzteile und Zubehör?', f'Ja, in unserem <a href="{u("shop")}">Onlineshop</a> mit über 18.000 Artikeln. Bestellen Sie online und lassen Sie sich die Ware per Paketdienst innerhalb Portugals liefern.')],
        h_eye='Öffnungszeiten', h_h='Wann wir für Sie da sind',
        h_note=f'Feiertage und Betriebsurlaub geben wir auf der Seite <a href="{u("hours")}">Öffnungszeiten</a> bekannt.'),
    'en': dict(
        title='Castelo Motorhomes – motorhome & caravan workshop in the Algarve',
        desc='Repairs, electrics, solar and battery installation for motorhomes and caravans in the Algarve. 20 years of experience, German and English spoken, online shop for camping accessories.',
        eyebrow='Motorhome &amp; caravan workshop · Algarve', h1='Reliable repairs for your home on wheels',
        lead='For 20 years we have been repairing and equipping motorhomes and caravans in the Algarve – honest, thorough work with high-quality parts.',
        s_eye='Our services', s_h='Everything for your motorhome and caravan – under one roof',
        s_p='An electrical breakdown on holiday, a solar system before your next trip or a conversion to your own plans: you have come to the right place.',
        more='Learn more',
        cards=[('Tool wall in the workshop', 'Motorhome repairs', 'Professional repairs with high-quality parts – fast and precise, so you are soon back on the road.'),
               ('Caravan in the evening', 'Gas, water &amp; bodywork', 'Gas systems, water installations, fridge, heating and water heater – plus windows, roof vents and seals.'),
               ('Portable solar panels in a meadow', 'Solar, batteries &amp; conversions', 'Solar systems, lithium and AGM batteries, plus custom modifications and special builds.')],
        w_eye='Why Castelo', w_h='Your partner for repairs and equipment in Portugal',
        facts=[('20 years', 'of experience with motorhomes and campervans'), ('Multilingual', 'Advice in German, English and Portuguese'),
               ('All of the Algarve', 'From Sagres to Vila Real de Santo António'), ('Online shop', 'More than 18,000 accessories and spare parts')],
        a_alt='VW camper van on a pitch', a_eye='About us', a_h='So you can focus on what really matters: your journey',
        a_p='Castelo Motorhomes and Caravan Repairs is your trusted partner for repairs and installations on motorhomes and caravans in Portugal. With 20 years of experience, we deliver expert work tailored to your vehicle and your needs.',
        a_checks=['Only high-quality materials and spare parts', 'Clear agreement before every repair', 'Electrics, gas, water, bodywork'],
        a_btn='See all services',
        q_eye='FAQ', q_h='Good to know',
        faq=[('What work do you do?', 'Repairs to electrics, gas, water and bodywork, solar systems, battery installation (AGM and lithium), electrics and custom conversions. Just ask – we will find a solution.'),
             ('How do I book an appointment?', f'By phone, WhatsApp or through our <a href="{u("contact")}">contact form</a>. For larger repairs and installations we recommend booking ahead so you do not have to wait.'),
             ('Do you also help holidaymakers who break down?', 'Yes. Ideally send us a WhatsApp message with a short description and a photo – we will quickly tell you when we can help.'),
             ('Can I get spare parts and accessories from you?', f'Yes, in our <a href="{u("shop")}">online shop</a> with more than 18,000 items. Order online and have it delivered by parcel service within Portugal.')],
        h_eye='Opening hours', h_h='When we are here for you',
        h_note=f'Public holidays and closures are announced on our <a href="{u("hours")}">opening hours</a> page.'),
    'pt': dict(
        title='Castelo Motorhomes – oficina de autocaravanas e caravanas no Algarve',
        desc='Reparação, eletricidade, instalação de painéis solares e baterias para autocaravanas e caravanas no Algarve. 20 anos de experiência e loja online de acessórios de campismo.',
        eyebrow='Oficina de autocaravanas &amp; caravanas · Algarve', h1='Reparações de confiança para a sua casa sobre rodas',
        lead='Há 20 anos que reparamos e equipamos autocaravanas e caravanas no Algarve – com honestidade, rigor e peças de qualidade.',
        s_eye='Os nossos serviços', s_h='Tudo para a sua autocaravana e caravana – num só lugar',
        s_p='Uma avaria elétrica nas férias, um sistema solar antes da próxima viagem ou uma transformação à sua medida: está no sítio certo.',
        more='Saber mais',
        cards=[('Parede de ferramentas na oficina', 'Reparação de autocaravanas', 'Reparações profissionais com peças de qualidade – rápidas e precisas, para voltar à estrada em breve.'),
               ('Caravana ao fim do dia', 'Gás, água &amp; carroçaria', 'Instalação de gás e água, frigorífico, aquecimento e esquentador – e ainda janelas, claraboias e vedantes.'),
               ('Painéis solares portáteis num prado', 'Solar, baterias &amp; transformações', 'Sistemas solares, baterias de lítio e AGM, adaptações personalizadas e construções especiais.')],
        w_eye='Porquê a Castelo', w_h='O seu parceiro para reparação e equipamento em Portugal',
        facts=[('20 anos', 'de experiência com autocaravanas'), ('Multilingue', 'Atendimento em português, alemão e inglês'),
               ('Todo o Algarve', 'De Sagres a Vila Real de Santo António'), ('Loja online', 'Mais de 18 000 acessórios e peças')],
        a_alt='Pão de forma VW num parque', a_eye='Sobre nós', a_h='Para que se possa concentrar no essencial: a sua viagem',
        a_p='A Castelo Motorhomes and Caravan Repairs é o seu parceiro de confiança para reparações e instalações em autocaravanas e caravanas em Portugal. Com 20 anos de experiência, fazemos um trabalho especializado e adaptado ao seu veículo e às suas necessidades.',
        a_checks=['Apenas materiais e peças de qualidade', 'Orçamento claro antes de cada reparação', 'Eletricidade, gás, água, carroçaria'],
        a_btn='Ver todos os serviços',
        q_eye='Perguntas frequentes', q_h='Bom saber',
        faq=[('Que trabalhos fazem?', 'Reparações de eletricidade, gás, água e carroçaria, sistemas solares, instalação de baterias (AGM e lítio), eletricidade e transformações personalizadas. Pergunte – encontramos uma solução.'),
             ('Como faço uma marcação?', f'Por telefone, WhatsApp ou através do nosso <a href="{u("contact")}">formulário de contacto</a>. Para reparações e instalações maiores recomendamos marcação, para evitar esperas.'),
             ('Também ajudam turistas com uma avaria?', 'Sim. O ideal é enviar uma mensagem por WhatsApp com uma breve descrição e uma fotografia – dizemos-lhe rapidamente quando podemos ajudar.'),
             ('Também vendem peças e acessórios?', f'Sim, na nossa <a href="{u("shop")}">loja online</a> com mais de 18 000 artigos. Encomende online e receba por transportadora em Portugal.')],
        h_eye='Horário', h_h='Quando estamos disponíveis',
        h_note=f'Feriados e férias são anunciados na página <a href="{u("hours")}">Horário</a>.'),
    }[lang]
    imgs = [('werkstatt.jpg', 1000, 666, u('services') + '#reparatur'), ('caravan.jpg', 1000, 667, u('services') + '#gas-wasser'), ('solar.jpg', 1000, 666, u('tech'))]
    cards = ''.join(card(i[0], c[0], i[1], i[2], c[1], c[2], i[3], C['more']) for i, c in zip(imgs, C['cards']))
    facts = ''.join(f'<div class="fact"><b>{a}</b>{b}</div>' for a, b in C['facts'])
    body = hero(lang, 'hero-home', C['eyebrow'], C['h1'], C['lead'], small=False) + f'''
<section class="block white"><div class="wrap">
  <div class="section-head"><span class="eyebrow">{C['s_eye']}</span><h2>{C['s_h']}</h2><p>{C['s_p']}</p></div>
  <div class="grid c3">{cards}</div>
</div></section>
''' + popular(lang) + f'''<section class="block navy"><div class="wrap">
  <div class="section-head"><span class="eyebrow">{C['w_eye']}</span><h2>{C['w_h']}</h2></div>
  <div class="facts">{facts}</div>
</div></section>
''' + split('bulli.jpg', C['a_alt'], 1000, 665,
            f'<img class="about-logo" src="/img/logo-full.png" alt="Castelo Motorhome and Caravan Repairs – The workshop with a heart" width="320" height="152" loading="lazy">' +
            f'<span class="eyebrow">{C["a_eye"]}</span><h2>{C["a_h"]}</h2><p>{C["a_p"]}</p>{checks(C["a_checks"])}<a class="btn dark" href="{u("services")}">{C["a_btn"]}</a>',
            cls='block') + f'''
<section class="block white"><div class="wrap grid c2">
  <div><span class="eyebrow">{C['q_eye']}</span><h2>{C['q_h']}</h2>{faq(C['faq'])}</div>
  <div><span class="eyebrow">{C['h_eye']}</span><h2>{C['h_h']}</h2>
  <p class="open-now" data-open-now hidden></p>
  {hours_table(lang)}
  <p class="note mt">{C['h_note']}</p></div>
</div></section>
''' + partner_eurocamp(lang, 'castelo-de-home', 'block') + cta(lang)
    return page('home', lang, C['title'], C['desc'], body)


def partner_box(title, text, btn, url, cls='block white'):
    """Awin-Partnerkasten mit Kennzeichnung "Anzeige" (rel=sponsored)."""
    return f'''<section class="{cls}"><div class="wrap">
  <aside class="partner-tipp" aria-label="Partner-Empfehlung">
    <span class="partner-label">Anzeige</span>
    <h3>{title}</h3>
    <p>{text}</p>
    <a class="btn partner-btn" href="{url}" target="_blank" rel="sponsored nofollow noopener">{btn}</a>
  </aside>
</div></section>
'''


def awin(mid, ref):
    return f'https://www.awin1.com/cread.php?awinmid={mid}&amp;awinaffid=3141339&amp;clickref={ref}'


def partner_eurocamp(lang, ref='castelo-de', cls='block white'):
    """Eurocamp DE (Awin 14888) – nur deutsche Seiten; Programm gilt nur für Deutschland."""
    if lang != 'de':
        return ''
    return partner_box('Ihr Wohnmobil ist bei uns in der Werkstatt?',
                       'Für die Zeit der Reparatur – oder für Camping ganz ohne Aufbau: Eurocamp bietet komplett eingerichtete Mobilheime und Safarizelte auf über 400 Campingplätzen in elf Ländern Europas.',
                       'Angebote bei Eurocamp ansehen', awin(14888, ref), cls)


def partner_camperdays(lang, ref='castelo-de-termin', cls='block white'):
    """Camperdays DE (Awin 52889) – nur deutsche Seiten; Programm gilt für Deutschland und Österreich."""
    if lang != 'de':
        return ''
    return partner_box('Während der Reparatur weiter unterwegs sein?',
                       'Wenn Ihr Wohnmobil länger bei uns bleibt – oder Sie die nächste Tour ohne eigenes Fahrzeug planen: Bei Camperdays vergleichen Sie Mietwohnmobile verschiedener Vermieter in Europa und weltweit.',
                       'Mietwohnmobile bei Camperdays vergleichen', awin(52889, ref), cls)


def partner_poferries(lang, ref='castelo-de-zeiten', cls='block white'):
    """P&O Ferries DE (Awin 113124, 4 %) – nur deutsche Seiten; Programm gilt nur für Deutschland."""
    if lang != 'de':
        return ''
    return partner_box('Nächste Tour nach England, Schottland oder Irland?',
                       'Mit dem Wohnmobil auf die Fähre: P&amp;O Ferries fährt von Calais nach Dover, von Rotterdam nach Hull und von Cairnryan nach Larne in Nordirland.',
                       'Fährverbindungen bei P&amp;O Ferries ansehen', awin(113124, ref), cls)


def services(lang):
    C = {
    'de': dict(title='Unsere Leistungen', desc='Wohnmobil-Reparaturen, Gas, Wasser, Aufbau und Spezialanfertigungen an der Algarve – mit 20 Jahren Erfahrung und hochwertigen Ersatzteilen.',
        eye='Unsere Leistungen', h1='Reparatur, Ausstattung und Umbau', lead='Unser Team aus Caravan-Technikern sorgt dafür, dass Ihr Fahrzeug schnell und sorgfältig wieder fit für die nächste Reise ist.',
        r=('Werkzeugwand in der Werkstatt', 'Motorhome', 'Wohnmobil-Reparaturen', 'Unsere Erfahrung aus 20 Jahren ermöglicht hochwertige Reparaturen an Reise- und Wohnmobilen. Wir arbeiten schnell und präzise, damit Sie sich wieder sorgenfrei auf Ihre Reisen begeben können.',
           ['Fehlersuche und Diagnose', 'Elektrik 12 V / 230 V', 'Licht, Steckdosen, Ladegeräte', 'Einbau von Ersatzteilen und Zubehör']),
        w=('Wohnwagen mit Vorzelt', 'Wohnmobil &amp; Caravan', 'Gas, Wasser &amp; Aufbau', 'Wenn Gas, Wasser oder der Aufbau Probleme machen, finden wir die Ursache und reparieren sie – mit guten Materialien und Ersatzteilen.',
           ['Gasanlage: Leitungen, Regler, Geräte', 'Wasser: Pumpen, Leitungen, Tanks, Armaturen', 'Kühlschrank, Heizung, Boiler', 'Aufbau: Fenster, Dachluken, Dichtungen']),
        m=('Solarmodule beim Camping', 'Individuell', 'Spezielle Modifikationen', 'Neben Reparaturen passen wir Wohnmobile und Caravans an Ihre Wünsche an. Unser Ziel sind maßgeschneiderte Lösungen, die Ihr Fahrzeug wirklich verbessern.',
           ['Solaranlagen und Batterien – siehe <a href="{tech}">Technik</a>', 'Zusätzliche Steckdosen, Licht, USB', 'Einbau von Zubehör']),
        t_eye='Termin', t_h='Vereinbaren Sie jetzt einen Termin',
        t_p='Rufen Sie uns an unter <a href="tel:{tel}">{telh}</a>, schreiben Sie per <a href="https://wa.me/{wa}">WhatsApp</a> oder nutzen Sie das Formular. Je genauer Sie das Problem beschreiben (gerne mit Foto), desto schneller können wir helfen.'),
    'en': dict(title='Our services', desc='Motorhome repairs, gas, water, bodywork and custom builds in the Algarve – 20 years of experience and high-quality parts.',
        eye='Our services', h1='Repairs, equipment and conversions', lead='Our team of caravan technicians makes sure your vehicle is quickly and carefully ready for the next trip.',
        r=('Tool wall in the workshop', 'Motorhome', 'Motorhome repairs', 'Twenty years of experience allow us to deliver high-quality repairs on motorhomes and campervans. We work quickly and precisely so you can get back on the road without worries.',
           ['Fault finding and diagnostics', 'Electrics 12 V / 230 V', 'Lights, sockets, chargers', 'Fitting spare parts and accessories']),
        w=('Caravan with awning', 'Motorhome &amp; caravan', 'Gas, water &amp; bodywork', 'When gas, water or the habitation area cause trouble, we find the cause and repair it – with good materials and spare parts.',
           ['Gas system: pipes, regulators, appliances', 'Water: pumps, pipes, tanks, taps', 'Fridge, heating, water heater', 'Bodywork: windows, roof vents, seals']),
        m=('Solar panels while camping', 'Custom', 'Special modifications', 'Besides repairs, we adapt motorhomes and caravans to your wishes. Our aim is tailor-made solutions that genuinely improve your vehicle.',
           ['Solar systems and batteries – see <a href="{tech}">Technology</a>', 'Extra sockets, lighting, USB', 'Fitting of accessories']),
        t_eye='Appointment', t_h='Book an appointment now',
        t_p='Call us on <a href="tel:{tel}">{telh}</a>, send a <a href="https://wa.me/{wa}">WhatsApp</a> message or use the form. The more precisely you describe the problem (a photo helps), the faster we can help.'),
    'pt': dict(title='Os nossos serviços', desc='Reparação de autocaravanas, gás, água, carroçaria e construções especiais no Algarve – 20 anos de experiência e peças de qualidade.',
        eye='Os nossos serviços', h1='Reparação, equipamento e transformação', lead='A nossa equipa de técnicos de caravanas garante que o seu veículo fica rapidamente e com cuidado pronto para a próxima viagem.',
        r=('Parede de ferramentas na oficina', 'Autocaravana', 'Reparação de autocaravanas', 'Os nossos 20 anos de experiência permitem reparações de qualidade em autocaravanas. Trabalhamos com rapidez e precisão para que possa voltar a viajar sem preocupações.',
           ['Deteção de avarias e diagnóstico', 'Eletricidade 12 V / 230 V', 'Luzes, tomadas, carregadores', 'Montagem de peças e acessórios']),
        w=('Caravana com toldo', 'Autocaravana &amp; caravana', 'Gás, água &amp; carroçaria', 'Quando o gás, a água ou a célula dão problemas, encontramos a causa e reparamos – com bons materiais e peças.',
           ['Gás: tubagens, reguladores, aparelhos', 'Água: bombas, tubagens, depósitos, torneiras', 'Frigorífico, aquecimento, esquentador', 'Carroçaria: janelas, claraboias, vedantes']),
        m=('Painéis solares no campismo', 'À medida', 'Modificações especiais', 'Além de reparações, adaptamos autocaravanas e caravanas aos seus desejos. O nosso objetivo são soluções à medida que melhoram realmente o seu veículo.',
           ['Sistemas solares e baterias – ver <a href="{tech}">Técnica</a>', 'Tomadas extra, iluminação, USB', 'Montagem de acessórios']),
        t_eye='Marcação', t_h='Faça já a sua marcação',
        t_p='Ligue-nos para o <a href="tel:{tel}">{telh}</a>, envie uma mensagem por <a href="https://wa.me/{wa}">WhatsApp</a> ou use o formulário. Quanto melhor descrever o problema (uma fotografia ajuda), mais depressa podemos ajudar.'),
    }[lang]
    tech = url('tech', lang)

    def sec(d, img, w, h, left, cls, id_, cats):
        items = [x.format(tech=tech) for x in d[4]]
        return split(img, d[0], w, h, f'<span class="eyebrow">{d[1]}</span><h2>{d[2]}</h2><p>{d[3]}</p>{checks(items)}{shoplinks(lang, cats)}', left, cls, id_)
    body = (hero(lang, 'hero-leistungen', C['eye'], C['h1'], C['lead']) + '\n' +
            sec(C['r'], 'werkstatt.jpg', 1000, 666, True, 'block white', 'reparatur', ['fahrzeugtechnik']) + '\n' +
            sec(C['w'], 'caravan.jpg', 1000, 667, False, 'block', 'gas-wasser', ['gas-wasser-und-sanitaer', 'kuehlen-und-heizen']) + '\n' +
            sec(C['m'], 'solar.jpg', 1000, 666, True, 'block white', 'umbau', ['solar-energie']) + '\n' +
            partner_eurocamp(lang) + f'''
<section class="block"><div class="wrap grid c2">
  <div><span class="eyebrow">{C['t_eye']}</span><h2>{C['t_h']}</h2><p>{C['t_p'].format(tel=TEL_M, telh=TEL_M_H, wa=WA)}</p></div>
  {form(lang)}
</div></section>
''')
    return page('services', lang, C['title'], C['desc'], body)


def tech(lang):
    C = {
    'de': dict(title='Technik: Solar &amp; Batterie', desc='Solaranlagen-Installation und Batterieeinbau (AGM, Lithium) für Wohnmobile und Caravans an der Algarve – mit über 20 Jahren Erfahrung.',
        eye='Technik', h1='Mehr Strom, mehr Freiheit', lead='Solaranlagen, Batterien und Bordelektrik für Wohnmobile und Caravans – geplant nach Ihrem Bedarf und sauber eingebaut.',
        s=('Solarpanels und Powerstation beim Camping', 'Solar', 'Solaranlagen-Installation', 'Eine Solaranlage ist eine der wirksamsten Möglichkeiten, unabhängiger zu werden. Bei der Auswahl berücksichtigen wir die Größe Ihres Fahrzeugs und den Strombedarf Ihrer Geräte und verwenden nur hochwertige Komponenten.',
           ['Beratung und Bedarfsrechnung', 'Solarmodule, MPPT-Laderegler, Verkabelung', 'Saubere Dachdurchführung, dicht verklebt'], 'So können Sie überall stehen, ohne sich um den Strom zu sorgen – und sparen Campingplatzgebühren.'),
        b=('Arbeit an der Bordtechnik', 'Batterie', 'Batterieeinbau', 'Wir prüfen Ihren Energiebedarf und empfehlen die passende Lösung – AGM, Lithium (LiFePO4) oder eine andere Option. Der richtige Einbau schützt Ihre Geräte und sorgt dafür, dass Sie unterwegs immer genug Energie haben.',
           ['Umrüstung auf Lithium inkl. passendem Ladegerät und Booster', 'Batteriecomputer und Überwachung', 'Wechselrichter für 230 V'], ''),
        r_eye='Reparatur', r_h='Fehlersuche in der Bordelektrik',
        r_p='Licht aus, Steckdosen tot, Batterie lädt nicht? Bei elektrischen Problemen finden wir den Fehler schnell und schlagen Lösungen vor, die wirksam und bezahlbar sind. Damit Sie jederzeit sicher und komfortabel unterwegs sind.',
        cta_t='Fragen zu Solar oder Batterie?', cta_p='Wir beraten Sie gerne – am besten mit Fahrzeugtyp und Ihren Geräten.'),
    'en': dict(title='Technology: solar &amp; batteries', desc='Solar installation and battery fitting (AGM, lithium) for motorhomes and caravans in the Algarve – more than 20 years of experience.',
        eye='Technology', h1='More power, more freedom', lead='Solar systems, batteries and onboard electrics for motorhomes and caravans – planned around your needs and neatly installed.',
        s=('Solar panels and power station while camping', 'Solar', 'Solar installation', 'A solar system is one of the most effective ways to become more independent. When choosing one, we take into account the size of your vehicle and the power needs of your devices, and we only use high-quality components.',
           ['Advice and power budget calculation', 'Solar panels, MPPT charge controllers, wiring', 'Clean, properly sealed roof entry'], 'That way you can stay anywhere without worrying about power – and save on campsite fees.'),
        b=('Working on onboard systems', 'Battery', 'Battery installation', 'We check your energy needs and recommend the right solution – AGM, lithium (LiFePO4) or another option. A proper installation protects your devices and makes sure you always have enough energy on the road.',
           ['Conversion to lithium incl. matching charger and DC-DC booster', 'Battery monitor and management', 'Inverters for 230 V'], ''),
        r_eye='Repairs', r_h='Fault finding in the onboard electrics',
        r_p='Lights out, sockets dead, battery not charging? With electrical problems we find the fault quickly and suggest solutions that are effective and affordable – so you are always safe and comfortable on the road.',
        cta_t='Questions about solar or batteries?', cta_p='We are happy to advise you – ideally tell us your vehicle type and your devices.'),
    'pt': dict(title='Técnica: solar &amp; baterias', desc='Instalação de painéis solares e baterias (AGM, lítio) em autocaravanas e caravanas no Algarve – mais de 20 anos de experiência.',
        eye='Técnica', h1='Mais energia, mais liberdade', lead='Sistemas solares, baterias e eletricidade de bordo para autocaravanas e caravanas – planeados à sua medida e bem instalados.',
        s=('Painéis solares e estação de energia no campismo', 'Solar', 'Instalação de painéis solares', 'Um sistema solar é uma das formas mais eficazes de ganhar autonomia. Na escolha, consideramos o tamanho do seu veículo e o consumo dos seus aparelhos, e usamos apenas componentes de qualidade.',
           ['Aconselhamento e cálculo de consumo', 'Painéis solares, reguladores MPPT, cablagem', 'Passagem de cabos no tejadilho bem vedada'], 'Assim pode estacionar em qualquer lado sem se preocupar com a energia – e poupa nos parques de campismo.'),
        b=('Trabalho nos sistemas de bordo', 'Bateria', 'Instalação de baterias', 'Analisamos o seu consumo e recomendamos a solução certa – AGM, lítio (LiFePO4) ou outra opção. Uma instalação correta protege os seus aparelhos e garante que tem sempre energia suficiente na estrada.',
           ['Conversão para lítio com carregador e booster adequados', 'Monitor de bateria e controlo', 'Inversores para 230 V'], ''),
        r_eye='Reparação', r_h='Diagnóstico da eletricidade de bordo',
        r_p='Luzes apagadas, tomadas sem corrente, bateria que não carrega? Em problemas elétricos encontramos a avaria rapidamente e propomos soluções eficazes e acessíveis – para viajar sempre em segurança e com conforto.',
        cta_t='Dúvidas sobre solar ou baterias?', cta_p='Teremos todo o gosto em aconselhá-lo – indique o tipo de veículo e os seus aparelhos.'),
    }[lang]

    def sec(d, img, left, cls, cats):
        extra = f'<p>{d[5]}</p>' if d[5] else ''
        return split(img, d[0], 1000, 666, f'<span class="eyebrow">{d[1]}</span><h2>{d[2]}</h2><p>{d[3]}</p>{checks(d[4])}{extra}{shoplinks(lang, cats)}', left, cls)
    body = (hero(lang, 'hero-technik', C['eye'], C['h1'], C['lead']) + '\n' +
            sec(C['s'], 'solar.jpg', True, 'block white', ['solar-energie']) + '\n' + sec(C['b'], 'technik.jpg', False, 'block', ['elektro-und-multimedia-energieversorgung-batterien-und-ladegeraete']) + f'''
<section class="block white"><div class="wrap">
  <div class="section-head"><span class="eyebrow">{C['r_eye']}</span><h2>{C['r_h']}</h2><p>{C['r_p']}</p></div>
</div></section>
''' + cta(lang, C['cta_t'], C['cta_p']))
    return page('tech', lang, C['title'], C['desc'], body)


def shop(lang):
    C = {
    'de': dict(title='Campingshop', desc='Campingzubehör, Sanitärzusätze, Kühlschranklüfter, Gaswarner und Solarregler – online bestellen, Lieferung innerhalb Portugals.',
        eye='Campingshop', h1='Zubehör für Ihre nächste Tour', lead='Online bestellen und bequem per Paketdienst innerhalb Portugals liefern lassen.',
        notice='Über 18.000 Artikel aus dem Sortiment – vom Sanitärzusatz bis zum Ersatzteil. <strong>Nicht gefunden, was Sie suchen?</strong> Rufen Sie an oder schreiben Sie per <a href="https://wa.me/{wa}">WhatsApp</a> – wir können fast alles bestellen.',
        cats='Kategorien', fine='Alle Preise in Euro inkl. 23 % MwSt., zzgl. Versand. Bezahlung sicher über Stripe (Karte, Multibanco, MB WAY u. a.). Versandkostenfrei ab 120 € (Festland). <a href="{ship}">Versand &amp; Lieferung</a>',
        q_ph='Suchen: Artikel, Marke oder Artikelnummer …', q_btn='Suchen', all_brands='Alle Marken',
        sort=['Relevanz', 'Preis aufsteigend', 'Preis absteigend', 'Name A–Z'],),
    'en': dict(title='Camping shop', desc='Camping accessories, toilet additives, fridge fans, gas alarms and solar controllers – order online, delivered within Portugal.',
        eye='Camping shop', h1='Accessories for your next trip', lead='Order online and have it delivered by parcel service within Portugal.',
        notice='More than 18,000 items – from toilet additives to spare parts. <strong>Cannot find what you need?</strong> Call us or send a <a href="https://wa.me/{wa}">WhatsApp</a> message – we can order almost anything.',
        cats='Categories', fine='All prices in euros incl. 23% VAT, plus delivery. Secure payment via Stripe (card, Multibanco, MB WAY and more). Free delivery from €120 (mainland). <a href="{ship}">Shipping &amp; delivery</a>',
        q_ph='Search: item, brand or item number …', q_btn='Search', all_brands='All brands',
        sort=['Relevance', 'Price ascending', 'Price descending', 'Name A–Z'],),
    'pt': dict(title='Loja de campismo', desc='Acessórios de campismo, aditivos sanitários, ventiladores para frigorífico, detetores de gás e reguladores solares – encomende online, entrega em Portugal.',
        eye='Loja de campismo', h1='Acessórios para a sua próxima viagem', lead='Encomende online e receba por transportadora em Portugal.',
        notice='Mais de 18 000 artigos – do aditivo sanitário à peça de substituição. <strong>Não encontra o que procura?</strong> Ligue-nos ou envie uma mensagem por <a href="https://wa.me/{wa}">WhatsApp</a> – conseguimos encomendar quase tudo.',
        cats='Categorias', fine='Todos os preços em euros com IVA de 23 % incluído, portes à parte. Pagamento seguro via Stripe (cartão, Multibanco, MB WAY, entre outros). Portes grátis a partir de 120 € (continente). <a href="{ship}">Envio &amp; entrega</a>',
        q_ph='Pesquisar: artigo, marca ou referência …', q_btn='Pesquisar', all_brands='Todas as marcas',
        sort=['Relevância', 'Preço crescente', 'Preço decrescente', 'Nome A–Z'],),
    }[lang]
    body = hero(lang, 'hero-shop compact', C['eye'], C['h1'], C['lead'], actions=False) + f'''
<section class="block shop-top"><div class="wrap">
  <p id="checkout-note" class="notice" hidden role="status"></p>
  <div class="notice partner"><img src="/img/camping-profi.svg" alt="CAMPING-PROFI" width="120" height="49"><p><strong>{T[lang]['partner']} CAMPING-PROFI.</strong> {C['notice'].format(wa=WA)}</p></div>
  <form class="shop-search" id="shop-search" role="search">
    <input type="search" id="shop-q" name="q" placeholder="{C['q_ph']}" aria-label="{C['q_btn']}" autocomplete="off">
    <button class="btn" type="submit">{C['q_btn']}</button>
  </form>
  <div class="shop-layout">
    <details class="shop-cats" id="cat-box" open><summary><h2 class="h3">{C['cats']}</h2></summary><nav id="cat-tree" aria-label="{C['cats']}"></nav></details>
    <div>
      <div class="shop-bar">
        <span id="shop-count" role="status"></span>
        <select id="shop-brand" aria-label="{C['all_brands']}"><option value="">{C['all_brands']}</option></select>
        <select id="shop-sort" aria-label="{C['sort'][0]}">{''.join(f'<option value="{v}">{t}</option>' for v, t in zip(['', 'price', '-price', 'name'], C['sort']))}</select>
      </div>
      <div class="grid c3" id="products"></div>
      <nav class="pager" id="pager"></nav>
    </div>
  </div>
  <p class="note mt">{C['fine'].format(ship=url('shipping', lang))}</p>
</div></section>
'''
    return page('shop', lang, C['title'], C['desc'], body)


def hours(lang):
    C = {
    'de': dict(title='Öffnungszeiten', desc='Öffnungszeiten der Werkstatt Castelo Motorhomes in Pêra, Algarve: Montag bis Donnerstag 10–17 Uhr, Freitag 10–13 Uhr.',
        eye='Öffnungszeiten', h1='Wann wir für Sie da sind', lead='Kommen Sie während der Öffnungszeiten vorbei – für größere Reparaturen und Einbauten vereinbaren Sie am besten einen Termin.',
        tz='Zeiten in portugiesischer Ortszeit.', a_h='Terminvereinbarung',
        a_p='Für größere Reparaturen und Einbauten empfehlen wir einen Termin, damit Sie nicht warten müssen. Buchen Sie ihn bequem online – wir bestätigen ihn per E-Mail. Oder rufen Sie an bzw. schreiben Sie per WhatsApp.',
        f_h='Feiertage &amp; Betriebsurlaub', f_p='An portugiesischen Feiertagen und über Weihnachten/Neujahr ist die Werkstatt geschlossen. <strong>Betriebsferien: 21.12.2026 bis 04.01.2027.</strong>'),
    'en': dict(title='Opening hours', desc='Opening hours of the Castelo Motorhomes workshop in Pêra, Algarve: Monday to Thursday 10:00–17:00, Friday 10:00–13:00.',
        eye='Opening hours', h1='When we are here for you', lead='Drop in during our opening hours – for larger repairs and installations it is best to book an appointment.',
        tz='Times are Portuguese local time.', a_h='Appointments',
        a_p='For larger repairs and installations we recommend booking an appointment so you do not have to wait. Book it online – we confirm by email. Or call us or send a WhatsApp message.',
        f_h='Public holidays &amp; closures', f_p='The workshop is closed on Portuguese public holidays and over Christmas/New Year. <strong>Holiday closure: 21 Dec 2026 to 4 Jan 2027.</strong>'),
    'pt': dict(title='Horário', desc='Horário da oficina Castelo Motorhomes em Pêra, Algarve: segunda a quinta das 10h às 17h, sexta das 10h às 13h.',
        eye='Horário', h1='Quando estamos disponíveis', lead='Visite-nos dentro do horário – para reparações e instalações maiores, o melhor é fazer marcação.',
        tz='Horário de Portugal continental.', a_h='Marcações',
        a_p='Para reparações e instalações maiores recomendamos marcação, para não ter de esperar. Marque online – confirmamos por e-mail. Ou ligue-nos ou envie uma mensagem por WhatsApp.',
        f_h='Feriados &amp; férias', f_p='A oficina está encerrada nos feriados nacionais e no Natal/Ano Novo. <strong>Férias: 21/12/2026 a 04/01/2027.</strong>'),
    }[lang]
    body = hero(lang, 'hero-zeiten', C['eye'], C['h1'], C['lead']) + f'''
<section class="block"><div class="wrap grid c2">
  <div><p class="open-now" data-open-now hidden></p>
  {hours_table(lang)}
  <p class="note mt">{C['tz']}</p></div>
  <div><h2>{C['a_h']}</h2>
  <p>{C['a_p']}</p>
  <h3>{C['f_h']}</h3>
  <p>{C['f_p']}</p>
  <p><a class="btn" href="{url('booking', lang)}">{T[lang]['btn_appt']}</a></p></div>
</div></section>
''' + partner_poferries(lang)
    return page('hours', lang, C['title'], C['desc'], body)


def contact(lang):
    L = T[lang]
    C = {
    'de': dict(title='Kontakt', desc='Kontakt zu Castelo Motorhomes and Caravan Repairs in Pêra, Algarve: Telefon, WhatsApp, E-Mail und Kontaktformular.',
        eye='Kontakt', h1='So erreichen Sie uns', lead='Am schnellsten geht es per Telefon oder WhatsApp – gerne mit einem Foto vom Problem.',
        h='Kontaktdaten', route='Route planen', hours_h='Öffnungszeiten', hours_p='Mo – Do 10:00 – 17:00 · Fr 10:00 – 13:00'),
    'en': dict(title='Contact', desc='Contact Castelo Motorhomes and Caravan Repairs in Pêra, Algarve: phone, WhatsApp, email and contact form.',
        eye='Contact', h1='How to reach us', lead='The quickest way is by phone or WhatsApp – feel free to send a photo of the problem.',
        h='Contact details', route='Get directions', hours_h='Opening hours', hours_p='Mon – Thu 10:00 – 17:00 · Fri 10:00 – 13:00'),
    'pt': dict(title='Contacto', desc='Contacte a Castelo Motorhomes and Caravan Repairs em Pêra, Algarve: telefone, WhatsApp, e-mail e formulário de contacto.',
        eye='Contacto', h1='Como nos contactar', lead='A forma mais rápida é por telefone ou WhatsApp – envie-nos uma fotografia do problema.',
        h='Dados de contacto', route='Ver percurso', hours_h='Horário', hours_p='Seg – Qui 10:00 – 17:00 · Sex 10:00 – 13:00'),
    }[lang]
    body = hero(lang, 'hero-kontakt', C['eye'], C['h1'], C['lead'], actions=False) + f'''
<section class="block"><div class="wrap grid c2 top">
  <div><h2>{C['h']}</h2>
  <ul class="contact-list">
    <li><span>{L['mobile']} / WhatsApp</span><a href="tel:{TEL_M}">{TEL_M_H}</a></li>
    <li><span>{L['email']}</span><a href="mailto:{MAIL}">{MAIL}</a></li>
    <li><span>{L['location']}</span>{L['place']}</li>
  </ul>
  <p><a class="btn wa" href="https://wa.me/{WA}">{L['wa_label']}</a> <a class="btn dark" href="{MAPS}" rel="noopener">{C['route']}</a></p>
  <h3 class="mt">{C['hours_h']}</h3>
  <p>{C['hours_p']}</p></div>
  {form(lang)}
</div></section>
'''
    return page('contact', lang, C['title'], C['desc'], body)


def booking(lang):
    L = T[lang]
    C = {
    'de': dict(title='Termin buchen', desc='Werkstatt-Termin bei Castelo Motorhomes in Pêra, Algarve online anfragen: Elektrik, Gas, Wasser, Aufbau, Solar und Einbauten.',
        eye='Termin', h1='Werkstatt-Termin anfragen', lead='Wählen Sie Leistung, Tag und Uhrzeit. Wir bestätigen den Termin per E-Mail – oder schlagen Ihnen einen anderen vor.',
        h='Ihr Wunschtermin', service='Was sollen wir uns ansehen?', services=['Elektrik 12 V / 230 V', 'Gasanlage', 'Wasser / Sanitär', 'Aufbau / Undichtigkeit', 'Solar / Batterie', 'Einbau Zubehör', 'Sonstiges'],
        day='Tag', time='Uhrzeit', loading='Freie Termine werden geladen …', none='Zurzeit sind online keine Termine frei. Bitte rufen Sie uns an oder schreiben Sie per WhatsApp.',
        pick='Bitte zuerst einen Tag wählen', msg='Beschreibung (optional)', msg_ph='Was ist das Problem? Gern auch Marke/Modell und Baujahr.',
        send='Termin anfragen', ok='Danke! Ihre Anfrage ist da. Sie erhalten gleich eine E-Mail – sobald wir den Termin bestätigt haben, noch eine.',
        taken='Diese Zeit wurde gerade vergeben – bitte eine andere wählen.', invalid='Bitte Name, gültige E-Mail, Tag und Uhrzeit angeben.',
        failed='Das hat leider nicht geklappt. Bitte rufen Sie uns an oder schreiben Sie per WhatsApp.',
        info_h='So läuft es ab', info=['Sie wählen einen freien Termin und senden die Anfrage.', 'Wir prüfen und bestätigen per E-Mail – meist am selben Werktag.', 'Passt es nicht, schlagen wir einen anderen Termin vor; Sie nehmen ihn mit einem Klick an.'],
        noscript='Für die Terminauswahl wird JavaScript benötigt. Alternativ rufen Sie uns an.'),
    'en': dict(title='Book an appointment', desc='Request a workshop appointment at Castelo Motorhomes in Pêra, Algarve online: electrics, gas, water, bodywork, solar and installations.',
        eye='Appointment', h1='Request a workshop appointment', lead='Choose the service, day and time. We confirm the appointment by email – or suggest another one.',
        h='Your preferred appointment', service='What should we look at?', services=['Electrics 12 V / 230 V', 'Gas system', 'Water / plumbing', 'Bodywork / leaks', 'Solar / battery', 'Fitting accessories', 'Other'],
        day='Day', time='Time', loading='Loading free appointments …', none='There are currently no appointments available online. Please call us or send a WhatsApp message.',
        pick='Please choose a day first', msg='Description (optional)', msg_ph='What is the problem? Make/model and year are helpful too.',
        send='Request appointment', ok='Thank you! Your request has arrived. You will receive an email shortly – and another one as soon as we have confirmed the appointment.',
        taken='This time has just been taken – please choose another one.', invalid='Please enter your name, a valid email, day and time.',
        failed='Sorry, that did not work. Please call us or send a WhatsApp message.',
        info_h='How it works', info=['Choose a free time and send your request.', 'We check it and confirm by email – usually on the same working day.', 'If it does not suit us, we suggest another time; you accept it with one click.'],
        noscript='JavaScript is required to choose an appointment. Alternatively, please call us.'),
    'pt': dict(title='Marcar oficina', desc='Peça uma marcação na oficina Castelo Motorhomes em Pêra, Algarve: eletricidade, gás, água, carroçaria, solar e instalações.',
        eye='Marcação', h1='Pedir marcação na oficina', lead='Escolha o serviço, o dia e a hora. Confirmamos a marcação por e-mail – ou propomos outra data.',
        h='A sua data pretendida', service='O que devemos verificar?', services=['Eletricidade 12 V / 230 V', 'Instalação de gás', 'Água / canalização', 'Carroçaria / infiltrações', 'Solar / bateria', 'Montagem de acessórios', 'Outro'],
        day='Dia', time='Hora', loading='A carregar horários livres …', none='De momento não há horários disponíveis online. Ligue-nos ou envie uma mensagem por WhatsApp.',
        pick='Escolha primeiro um dia', msg='Descrição (opcional)', msg_ph='Qual é o problema? Marca/modelo e ano também ajudam.',
        send='Pedir marcação', ok='Obrigado! O seu pedido foi recebido. Vai receber um e-mail – e outro assim que confirmarmos a marcação.',
        taken='Esta hora acabou de ser ocupada – escolha outra.', invalid='Indique o nome, um e-mail válido, o dia e a hora.',
        failed='Não foi possível enviar. Ligue-nos ou envie uma mensagem por WhatsApp.',
        info_h='Como funciona', info=['Escolhe um horário livre e envia o pedido.', 'Verificamos e confirmamos por e-mail – normalmente no mesmo dia útil.', 'Se não for possível, propomos outra data; aceita com um clique.'],
        noscript='É necessário JavaScript para escolher a data. Em alternativa, ligue-nos.'),
    }[lang]
    F = L['form']
    keys = ['elektrik', 'gas', 'wasser', 'aufbau', 'solar', 'einbau', 'sonstiges']
    opts = ''.join(f'<option value="{k}">{n}</option>' for k, n in zip(keys, C['services']))
    msgs = ' '.join(f'data-{k}="{C[k]}"' for k in ('loading', 'none', 'pick', 'ok', 'taken', 'invalid', 'failed'))
    info = ''.join(f'<li>{x}</li>' for x in C['info'])
    body = hero(lang, 'hero-zeiten', C['eye'], C['h1'], C['lead'], actions=False) + f"""
<section class="block"><div class="wrap grid c2 top">
  <form class="contact booking" novalidate {msgs}>
    <h2>{C['h']}</h2>
    <label for="b-service">{C['service']}</label>
    <select id="b-service" name="service">{opts}</select>
    <div class="row">
      <div><label for="b-day">{C['day']}</label><select id="b-day" name="date" required disabled><option value="">{C['loading']}</option></select></div>
      <div><label for="b-time">{C['time']}</label><select id="b-time" name="time" required disabled><option value="">{C['pick']}</option></select></div>
    </div>
    <div class="row">
      <div><label for="b-name">{F['name']}</label><input id="b-name" name="name" autocomplete="name" required></div>
      <div><label for="b-email">{F['email']}</label><input id="b-email" name="email" type="email" autocomplete="email" required></div>
    </div>
    <div class="row">
      <div><label for="b-phone">{F['phone']}</label><input id="b-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="b-vehicle">{F['vehicle']}</label><input id="b-vehicle" name="vehicle" placeholder="{F['vehicle_ph']}"></div>
    </div>
    <label for="b-msg">{C['msg']}</label>
    <textarea id="b-msg" name="message" placeholder="{C['msg_ph']}"></textarea>
    <div class="hp" aria-hidden="true"><label for="b-web">{F['hp']}</label><input id="b-web" name="website" tabindex="-1" autocomplete="off"></div>
    <button class="btn" type="submit">{C['send']}</button>
    <p class="form-msg" role="status"></p>
    <noscript><p class="note">{C['noscript']} <a href="tel:{TEL_M}">{TEL_M_H}</a></p></noscript>
    <p class="note">{F['note']} <a href="{url('legal', lang)}#datenschutz">{L['privacy']}</a>.</p>
  </form>
  <div><h2>{C['info_h']}</h2><ol class="steps">{info}</ol>
  {hours_table(lang)}
  <p class="mt"><a class="btn wa" href="https://wa.me/{WA}">{L['wa_label']}</a></p></div>
</div></section>
""" + partner_camperdays(lang)
    return page('booking', lang, C['title'], C['desc'], body)


def legal(lang):
    L = T[lang]
    place = L['place']
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'
    cimaal = 'Centro de Arbitragem de Conflitos de Consumo do Algarve (CIMAAL), Avenida 5 de Outubro, n.º 55, R/C Dto., 8000-075 Faro, <a href="https://www.consumoalgarve.pt/">consumoalgarve.pt</a>'
    C = {
    'de': f'''<h1>Impressum</h1>
<p><strong>{NAME}</strong><br>Werkstatt für Wohnmobile und Wohnwagen<br>{place}<br>NIF / USt-IdNr.: {NIF}</p>
<p>Telefon: <a href="tel:{TEL_M}">{TEL_M_H}</a><br>E-Mail: {mail}</p>
<h2>Streitbeilegung</h2>
<p>Im Streitfall können Verbraucher die zuständige Schlichtungsstelle anrufen: {cimaal}. Weitere Stellen unter <a href="https://www.consumidor.gov.pt/">consumidor.gov.pt</a>. Das Beschwerdebuch (Livro de Reclamações) finden Sie online unter <a href="https://www.livroreclamacoes.pt/">livroreclamacoes.pt</a>.</p>
<h2 id="datenschutz">Datenschutz</h2>
<p>Wir nehmen den Schutz Ihrer Daten ernst und verarbeiten sie nur, soweit es für unsere Leistungen nötig ist (Art. 6 Abs. 1 lit. b und f DSGVO). Wir geben keine Daten zu Werbezwecken an Dritte weiter.</p>
<h3>Verantwortlich</h3><p>{NAME}, {place}, {mail}</p>
<h3>Besuch der Website</h3><p>Diese Website setzt keine Tracking- oder Werbe-Cookies und bindet keine externen Schriften, Karten oder Videos ein. Der Hosting-Anbieter speichert technisch notwendige Zugriffsdaten (z. B. IP-Adresse, Zeitpunkt) kurzzeitig, um die Seite sicher auszuliefern. Der Warenkorb wird nur in Ihrem Browser gespeichert.</p>
<h3>Kontaktformular und E-Mail</h3><p>Wenn Sie uns schreiben, verwenden wir Ihre Angaben (Name, E-Mail, ggf. Telefon, Fahrzeug, Nachricht) nur zur Bearbeitung Ihrer Anfrage. Die Nachricht wird über den E-Mail-Dienst Brevo (Sendinblue SAS, Frankreich) an uns zugestellt.</p>
<h3>Bestellungen im Campingshop</h3><p>Die Bezahlung erfolgt über Stripe Payments Europe Ltd. (Irland). Ihre Zahlungsdaten geben Sie direkt bei Stripe ein; wir erhalten nur die für die Bestellung nötigen Angaben (Name, Adresse, E-Mail, Telefon, bestellte Artikel). Rechnungsdaten bewahren wir gemäß den gesetzlichen Fristen auf.</p>
<h3>WhatsApp</h3><p>Wenn Sie uns über WhatsApp kontaktieren, gelten zusätzlich die Datenschutzbestimmungen von WhatsApp (Meta). Nutzen Sie alternativ Telefon oder E-Mail.</p>
<h3>Ihre Rechte</h3><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Schreiben Sie uns dazu an {mail}. Beschwerden können Sie an die portugiesische Datenschutzbehörde CNPD richten (<a href="https://www.cnpd.pt/">cnpd.pt</a>).</p>
<h2>Widerrufsrecht für Online-Bestellungen</h2>
<p>Verbraucher können Online-Bestellungen innerhalb von 14 Tagen ab Erhalt der Ware ohne Angabe von Gründen widerrufen. Eine formlose Mitteilung per E-Mail genügt. Wir erstatten den Kaufpreis innerhalb von 14 Tagen nach Eingang des Widerrufs; die Kosten der Rücksendung trägt der Kunde. Ausgenommen sind geöffnete Hygieneartikel und speziell für Sie bestellte Ware.</p>''',
    'en': f'''<h1>Legal notice</h1>
<p><strong>{NAME}</strong><br>Workshop for motorhomes and caravans<br>{place}<br>NIF / VAT no.: {NIF}</p>
<p>Phone: <a href="tel:{TEL_M}">{TEL_M_H}</a><br>Email: {mail}</p>
<h2>Dispute resolution</h2>
<p>In the event of a dispute, consumers may contact the competent alternative dispute resolution body: {cimaal}. Further bodies are listed at <a href="https://www.consumidor.gov.pt/">consumidor.gov.pt</a>. The official complaints book (Livro de Reclamações) is available online at <a href="https://www.livroreclamacoes.pt/">livroreclamacoes.pt</a>.</p>
<h2 id="datenschutz">Privacy</h2>
<p>We take the protection of your data seriously and only process it as far as necessary for our services (Art. 6(1)(b) and (f) GDPR). We do not pass data on to third parties for advertising.</p>
<h3>Controller</h3><p>{NAME}, {place}, {mail}</p>
<h3>Visiting this website</h3><p>This website sets no tracking or advertising cookies and does not embed external fonts, maps or videos. The hosting provider briefly stores technically necessary access data (e.g. IP address, time) to deliver the site securely. Your basket is stored only in your browser.</p>
<h3>Contact form and email</h3><p>When you write to us, we use your details (name, email, phone if given, vehicle, message) only to handle your enquiry. The message is delivered to us via the email service Brevo (Sendinblue SAS, France).</p>
<h3>Orders in the camping shop</h3><p>Payment is processed by Stripe Payments Europe Ltd. (Ireland). You enter your payment details directly with Stripe; we only receive the information needed for the order (name, address, email, phone, items ordered). Invoice data is kept for the statutory periods.</p>
<h3>WhatsApp</h3><p>If you contact us via WhatsApp, the privacy policy of WhatsApp (Meta) also applies. Alternatively, use phone or email.</p>
<h3>Your rights</h3><p>You have the right of access, rectification, erasure, restriction of processing, data portability and objection. Write to us at {mail}. You may lodge complaints with the Portuguese data protection authority CNPD (<a href="https://www.cnpd.pt/">cnpd.pt</a>).</p>
<h2>Right of withdrawal for online orders</h2>
<p>Consumers may withdraw from online orders within 14 days of receiving the goods without giving reasons. An informal email is sufficient. We refund the purchase price within 14 days of receiving the withdrawal; the customer bears the cost of return shipping. Opened hygiene products and goods ordered specially for you are excluded.</p>''',
    'pt': f'''<h1>Informação legal</h1>
<p><strong>{NAME}</strong><br>Oficina de autocaravanas e caravanas<br>{place}<br>NIF: {NIF}</p>
<p>Telefone: <a href="tel:{TEL_M}">{TEL_M_H}</a><br>E-mail: {mail}</p>
<h2>Resolução alternativa de litígios</h2>
<p>Em caso de litígio, o consumidor pode recorrer à entidade de resolução alternativa de litígios competente: {cimaal}. Mais informações em <a href="https://www.consumidor.gov.pt/">consumidor.gov.pt</a>. O Livro de Reclamações eletrónico está disponível em <a href="https://www.livroreclamacoes.pt/">livroreclamacoes.pt</a>.</p>
<h2 id="datenschutz">Privacidade</h2>
<p>Levamos a proteção dos seus dados a sério e tratamo-los apenas na medida do necessário para os nossos serviços (art. 6.º, n.º 1, alíneas b) e f) do RGPD). Não cedemos dados a terceiros para fins publicitários.</p>
<h3>Responsável pelo tratamento</h3><p>{NAME}, {place}, {mail}</p>
<h3>Visita ao site</h3><p>Este site não utiliza cookies de rastreamento ou publicidade e não incorpora tipos de letra, mapas ou vídeos externos. O fornecedor de alojamento guarda por pouco tempo os dados de acesso tecnicamente necessários (p. ex. endereço IP, hora) para servir o site em segurança. O carrinho é guardado apenas no seu navegador.</p>
<h3>Formulário de contacto e e-mail</h3><p>Quando nos escreve, usamos os seus dados (nome, e-mail, telefone se indicado, veículo, mensagem) apenas para tratar o seu pedido. A mensagem é-nos entregue através do serviço de e-mail Brevo (Sendinblue SAS, França).</p>
<h3>Encomendas na loja de campismo</h3><p>O pagamento é processado pela Stripe Payments Europe Ltd. (Irlanda). Introduz os dados de pagamento diretamente na Stripe; recebemos apenas os dados necessários à encomenda (nome, morada, e-mail, telefone, artigos). Os dados de faturação são conservados pelos prazos legais.</p>
<h3>WhatsApp</h3><p>Se nos contactar por WhatsApp, aplica-se também a política de privacidade do WhatsApp (Meta). Em alternativa, use o telefone ou o e-mail.</p>
<h3>Os seus direitos</h3><p>Tem direito de acesso, retificação, apagamento, limitação do tratamento, portabilidade e oposição. Escreva-nos para {mail}. Pode apresentar reclamação à Comissão Nacional de Proteção de Dados – CNPD (<a href="https://www.cnpd.pt/">cnpd.pt</a>).</p>
<h2>Direito de livre resolução nas compras online</h2>
<p>O consumidor pode resolver o contrato de compra online no prazo de 14 dias a contar da receção dos bens, sem indicar motivo. Basta um e-mail. Reembolsamos o preço no prazo de 14 dias após a receção da declaração; os custos de devolução ficam a cargo do cliente. Excluem-se artigos de higiene abertos e bens encomendados especificamente para si.</p>''',
    }[lang]
    title = {'de': 'Impressum &amp; Datenschutz', 'en': 'Legal notice &amp; privacy', 'pt': 'Informação legal &amp; privacidade'}[lang]
    desc = {'de': 'Impressum und Datenschutzerklärung von Castelo Motorhomes and Caravan Repairs.',
            'en': 'Legal notice and privacy policy of Castelo Motorhomes and Caravan Repairs.',
            'pt': 'Informação legal e política de privacidade da Castelo Motorhomes and Caravan Repairs.'}[lang]
    return page('legal', lang, title, desc, f'<section class="block white"><div class="wrap legal">\n{C}\n</div></section>')


TIERS = [('bis 1 kg', 'up to 1 kg', 'até 1 kg', '13,95'), ('ab 1 kg', 'from 1 kg', 'a partir de 1 kg', '14,95'),
         ('ab 2 kg', 'from 2 kg', 'a partir de 2 kg', '15,95'), ('ab 3 kg', 'from 3 kg', 'a partir de 3 kg', '17,95'),
         ('ab 5 kg', 'from 5 kg', 'a partir de 5 kg', '21,95'), ('ab 8 kg', 'from 8 kg', 'a partir de 8 kg', '23,95'),
         ('ab 10 kg', 'from 10 kg', 'a partir de 10 kg', '28,95'), ('ab 15 kg', 'from 15 kg', 'a partir de 15 kg', '34,95'),
         ('ab 20 kg', 'from 20 kg', 'a partir de 20 kg', '39,95'), ('ab 25 kg', 'from 25 kg', 'a partir de 25 kg', '46,95'),
         ('jedes weitere Paket', 'each additional parcel', 'cada volume adicional', '46,95')]


def shipping(lang):
    C = {
    'de': dict(title='Versand &amp; Lieferung', desc='Versandkosten und Lieferung von Castelo Motorhomes: Paketdienst und Spedition innerhalb Portugals, versandkostenfrei ab 120 €.',
        eye='Versand &amp; Lieferung', h1='So kommt Ihre Bestellung zu Ihnen', lead='Versand innerhalb Portugals (Festland) per Paketdienst oder Spedition.',
        free_h='Versandkostenfrei ab 120 €', free_p='Ab einem Bestellwert von 120 € erfolgt die Lieferung per Paketdienst innerhalb Portugals (außer Inseln) versandkostenfrei.',
        area_h='Liefergebiet', area_p='Wir versenden nur innerhalb Portugals. Lieferungen auf die Inseln (Madeira, Azoren) bitte vorher <a href="{contact}">erfragen</a>.',
        costs_h='Versandkosten', col=('Versandart', 'Gewicht', 'Preis'), parcel='Paketdienst', freight='Spedition', freight_w='nach Volumengewicht', on_req='auf Anfrage',
        costs_note='Alle Preise inkl. MwSt. Maßgeblich ist das Gesamtgewicht der Bestellung. Die passende Versandart wird an der Kasse automatisch berechnet.',
        small_h='Lieferung von Kleinteilen', small_p='Kleinteile wie zum Beispiel Geschirr, Sanitärmittel, Ladegeräte etc. werden von uns schnell und zuverlässig per Paketdienst versendet.',
        big_h='Lieferung von Großteilen', big_p='Sperrige oder schwere Produkte wie zum Beispiel Markisen, Lastenträger, große Batterien etc. versenden wir per Spedition. Sobald die Ware versendet wurde, wird sich die ausliefernde Spedition innerhalb von 3 Werktagen telefonisch mit Ihnen in Verbindung setzen, um einen Liefertermin zu vereinbaren. Die Lieferung erfolgt bis Bordsteinkante. <strong>Die Speditionskosten nennen wir Ihnen auf Anfrage</strong> – Speditionsware bitte per WhatsApp, Telefon oder E-Mail bei uns anfragen, Sie erhalten ein Lieferangebot.'),
    'en': dict(title='Shipping &amp; delivery', desc='Shipping costs and delivery at Castelo Motorhomes: parcel service and freight within Portugal, free delivery from €120.',
        eye='Shipping &amp; delivery', h1='How your order gets to you', lead='Delivery within mainland Portugal by parcel service or freight carrier.',
        free_h='Free delivery from €120', free_p='From an order value of €120, parcel delivery within Portugal (excluding the islands) is free of charge.',
        area_h='Delivery area', area_p='We only ship within Portugal. For deliveries to the islands (Madeira, Azores) please <a href="{contact}">ask us first</a>.',
        costs_h='Shipping costs', col=('Method', 'Weight', 'Price'), parcel='Parcel service', freight='Freight carrier', freight_w='by volumetric weight', on_req='on request',
        costs_note='All prices incl. VAT. The total weight of the order applies. The right shipping method is calculated automatically at checkout.',
        small_h='Delivery of small items', small_p='Small items such as tableware, toilet chemicals, chargers etc. are shipped quickly and reliably by parcel service.',
        big_h='Delivery of large items', big_p='Bulky or heavy products such as awnings, load carriers, large batteries etc. are shipped by freight carrier. Once the goods have been dispatched, the carrier will phone you within 3 working days to arrange a delivery date. Delivery is to the kerb. <strong>Freight costs are quoted on request</strong> – please ask us for freight items by WhatsApp, phone or email and we will send you a delivery quote.'),
    'pt': dict(title='Envio &amp; entrega', desc='Portes e entrega na Castelo Motorhomes: transportadora e transitário em Portugal, portes grátis a partir de 120 €.',
        eye='Envio &amp; entrega', h1='Como a sua encomenda chega até si', lead='Envio para Portugal continental por transportadora ou transitário.',
        free_h='Portes grátis a partir de 120 €', free_p='A partir de um valor de encomenda de 120 €, o envio por transportadora em Portugal (exceto ilhas) é gratuito.',
        area_h='Área de entrega', area_p='Enviamos apenas para Portugal. Para entregas nas ilhas (Madeira, Açores), <a href="{contact}">contacte-nos primeiro</a>.',
        costs_h='Portes de envio', col=('Modo de envio', 'Peso', 'Preço'), parcel='Transportadora', freight='Transitário', freight_w='conforme o peso volumétrico', on_req='sob consulta',
        costs_note='Todos os preços com IVA incluído. Conta o peso total da encomenda. O modo de envio adequado é calculado automaticamente no pagamento.',
        small_h='Entrega de artigos pequenos', small_p='Artigos pequenos como loiça, produtos sanitários, carregadores, etc. são enviados de forma rápida e fiável por transportadora.',
        big_h='Entrega de artigos grandes', big_p='Produtos volumosos ou pesados como toldos, porta-cargas, baterias grandes, etc. são enviados por transitário. Após a expedição, o transitário contacta-o por telefone no prazo de 3 dias úteis para combinar a data de entrega. A entrega é feita até ao passeio. <strong>Os portes por transitário são indicados sob consulta</strong> – peça-nos estes artigos por WhatsApp, telefone ou e-mail e enviamos um orçamento de entrega.'),
    }[lang]
    li = {'de': 0, 'en': 1, 'pt': 2}[lang]
    rows = ''.join(f'<tr><td>{C["parcel"]}</td><td>{t[li]}</td><td>{t[3].replace(",", ".") if lang == "en" else t[3]} €</td></tr>' for t in TIERS)
    rows += f'<tr><td>{C["freight"]}</td><td>{C["freight_w"]}</td><td>{C["on_req"]}</td></tr>'
    body = hero(lang, 'hero-shop', C['eye'], C['h1'], C['lead'], actions=False) + f"""
<section class="block"><div class="wrap grid c2 top">
  <div>
    <div class="notice ok"><strong>{C['free_h']}</strong><br>{C['free_p']}</div>
    <h2>{C['costs_h']}</h2>
    <table class="hours ship-table"><tr><th>{C['col'][0]}</th><th>{C['col'][1]}</th><th>{C['col'][2]}</th></tr>{rows}</table>
    <p class="note mt">{C['costs_note']}</p>
  </div>
  <div>
    <h2>{C['area_h']}</h2><p>{C['area_p'].format(contact=url('contact', lang))}</p>
    <h3>{C['small_h']}</h3><p>{C['small_p']}</p>
    <h3>{C['big_h']}</h3><p>{C['big_p']}</p>
    <p><a class="btn" href="{url('shop', lang)}">{T[lang]['nav'][3]}</a></p>
  </div>
</div></section>
"""
    return page('shipping', lang, C['title'], C['desc'], body)


def notfound(lang):
    C = {'de': ('Seite nicht gefunden', 'Die Seite gibt es leider nicht (mehr).', 'Zur Startseite'),
         'en': ('Page not found', 'Sorry, this page does not exist (any more).', 'Go to the home page'),
         'pt': ('Página não encontrada', 'Esta página não existe (ou já não existe).', 'Ir para o início')}[lang]
    html = page('home', lang, C[0], C[1],
                f'<section class="block"><div class="wrap"><h1>{C[0]}</h1><p>{C[1]}</p><p><a class="btn" href="{url("home", lang)}">{C[2]}</a></p></div></section>')
    return html.replace(f'<title>{C[0]}</title>', f'<title>{C[0]} | Castelo Motorhomes</title>\n<meta name="robots" content="noindex">')


def sitemap():
    rows = []
    for key in [k for k in SLUGS if k != 'item']:
        for lang in LANGS:
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{DOMAIN}{url(key, l)}"/>' for l in LANGS)
            rows.append(f'<url><loc>{DOMAIN}{url(key, lang)}</loc>{alts}</url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')


def write(path, html):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)


if __name__ == '__main__':
    n = 0
    for lang in LANGS:
        for key, fn in [('home', home), ('services', services), ('tech', tech), ('shop', shop),
                        ('hours', hours), ('contact', contact), ('legal', legal), ('shipping', shipping), ('booking', booking)]:
            write(filepath(key, lang), fn(lang)); n += 1
        write(os.path.join(ROOT, '' if lang == 'de' else lang, '404.html'), notfound(lang)); n += 1
        write(os.path.join(os.path.dirname(ROOT), 'templates', f'product-{lang}.html'),
              page('item', lang, '{{TITLE}}', '{{DESC}}', '{{BODY}}')); n += 1
    write(os.path.join(ROOT, 'sitemap.xml'), sitemap())
    write(os.path.join(ROOT, 'robots.txt'), f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\nSitemap: {DOMAIN}/sitemap-products.xml\n')
    print(n, 'Seiten erzeugt')
