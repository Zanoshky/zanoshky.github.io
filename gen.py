import json,html
P="https://play.google.com/store/apps/details?id=com.zanoshky."
A=[
("Chess Pass","chess-pass-app","chesspass","An offline chess opening and trap trainer for club players, with a plain reason for every move.","Free, with an optional one time Pro (2.49 EUR)."),
("Alpen Pass","alpen-pass-app","alpenpass","Practice for the Austrian citizenship test, with study chapters, word cards and practice questions.","Free study chapters, with an optional one time Pro (9.99 EUR)."),
("Helm Pass","helm-pass-app","helmpass","A study app for the Croatian boat licence B exam, with oral questions, chart tasks and knots.","Study pages free, with a one time Pro (9.99 EUR)."),
("First Flow","first-flow-app","firstflow","Gentle beginner yoga with 20 poses, a breath ring, soft singing bowls and a warm voice.","Free, with a one time Pro."),
("Hush Hour","hush-hour-app","hushhour","A white noise and sleep sound app with real recordings, a sleep timer with fade and no ads.","Free, with an optional one time Pro."),
("Netglow","netglow-app","netglow","A Wi-Fi scanner that shows who is on your network and runs a camera check.","Free scans, with a one time Pro (4.99 EUR)."),
("Firewall","firewall-app","firewall","A firewall for Android that needs no root, with tracker blocking, DNS over HTTPS and a log of every lookup.","Free, with optional Pro and Insider purchases."),
("Tuneglow","tuneglow-app","tuneglow","An equalizer that finds the app that plays and sets film, music, podcast or game sound by itself.","Free, with an optional one time Pro and Insider."),
("Pingglow","pingglow-app","pingglow","Gives each kind of notification its own sound and vibration. Adverts wait in one list until the evening.","Free, with an optional one time Pro."),
("Anon Web","anonymous-atlas-app","anonymousatlas","A private web browser that blocks ads and trackers and makes your phone harder to recognize.","Free, with an optional Pro."),
("Fileglow","fileglow-app","fileglow","A private file manager for phones and tablets with no ads, no account and no tracking.","Free, with an optional Pro for the power tools."),
("Bloat Ban","bloat-ban-app","bloatban","Removes the apps that came with your phone, with no root, and tells you if they come back.","Free, with a one time Pro."),
("Pure Peek","pure-peek-app","purepeek","An offline file viewer that opens photos, PDF, CSV, Excel, code, archives and more.","Free to view every file, with Pro for the tools."),
("Neat Nest","neat-nest-app","neatnest","A JSON viewer, formatter and text editor.","Free to open and edit, with Pro as one payment."),
("Phosphor","phosphor-launcher","phosphor","A home screen drawn as a glowing retro terminal, with a pixel clock, weather and system gauges.","Free, with an optional one time Pro and Insider."),
("Hyprtile","hyprtile-launcher","hyprtile","A launcher that turns your home screen into a tiling Linux desktop, with 40 themes.","Free, with an optional one time Pro and Insider."),
("Keyglow","keyglow-keyboard","keyglow","A keyboard with glowing RGB keys that follows your Phosphor or Hyprtile theme.","Free, with an optional one time Pro."),
("Steward","steward-app","steward","A flight tracker that keeps your gate and times live on the lock screen.","Subscription or flight packs, 3 days free."),
("Skellybon Run: Skeleton Runner","skellybon-app","runskellybonrun","A spooky endless runner: jump, slide, dodge and collect candy with one hand.","Free, no ads."),
("Bookglow","bookglow-app","bookglow","Reads your books, feeds and podcasts, or reads them aloud, with no account, no ads and no tracking.","Free, with an optional Insider plan."),
("Pawn Parlor","pawn-parlor-app","pawnparlor","Board and card games in one app, with no ads, no coins and no energy bars.","Free against bots, online play needs a subscription."),
]
IOS={"helmpass":"https://apps.apple.com/app/helm-pass/id6836533922","alpenpass":"https://apps.apple.com/app/id6847225519","bookglow":"https://apps.apple.com/app/id6847988377"}
e=html.escape
rows="".join(f'''      <li class="app"><h2>{e(n)}</h2><p>{e(d)} {e(pr)} For Android 10 and up{' and iPhone' if pk in IOS else ''}.</p><p class="links"><a href="https://zanoshky.github.io/{r}/">User guide</a> <a href="{P}{pk}">Get it on Google Play</a>{(' <a href="'+IOS[pk]+'">Download on the App Store</a>') if pk in IOS else ''}</p></li>\n''' for n,r,pk,d,pr in A)
ld=[{"@type":"ListItem","position":i+1,"item":{"@type":"SoftwareApplication","name":n,"operatingSystem":"Android 10 or later"+(", iOS" if pk in IOS else ""),"url":P+pk,**({"sameAs":IOS[pk]} if pk in IOS else {})}} for i,(n,r,pk,d,pr) in enumerate(A)]
person={"@context":"https://schema.org","@type":"Person","name":"Marko Zanoški","url":"https://zanoski.com","sameAs":["https://play.google.com/store/apps/dev?id=8065999948257751477"]}
T="Android apps by Marko Zanoški"
D="Android apps by Marko Zanoški, an independent developer in Croatia. One line, the price model and the guide for each app on Google Play."
page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T}</title>
<meta name="description" content="{D}">
<link rel="canonical" href="https://zanoshky.github.io/">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{D}">
<meta property="og:url" content="https://zanoshky.github.io/">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="preload" href="fonts/JetBrainsMono-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<style>.apps{{list-style:none;padding:0;margin:24px 0;display:grid;gap:16px}}.app{{border:1px solid var(--border);border-radius:var(--zs-r-plate);padding:4px 20px 16px}}.app h2{{margin:16px 0 8px}}.app p{{margin:6px 0}}.links a{{display:inline-flex;align-items:center;min-height:48px;margin-right:20px}}</style>
<script type="application/ld+json">
{json.dumps(person,indent=2,ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps({"@context":"https://schema.org","@type":"ItemList","name":T,"itemListElement":ld},indent=2,ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><span>Marko Zanoški</span></a>
    <a class="key" href="https://play.google.com/store/apps/dev?id=8065999948257751477">Google Play</a>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
    <p class="kicker">Guides</p>
    <h1>{T}</h1>
    <p class="lede">Marko Zanoški is an independent developer in Croatia who makes Android apps. Each app below has a user guide and a Google Play page. See also <a href="https://zanoski.com">zanoski.com</a> and the <a href="https://play.google.com/store/apps/dev?id=8065999948257751477">developer page on Google Play</a>.</p>
    <ul class="apps">
{rows}    </ul>
  </div>
</main>
<footer>
  <div class="wrap">
    <span>By <a href="https://zanoski.com">Marko Zanoški</a></span>
  </div>
</footer>
</body>
</html>
'''
open("index.html","w").write(page)
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>https://zanoshky.github.io/</loc></url>\n</urlset>\n')
import urllib.request
sm=["https://zanoshky.github.io/sitemap.xml"]
for n,r,*_ in A:
    u=f"https://zanoshky.github.io/{r}/sitemap.xml"
    try:
        if urllib.request.urlopen(u).status==200: sm.append(u)
    except Exception: pass
open("robots.txt","w").write("User-agent: *\nAllow: /\n\n"+"".join(f"Sitemap: {s}\n" for s in sm))
print(sm)
