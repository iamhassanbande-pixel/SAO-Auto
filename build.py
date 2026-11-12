# -*- coding: utf-8 -*-
"""Génère les pages HTML statiques de la maquette SAO AUTO Services dans ./site
Usage : python build.py
"""
import os, json, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")

NAME = "Garage SAO AUTO Services"
TEL = "+22678019535"; TEL_FMT = "+226 78 01 95 35"
WA = "22678240040"; WA_FMT = "+226 78 24 00 40"
MAIL = "saoautoservices@gmail.com"
FB = "https://www.facebook.com/SAO.AUTOSERVICES"
ADDR = "Avenue de la ZAD, Ouagadougou, Burkina Faso"
MAPS = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote("Garage SAO AUTO Services Avenue de la ZAD Ouagadougou")
WA_MSG = urllib.parse.quote("Bonjour SAO AUTO Services, je souhaite un renseignement.")
WA_LINK = f"https://wa.me/{WA}?text={WA_MSG}"

def svg(body, fill=False, vb="0 0 24 24"):
    if fill:
        return f'<svg viewBox="{vb}" fill="currentColor" aria-hidden="true">{body}</svg>'
    return f'<svg viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'

IC = {
 "phone": svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'),
 "wa": svg('<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.2c-.2.6-1.2 1.1-1.7 1.2-.4.1-1 .1-1.6-.1a13 13 0 0 1-5.5-4.5c-.5-.7-1.3-1.8-1.3-3 0-1.1.6-1.7.8-1.9.2-.2.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.4.6c-.2.2-.3.3-.1.6.2.3.8 1.2 1.6 1.9 1.1.9 2 1.2 2.3 1.4.3.1.5.1.6-.1l.8-1c.2-.3.4-.2.7-.1l1.8.9c.3.1.5.2.5.4.1.2.1.8-.1 1.2z"/>', fill=True),
 "pin": svg('<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/>'),
 "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'),
 "fb": svg('<path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/>', fill=True),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 "diag": svg('<path d="M3 10h2l1-2h3l1-2h5l1 2h2l2 3v5h-2v1H9l-2-2H5v-3H3z"/><path d="M12 11v3M10.5 12.5h3"/>'),
 "wrench": svg('<path d="M14.7 6.3a4 4 0 0 0 5 5l-9.4 9.4a2.1 2.1 0 0 1-3-3z"/><path d="M14.7 6.3a4 4 0 0 1 5-1.7l-2.6 2.6 .7 2.2 2.2.7 2.6-2.6a4 4 0 0 1-1.7 5"/>'),
 "bolt": svg('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>'),
 "gauge": svg('<path d="M4.2 18a9 9 0 1 1 15.6 0"/><path d="m12 13 4-4"/><circle cx="12" cy="13" r="1.4"/>'),
 "car": svg('<path d="M5 16V11l2-5h10l2 5v5"/><path d="M3 16h18v3h-2.5v-1.5h-13V19H3z"/><circle cx="7.5" cy="13" r=".6"/><circle cx="16.5" cy="13" r=".6"/>'),
 "tire": svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M12 3v6M12 15v6M3 12h6M15 12h6M5.6 5.6l4.2 4.2M14.2 14.2l4.2 4.2M18.4 5.6l-4.2 4.2M9.8 14.2l-4.2 4.2"/>'),
 "shield": svg('<path d="M12 3 4.5 6v6c0 4.5 3 7.7 7.5 9 4.5-1.3 7.5-4.5 7.5-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>'),
 "users": svg('<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.4"/><path d="M16.5 14.2A5 5 0 0 1 21 19"/>'),
 "lift": svg('<path d="M4 20V4M20 20V4M4 9h16"/><path d="M7 15h10"/>'),
 "book": svg('<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 8h7M8 12h7"/>'),
}

NAV = [("index.html","Accueil"),("services.html","Services"),("realisations.html","Réalisations"),("conseils.html","Conseils"),("a-propos.html","À propos"),("contact.html","Contact")]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">'

def page(fname, title, desc, body, extra_head="", og_img="assets/img/facade.webp"):
    nav = "".join(f'<a class="link" href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a>' for h,t in NAV)
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a1a4c">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="fr_BF">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/icon-192.png">
{FONTS}
<link rel="stylesheet" href="assets/css/style.css">
{extra_head}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{NAME} — accueil"><img src="assets/img/logo-sm.webp" width="97" height="54" alt="{NAME}"></a>
    <button class="nav-toggle" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu"><span></span></button>
    <nav class="nav" id="menu" aria-label="Navigation principale">
      {nav}
      <div class="nav-cta">
        <a class="btn btn-red" href="tel:{TEL}">{IC["phone"]} Appeler {TEL_FMT}</a>
        <a class="btn btn-wa" href="{WA_LINK}" target="_blank" rel="noopener">{IC["wa"]} WhatsApp</a>
      </div>
      <a class="btn btn-red nav-cta-desktop" href="tel:{TEL}">{IC["phone"]} {TEL_FMT}</a>
    </nav>
  </div>
</header>
<main id="contenu">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="foot-logo" href="index.html"><img src="assets/img/logo-sm.webp" width="90" height="50" alt="{NAME}" loading="lazy"></a>
        <p>Garage et vendeur de pneus à Ouagadougou. Diagnostic, mécanique, tuning, électricité et entretien toutes marques.</p>
        <p><a href="{FB}" target="_blank" rel="noopener">Suivre le garage sur Facebook →</a></p>
      </div>
      <div>
        <h4>Navigation</h4>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul>
      </div>
      <div>
        <h4>Nous joindre</h4>
        <ul>
          <li>{ADDR}</li>
          <li><a href="tel:{TEL}">Tél. {TEL_FMT}</a></li>
          <li><a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {WA_FMT}</a></li>
          <li><a href="mailto:{MAIL}">{MAIL}</a></li>
        </ul>
      </div>
    </div>
    <div class="legal"><span>© <span data-year>2026</span> {NAME}</span><span>Proposition de maquette réalisée par HABEK</span></div>
  </div>
</footer>
<div class="action-bar">
  <a class="ab-call" href="tel:{TEL}">{IC["phone"]} Appeler</a>
  <a class="ab-wa" href="{WA_LINK}" target="_blank" rel="noopener">{IC["wa"]} WhatsApp</a>
</div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''

def cta_band(title="Un souci avec votre véhicule ?", text="Appelez le garage ou écrivez-nous sur WhatsApp : l'équipe vous répond pour savoir comment intervenir."):
    return f'''<section class="cta-band">
  <div class="wrap reveal">
    <h2>{title}</h2>
    <p>{text}</p>
    <div class="btn-row">
      <a class="btn btn-red" href="tel:{TEL}">{IC["phone"]} Appeler le garage</a>
      <a class="btn btn-wa" href="{WA_LINK}" target="_blank" rel="noopener">{IC["wa"]} Écrire sur WhatsApp</a>
    </div>
  </div>
</section>'''

# ------------------------------------------------------------------ ACCUEIL
SERVICES = [
 ("diag","Diagnostic auto","Identifier l'origine d'une panne ou d'un voyant avant d'intervenir, pour réparer juste.","diagnostic"),
 ("wrench","Mécanique générale","Moteur, freinage, direction, suspension : les réparations mécaniques de votre véhicule.","mecanique"),
 ("bolt","Électricité auto","Batterie, démarrage, éclairage, câblage : tout le circuit électrique de votre voiture.","electricite"),
 ("gauge","Tuning & performance","Personnalisez et optimisez votre véhicule avec des interventions soignées.","tuning"),
 ("car","Entretien toutes marques","Révisions et contrôles réguliers pour garder votre véhicule fiable, quelle que soit sa marque.","entretien"),
 ("tire","Pneus","Garage et vendeur de pneus : renseignez-vous sur les références disponibles pour votre véhicule.","pneus"),
]

def home():
    cards = "".join(f'''<a class="card hov reveal" href="services.html#{a}">
      <div class="ico">{IC[i]}</div><h3>{t}</h3><p>{d}</p><span class="more">En savoir plus {IC["arrow"]}</span></a>''' for i,t,d,a in SERVICES)
    ld = {
      "@context":"https://schema.org","@type":"AutoRepair","name":NAME,
      "image":"assets/img/facade.webp","telephone":TEL_FMT,"email":MAIL,
      "address":{"@type":"PostalAddress","streetAddress":"Avenue de la ZAD","addressLocality":"Ouagadougou","addressCountry":"BF"},
      "sameAs":[FB],
      "description":"Garage et vendeur de pneus à Ouagadougou : diagnostic, mécanique générale, électricité auto, tuning et entretien toutes marques."}
    head = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    body = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">Garage automobile · Ouagadougou</span>
      <h1>Votre véhicule entre de <em>bonnes mains.</em></h1>
      <p class="lead">Diagnostic, mécanique générale, électricité auto, tuning et entretien toutes marques. Un atelier moderne installé Avenue de la ZAD.</p>
      <div class="btn-row">
        <a class="btn btn-red" href="tel:{TEL}">{IC["phone"]} Appeler le garage</a>
        <a class="btn btn-wa" href="{WA_LINK}" target="_blank" rel="noopener">{IC["wa"]} WhatsApp</a>
      </div>
      <div class="facts">
        <div class="fact"><b>5</b><span>domaines d'expertise</span></div>
        <div class="fact"><b>Toutes</b><span>marques de véhicules</span></div>
        <div class="fact"><b>10 K</b><span>abonnés sur Facebook</span></div>
      </div>
    </div>
    <div class="hero-media">
      <img src="assets/img/facade.webp" srcset="assets/img/facade-sm.webp 700w, assets/img/facade.webp 1400w" sizes="(min-width:960px) 45vw, 100vw" width="1400" height="1866" alt="Entrée du garage SAO AUTO Services, Avenue de la ZAD à Ouagadougou" fetchpriority="high">
      <div class="chip">{IC["pin"]} Avenue de la ZAD, Ouagadougou</div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">Nos services</span>
      <h2>Tout ce dont votre véhicule a besoin</h2>
      <p>De la panne mystérieuse à l'entretien de routine, l'atelier prend en charge votre voiture de bout en bout.</p>
    </div>
    <div class="grid g3">{cards}</div>
  </div>
</section>

<section class="bg-ink">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow" style="color:var(--red-soft)">Pourquoi SAO AUTO</span>
      <h2>Un garage moderne, une équipe engagée</h2>
    </div>
    <div class="why">
      <div class="why-item reveal"><span class="num">01</span><div><h3>Un atelier équipé</h3><p>Ponts élévateurs et espace de travail dégagé pour intervenir sur les véhicules confiés à l'atelier.</p></div></div>
      <div class="why-item reveal"><span class="num">02</span><div><h3>Toutes marques</h3><p>L'entretien est proposé pour les véhicules de toutes les marques.</p></div></div>
      <div class="why-item reveal"><span class="num">03</span><div><h3>Une équipe reconnaissable</h3><p>Des techniciens en tenue SAO AUTO, à l'œuvre sous chaque véhicule.</p></div></div>
      <div class="why-item reveal"><span class="num">04</span><div><h3>Des conseils utiles</h3><p>Le garage partage régulièrement conseils d'entretien et sécurité routière avec sa communauté.</p></div></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">L'atelier en images</span>
      <h2>Du vrai travail, sous vos yeux</h2>
      <p>Des photos prises à l'atelier, avec l'équipe SAO AUTO.</p>
    </div>
    <div class="strip reveal">
      <a href="realisations.html"><img src="assets/img/inspection-roue-sm.webp" width="700" height="933" loading="lazy" alt="Technicien contrôlant une roue de véhicule"></a>
      <a href="realisations.html"><img src="assets/img/technicienne-sm.webp" width="525" height="700" loading="lazy" alt="Technicienne de l'atelier au travail"></a>
      <a href="realisations.html"><img src="assets/img/pont-elevateur-sm.webp" width="525" height="700" loading="lazy" alt="Véhicule sur pont élévateur"></a>
      <a href="realisations.html"><img src="assets/img/dessous-vehicule-sm.webp" width="525" height="700" loading="lazy" alt="Technicien intervenant sous un véhicule"></a>
    </div>
    <p style="margin-top:22px"><a class="btn btn-dark" href="realisations.html">Voir toutes les photos</a></p>
  </div>
</section>

<section class="bg-soft">
  <div class="wrap split">
    <img class="reveal" src="assets/img/conseils-pluie-sm.webp" srcset="assets/img/conseils-pluie-sm.webp 700w, assets/img/conseils-pluie.webp 1400w" sizes="(min-width:960px) 50vw, 100vw" width="1400" height="933" loading="lazy" alt="Affiche du garage : conseils aux automobilistes pendant la saison des pluies">
    <div class="reveal">
      <span class="eyebrow">Conseils</span>
      <h2>Saison des pluies : les bons réflexes</h2>
      <p>Essuie-glaces, pneus, freins, feux : quelques vérifications simples avant de prendre la route, et les bons gestes à adopter sous la pluie.</p>
      <a class="btn btn-red" href="conseils.html">Lire les conseils</a>
    </div>
  </div>
</section>

{cta_band()}
'''
    return page("index.html", f"{NAME} | Garage automobile à Ouagadougou",
      "Garage SAO AUTO Services à Ouagadougou : diagnostic, mécanique générale, électricité auto, tuning, entretien toutes marques et vente de pneus. Avenue de la ZAD.",
      body, head)

# ------------------------------------------------------------------ SERVICES
def services():
    def blk(anchor, icon, title, text, img=None, alt="", extra="", rev=False, svc_label=""):
        media = (f'<img src="assets/img/{img}-sm.webp" srcset="assets/img/{img}-sm.webp 700w, assets/img/{img}.webp 1400w" sizes="(min-width:960px) 45vw, 100vw" width="1400" height="1050" loading="lazy" alt="{alt}">'
                 if img else f'<div class="panel" role="img" aria-label="{title}">{IC[icon]}</div>')
        q = urllib.parse.quote(svc_label or title)
        return f'''<article class="svc{" rev" if rev else ""} reveal" id="{anchor}">
  {media}
  <div>
    <div class="ico">{IC[icon]}</div>
    <h2 style="font-size:clamp(1.8rem,5.5vw,2.6rem)">{title}</h2>
    {text}{extra}
    <div class="btn-row">
      <a class="btn btn-red" href="contact.html?service={q}#formulaire">Demander un devis</a>
      <a class="btn btn-dark" href="tel:{TEL}">{IC["phone"]} Appeler</a>
    </div>
  </div>
</article>'''
    tags = lambda l: '<ul class="tags">' + "".join(f"<li>{x}</li>" for x in l) + "</ul>"
    body = f'''
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Nos services</span>
  <h1>Diagnostic, mécanique, électricité, tuning</h1>
  <p>Cinq domaines d'expertise réunis dans un même atelier, et la vente de pneus. Choisissez votre besoin ou appelez-nous directement.</p>
</div></section>
<section style="padding-top:20px"><div class="wrap">
{blk("diagnostic","diag","Diagnostic auto",
  "<p>Avant de remplacer quoi que ce soit, on cherche la vraie cause. Un voyant allumé, un bruit inhabituel, une perte de puissance : le diagnostic permet de cibler l'intervention et d'éviter les réparations inutiles.</p>",
  "avant-vehicule","Véhicule en cours d'intervention à l'atelier SAO AUTO", svc_label="Diagnostic auto")}
{blk("mecanique","wrench","Mécanique générale",
  "<p>Réparation et remise en état mécanique de votre véhicule, du train avant aux organes de freinage et de direction.</p>",
  "suspension","Train avant et suspension d'un véhicule à l'atelier",
  tags(["Freinage · plaquettes","Direction · rotules","Suspension · amortisseurs","Silent blocs","Biellettes de barre stabilisatrice"]), rev=True, svc_label="Mécanique générale")}
{blk("electricite","bolt","Électricité auto",
  "<p>Un démarrage difficile, un éclairage capricieux, un équipement qui ne répond plus : l'atelier intervient sur le circuit électrique de votre véhicule.</p>",
  None,"", svc_label="Électricité auto")}
{blk("tuning","gauge","Tuning &amp; performance",
  "<p>Personnalisation et amélioration des performances : confiez votre véhicule à des mains soigneuses pour un résultat propre et fiable.</p>",
  None,"", rev=True, svc_label="Tuning et performance")}
{blk("entretien","car","Entretien toutes marques",
  "<p>Un entretien régulier est la meilleure assurance contre les pannes. L'atelier, équipé de ponts élévateurs, prend en charge les véhicules de toutes les marques.</p>",
  "pont-elevateur","Véhicule sur pont élévateur dans l'atelier", svc_label="Entretien")}
{blk("pneus","tire","Pneus",
  "<p>SAO AUTO Services est à la fois garage et vendeur de pneus. L'état et la pression de vos pneus comptent pour votre sécurité, surtout en saison des pluies : demandez conseil à l'équipe.</p>",
  "inspection-roue","Technicien contrôlant une roue et un pneu", rev=True, svc_label="Pneus")}
</div></section>
{cta_band("Besoin d'un renseignement ?","Décrivez-nous votre véhicule et votre besoin : l'équipe vous répond.")}
'''
    return page("services.html", f"Services | {NAME}", "Diagnostic auto, mécanique générale, électricité auto, tuning, entretien toutes marques et pneus : les services du garage SAO AUTO à Ouagadougou.", body)

# ------------------------------------------------------------------ RÉALISATIONS
GALLERY = [
 ("facade","L'entrée du garage, Avenue de la ZAD","atelier","Entrée du garage SAO AUTO Services",1400,1866),
 ("pont-elevateur","Un véhicule sur pont élévateur","atelier mecanique","Véhicule sur pont élévateur",1400,1866),
 ("equipe","L'équipe SAO AUTO","equipe","L'équipe du garage en tenue rouge, devant un véhicule sur pont",1400,933),
 ("inspection-roue","Contrôle d'une roue","mecanique","Technicien contrôlant une roue",1400,1866),
 ("technicienne","Une technicienne au travail","equipe mecanique","Technicienne de l'atelier démontant une pièce",1050,1400),
 ("suspension","Train avant et suspension","mecanique","Train avant et suspension d'un véhicule",1050,1400),
 ("dessous-vehicule","Intervention sous le véhicule","mecanique","Technicien intervenant sous un véhicule",1050,1400),
 ("avant-vehicule","Un véhicule à l'atelier","atelier","Véhicule capot ouvert à l'atelier",1050,1400),
 ("chantier","Un véhicule en cours de remise en état","atelier","Véhicule en cours de remise en état dans la cour de l'atelier",1400,1050),
 ("ceremonie","Un temps fort au garage","evenements","Invités réunis autour du gâteau au logo SAO AUTO",1400,933),
 ("ceremonie-2","Le gâteau est coupé","evenements","Invités coupant un gâteau lors d'une cérémonie au garage",1400,933),
 ("gateau","Un gâteau aux couleurs du garage","evenements","Gâteau décoré du logo SAO AUTO Services",1400,788),
]
def realisations():
    figs = "".join(f'''<figure data-cat="{c}" data-full="assets/img/{i}.webp"><img src="assets/img/{i}-sm.webp" width="{w//2}" height="{h//2}" loading="lazy" alt="{a}"><figcaption>{t}</figcaption></figure>''' for i,t,c,a,w,h in GALLERY)
    body = f'''
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Réalisations</span>
  <h1>L'atelier en images</h1>
  <p>Des photos prises au garage SAO AUTO : l'équipe, l'atelier et les véhicules en cours d'intervention.</p>
</div></section>
<section style="padding-top:30px"><div class="wrap">
  <div class="filters" role="group" aria-label="Filtrer les photos">
    <button type="button" aria-pressed="true" data-filter="all">Tout</button>
    <button type="button" aria-pressed="false" data-filter="atelier">Atelier</button>
    <button type="button" aria-pressed="false" data-filter="mecanique">Mécanique</button>
    <button type="button" aria-pressed="false" data-filter="equipe">Équipe</button>
    <button type="button" aria-pressed="false" data-filter="evenements">Événements</button>
  </div>
  <div class="gallery" id="gallery">{figs}</div>
  <div class="card" style="margin-top:30px;display:grid;gap:12px;justify-items:start">
    <h3 style="margin:0">Plus de photos et de vidéos</h3>
    <p>Retrouvez les publications, vidéos et actualités du garage sur sa page Facebook.</p>
    <a class="btn btn-dark" href="{FB}" target="_blank" rel="noopener">{IC["fb"]} Voir la page Facebook</a>
  </div>
</div></section>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Visionneuse de photos">
  <button class="lb-btn lb-close" aria-label="Fermer">×</button>
  <button class="lb-btn lb-prev" aria-label="Photo précédente">‹</button>
  <img alt="" id="lb-img"><p id="lb-cap"></p>
  <button class="lb-btn lb-next" aria-label="Photo suivante">›</button>
</div>
{cta_band("Votre véhicule est le prochain ?","Passez au garage ou contactez l'équipe pour décrire votre besoin.")}
'''
    return page("realisations.html", f"Réalisations | {NAME}", "Galerie photos du garage SAO AUTO Services à Ouagadougou : l'équipe, l'atelier et les véhicules en intervention.", body)

# ------------------------------------------------------------------ CONSEILS
def conseils():
    def li(items): return '<ul class="tick">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
    body = f'''
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Conseils</span>
  <h1>Votre sécurité, notre priorité</h1>
  <p>Des gestes simples d'entretien et de conduite, partagés par l'équipe du garage.</p>
</div></section>
<section><div class="wrap">
  <div class="split">
    <img class="reveal" src="assets/img/conseils-pluie-sm.webp" srcset="assets/img/conseils-pluie-sm.webp 700w, assets/img/conseils-pluie.webp 1400w" sizes="(min-width:960px) 50vw, 100vw" width="1400" height="933" alt="Affiche du garage SAO AUTO : conseils pour les propriétaires de véhicules pendant la saison pluvieuse">
    <div class="reveal">
      <span class="eyebrow">Saison des pluies</span>
      <h2>Conseils pour les propriétaires de véhicules</h2>
      <p>La pluie augmente les risques sur la route. Quelques gestes simples peuvent vous éviter bien des soucis.</p>
    </div>
  </div>
  <div class="tips" style="margin-top:36px">
    <div class="tip-box reveal"><h3><span>Avant</span> de prendre la route, vérifiez</h3>
      {li(["<b>Essuie-glaces :</b> leur état","<b>Pneus :</b> pression et sculptures visibles","<b>Freins</b>","<b>Phares et feux</b>"])}
      <p style="color:var(--muted);margin:0">Des pneus en bon état réduisent le risque d'aquaplanage. Nettoyez le pare-brise et assurez-vous que les feux fonctionnent correctement pour améliorer votre visibilité et être mieux vu.</p></div>
    <div class="tip-box reveal"><h3><span>Pendant</span> la pluie</h3>
      {li(["<b>Réduisez</b> votre vitesse","<b>Augmentez considérablement</b> votre distance de sécurité","<b>Évitez les freinages</b> ou changements de direction brusques","Si la visibilité devient trop faible, <b>arrêtez-vous dans un endroit sûr</b>, hors de la chaussée si possible, et allumez vos feux de détresse"])}</div>
  </div>
  <p class="quote reveal">Sous la pluie, mieux vaut arriver quelques minutes plus tard que prendre un risque inutile.</p>
  <div class="card reveal" style="display:grid;gap:12px;justify-items:start">
    <h3 style="margin:0">Un doute sur l'état de vos freins ou de vos pneus ?</h3>
    <p>Faites-les vérifier par l'équipe avant les grosses pluies.</p>
    <div class="btn-row"><a class="btn btn-red" href="tel:{TEL}">{IC["phone"]} Appeler le garage</a><a class="btn btn-dark" href="contact.html#formulaire">Poser une question</a></div>
  </div>
  <p style="margin-top:24px;color:var(--muted)">Le garage publie régulièrement d'autres conseils et des quiz auto sur sa <a href="{FB}" target="_blank" rel="noopener" style="color:var(--red);font-weight:700">page Facebook</a>.</p>
</div></section>
'''
    return page("conseils.html", f"Conseils auto | {NAME}", "Conseils d'entretien et de sécurité routière du garage SAO AUTO Services : bons réflexes avant et pendant la saison des pluies.", body, og_img="assets/img/conseils-pluie.webp")

# ------------------------------------------------------------------ À PROPOS
def apropos():
    body = f'''
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">À propos</span>
  <h1>Un garage moderne au cœur de Ouagadougou</h1>
  <p>Garage et vendeur de pneus installé Avenue de la ZAD, SAO AUTO Services réunit diagnostic, maintenance et réparation.</p>
</div></section>
<section><div class="wrap split">
  <img class="reveal" src="assets/img/equipe-sm.webp" srcset="assets/img/equipe-sm.webp 700w, assets/img/equipe.webp 1400w" sizes="(min-width:960px) 50vw, 100vw" width="1400" height="933" alt="L'équipe du garage SAO AUTO en tenue rouge, devant un véhicule sur pont élévateur">
  <div class="reveal">
    <span class="eyebrow">Qui sommes-nous</span>
    <h2>Une équipe, un atelier, une promesse</h2>
    <p>Garage SAO AUTO Services s'adresse aux automobilistes de Ouagadougou : ils y trouvent un atelier équipé pour le diagnostic, la mécanique générale, l'électricité auto, le tuning et l'entretien de toutes les marques.</p>
    <p>La promesse affichée par le garage tient en une phrase : <b>« Votre véhicule entre de bonnes mains ! »</b></p>
    <a class="btn btn-red" href="contact.html">Nous contacter</a>
  </div>
</div></section>

<section class="bg-soft"><div class="wrap">
  <div class="sec-head reveal"><span class="eyebrow">Notre approche</span><h2>100 % moderne</h2>
  <p>Trois temps forts pour chaque véhicule confié à l'atelier.</p></div>
  <div class="grid g3">
    <div class="card reveal"><div class="ico">{IC["diag"]}</div><h3>Diagnostic</h3><p>Comprendre précisément le problème avant d'intervenir.</p></div>
    <div class="card reveal"><div class="ico">{IC["car"]}</div><h3>Maintenance</h3><p>Entretenir régulièrement pour prévenir les pannes.</p></div>
    <div class="card reveal"><div class="ico">{IC["wrench"]}</div><h3>Réparation</h3><p>Remettre votre véhicule en état de rouler en confiance.</p></div>
  </div>
</div></section>

<section><div class="wrap split rev">
  <img class="reveal" src="assets/img/technicienne-sm.webp" srcset="assets/img/technicienne-sm.webp 525w, assets/img/technicienne.webp 1050w" sizes="(min-width:960px) 40vw, 100vw" width="1050" height="1400" loading="lazy" alt="Technicienne de l'atelier SAO AUTO au travail" style="max-height:620px;object-fit:cover">
  <div class="reveal">
    <span class="eyebrow">Ce qui nous guide</span>
    <h2>Sécurité, confiance, modernité</h2>
    <ul class="tick">
      <li><b>La sécurité d'abord.</b> « Votre sécurité, notre priorité » : le garage le rappelle à ses clients dans ses conseils.</li>
      <li><b>La confiance.</b> Une équipe visible, en tenue, qui travaille sous vos yeux.</li>
      <li><b>La modernité.</b> Un atelier équipé et une approche « 100 % moderne » du diagnostic à la réparation.</li>
    </ul>
  </div>
</div></section>

<section class="bg-ink"><div class="wrap">
  <div class="sec-head reveal"><span class="eyebrow" style="color:var(--red-soft)">Une communauté</span><h2>Plus de 10 000 abonnés</h2>
  <p style="color:#b9c1de">Le garage anime sa page Facebook avec des conseils, des quiz auto et des nouvelles de l'atelier. Une communauté d'automobilistes qui lui fait confiance au quotidien.</p></div>
  <div class="strip">
    <a href="realisations.html"><img src="assets/img/ceremonie-sm.webp" loading="lazy" width="350" height="233" alt="Invités réunis autour du gâteau au logo SAO AUTO" style="aspect-ratio:3/4"></a>
    <a href="realisations.html"><img src="assets/img/gateau-sm.webp" loading="lazy" width="350" height="197" alt="Gâteau décoré du logo SAO AUTO Services" style="aspect-ratio:3/4"></a>
    <a href="realisations.html"><img src="assets/img/ceremonie-2-sm.webp" loading="lazy" width="350" height="233" alt="Cérémonie au garage" style="aspect-ratio:3/4"></a>
    <a href="realisations.html"><img src="assets/img/facade-sm.webp" loading="lazy" width="350" height="466" alt="Entrée du garage" style="aspect-ratio:3/4"></a>
  </div>
  <p style="margin-top:22px"><a class="btn btn-line" href="{FB}" target="_blank" rel="noopener">{IC["fb"]} Suivre sur Facebook</a></p>
</div></section>
{cta_band()}
'''
    return page("a-propos.html", f"À propos | {NAME}", "Garage et vendeur de pneus à Ouagadougou, SAO AUTO Services réunit diagnostic, maintenance et réparation. Découvrez l'équipe et l'atelier.", body, og_img="assets/img/equipe.webp")

# ------------------------------------------------------------------ CONTACT
def contact():
    opts = "".join(f'<option>{o}</option>' for o in ["Diagnostic auto","Mécanique générale","Électricité auto","Tuning et performance","Entretien","Pneus","Autre demande"])
    body = f'''
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Contact</span>
  <h1>Parlons de votre véhicule</h1>
  <p>Appelez le garage, écrivez-nous sur WhatsApp ou passez nous voir Avenue de la ZAD.</p>
</div></section>
<section><div class="wrap contact-layout">
  <div>
    <div class="contact-grid">
      <a class="c-card" href="tel:{TEL}"><div class="ico">{IC["phone"]}</div><div><small>Téléphone</small><b>{TEL_FMT}</b></div></a>
      <a class="c-card" href="{WA_LINK}" target="_blank" rel="noopener"><div class="ico" style="background:var(--wa)">{IC["wa"]}</div><div><small>WhatsApp</small><b>{WA_FMT}</b></div></a>
      <a class="c-card" href="mailto:{MAIL}"><div class="ico">{IC["mail"]}</div><div><small>E-mail</small><b>{MAIL}</b></div></a>
      <a class="c-card" href="{FB}" target="_blank" rel="noopener"><div class="ico">{IC["fb"]}</div><div><small>Facebook</small><b>Garage SAO AUTO Services</b></div></a>
    </div>
    <div class="c-card" style="margin-top:16px"><div class="ico">{IC["pin"]}</div><div><small>Adresse</small><b>Avenue de la ZAD<br>Ouagadougou, Burkina Faso</b>
      <a class="btn btn-dark" style="margin-top:12px;min-height:44px" href="{MAPS}" target="_blank" rel="noopener">Voir l'itinéraire</a></div></div>
    <p style="margin-top:16px;color:var(--muted)">Pour connaître les horaires d'ouverture ou vérifier la disponibilité de l'atelier, appelez-nous avant de vous déplacer.</p>
  </div>
  <form class="quote-form" id="formulaire" novalidate>
    <h2 style="font-size:1.9rem">Demande de renseignement</h2>
    <p style="color:var(--muted)">Décrivez votre besoin : votre message s'ouvre dans WhatsApp, prêt à être envoyé au garage.</p>
    <div class="field"><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required><div class="err">Indiquez votre nom.</div></div>
    <div class="field"><label for="f-tel">Votre téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required><div class="err">Indiquez un numéro pour vous rappeler.</div></div>
    <div class="field"><label for="f-service">Service souhaité</label><select id="f-service" name="service">{opts}</select></div>
    <div class="field"><label for="f-veh">Votre véhicule (marque, modèle)</label><input id="f-veh" name="veh" placeholder="Ex. : Toyota Hilux"></div>
    <div class="field"><label for="f-msg">Votre message</label><textarea id="f-msg" name="msg" placeholder="Décrivez le problème ou votre demande"></textarea></div>
    <button class="btn btn-wa" type="submit" style="width:100%">{IC["wa"]} Envoyer sur WhatsApp</button>
    <p class="form-note">Aucune donnée n'est conservée sur ce site : le message est simplement préparé dans votre application WhatsApp.</p>
  </form>
</div></section>
'''
    return page("contact.html", f"Contact | {NAME}", "Contactez le garage SAO AUTO Services à Ouagadougou : téléphone, WhatsApp, e-mail et adresse Avenue de la ZAD.", body)

if __name__ == "__main__":
    pages = {"index.html":home(),"services.html":services(),"realisations.html":realisations(),
             "conseils.html":conseils(),"a-propos.html":apropos(),"contact.html":contact()}
    for f,h in pages.items():
        with open(os.path.join(OUT,f),"w",encoding="utf-8",newline="\n") as fh: fh.write(h)
    print("OK", ", ".join(pages))
