"""Builds the project's web page (GitHub Pages, served from docs/).

    python web/build.py

Writes docs/index.html (Spanish), docs/en/index.html (English) and docs/sitemap.xml.
Both pages share this one layout; edit the texts in T and run it again.
"""
import json
import pathlib

BASE = "https://fvalladaresg1975.github.io/navi-moto/"
APP = "https://github.com/fvalladaresg1975/navi-moto"
FW = "https://github.com/fvalladaresg1975/navi-moto-firmware"
DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"

T = {
    "es": {
        "url": BASE, "up": "", "other": ("English", "en/"),
        "title": "Navi Moto: navegador para moto con ESP32-S3 y Android",
        "desc": "Navegador para moto gratuito y de código abierto: una pantalla redonda Waveshare "
                "ESP32-S3 AMOLED en el manillar, conectada por Bluetooth a tu celular Android.",
        "h1": "Navegador para moto en una pantalla redonda",
        "lead": "Navi Moto muestra en el manillar el próximo giro, tu velocidad y el límite de la vía. "
                "Usa una placa Waveshare ESP32-S3 AMOLED de 1,75 pulgadas y tu celular Android. "
                "Es gratis y de código abierto.",
        "get": "Descargar la app", "fw": "Firmware de la placa", "manual": "Manual de uso",
        "hero_alt": "Navi Moto en modo ruta: giro a la izquierda en 150 metros, 36 km/h, límite 50",
        "modes_h": "Navega con la app que ya usas",
        "modes": [
            ("navegacion-ruta", "Modo ruta", "Comparte un destino desde Google Maps o CoMaps. La app calcula la "
             "ruta para moto y la placa dibuja el camino con las calles alrededor."),
            ("navegacion-flecha", "Google Maps", "Inicia la navegación como siempre. La placa muestra la flecha y "
             "la indicación escrita, con tu velocidad y el límite."),
            ("navegacion-ruta", "CoMaps", "La ruta que calculó CoMaps aparece dibujada en la placa, igual que en el "
             "modo ruta, y se actualiza cuando CoMaps la recalcula."),
        ],
        "crash_h": "Avisa si te caes",
        "crash": "Si la placa detecta un golpe fuerte y la moto tumbada, cuenta 30 segundos. Si nadie toca "
                 "«Estoy bien», el celular envía un SMS con tu ubicación a tus contactos de emergencia. "
                 "Es opcional y se activa en la app.",
        "crash_note": "Es una ayuda hecha por aficionados. Puede fallar y no reemplaza a los servicios de emergencia.",
        "crash_alt": "Cuenta regresiva de posible caída con el botón Estoy bien",
        "trip_h": "Guarda la imagen de cada viaje",
        "trip": "Al terminar, la app dibuja tu recorrido sobre las calles, con distancia, tiempo en movimiento y "
                "velocidades. Puedes compartirla o guardarla en la galería.",
        "trip_alt": "Imagen de un viaje de prueba: 8,7 km en 12 minutos por Santiago",
        "trip_note": "Viaje de prueba por calles públicas de Santiago.",
        "faces_h": "Cuando no navegas, es un reloj para moto",
        "faces": [("esfera-tablero", "Tablero"), ("esfera-clima-ruta", "Clima de ruta"),
                  ("esfera-pixel-moto", "Pixel Moto"), ("esfera-copiloto", "Copiloto")],
        "faces_p": "También muestra notificaciones y llamadas, controla la música y acepta una foto tuya como fondo.",
        "face_alt": "Esfera {} de Navi Moto",
        "how_h": "Qué necesitas y cómo empezar",
        "how": [
            ("Consigue la placa", "Waveshare ESP32-S3-Touch-AMOLED-1.75 o 1.75C. Son distintas: cada una usa su propio archivo de firmware."),
            ("Graba el firmware", f'Descarga el ZIP USB de tu placa desde la <a href="{FW}/releases/latest">última versión del firmware</a>. Las instrucciones vienen dentro.'),
            ("Instala la app", f'Descarga el APK desde la <a href="{APP}/releases/latest">última versión de la app</a>. Necesita Android 8.0 o superior.'),
            ("Conecta", "Enciende la placa, abre la app, habilita el acceso a notificaciones y toca «Conectar con el navegador»."),
        ],
        "lang_note": "",
        "open_h": "Sin cuentas ni servidores propios",
        "open": "La app consulta servicios públicos para las rutas, las calles y el clima. Tus viajes quedan en el "
                "celular hasta que tú los compartas.",
        "lic": "El código de la app y del firmware tiene licencia MIT.",
        "code_app": "Código de la app", "code_fw": "Código del firmware",
        "foot": "Proyecto personal, sin relación con Waveshare, Google, CoMaps ni Chronos. El firmware se basa en "
                '<a href="https://github.com/fbiego/esp32-c3-mini">esp32-c3-mini</a> de Felix Biego. '
                'Mapas © colaboradores de <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>.',
    },
    "en": {
        "url": BASE + "en/", "up": "../", "other": ("Español", "../"),
        "title": "Navi Moto: ESP32-S3 motorcycle navigation display",
        "desc": "Free, open source motorcycle navigation display: a round Waveshare ESP32-S3 AMOLED screen on "
                "the handlebar, connected to your Android phone over Bluetooth.",
        "h1": "Motorcycle navigation on a round display",
        "lead": "Navi Moto shows your next turn, speed and the speed limit on the handlebar. It uses a 1.75-inch "
                "Waveshare ESP32-S3 AMOLED board and your Android phone. It is free and open source.",
        "get": "Download the app", "fw": "Board firmware", "manual": "Manual (Spanish)",
        "hero_alt": "Navi Moto route mode: left turn in 150 metres, 36 km/h, limit 50",
        "modes_h": "Navigate with the app you already use",
        "modes": [
            ("navegacion-ruta", "Route mode", "Share a destination from Google Maps or CoMaps. The app works out a "
             "motorcycle route and the board draws the road with the streets around it."),
            ("navegacion-flecha", "Google Maps", "Start navigating as usual. The board shows the arrow and the "
             "written instruction, with your speed and the limit."),
            ("navegacion-ruta", "CoMaps", "The route CoMaps worked out is drawn on the board, as in route mode, and "
             "updates when CoMaps recalculates it."),
        ],
        "crash_h": "It calls for help if you crash",
        "crash": "If the board detects a hard hit and the bike on its side, it counts down 30 seconds. If nobody "
                 "taps “Estoy bien” (I’m OK), the phone texts your location to your emergency contacts. It is "
                 "optional and you turn it on in the app.",
        "crash_note": "This is a hobby project. It can fail and does not replace emergency services.",
        "crash_alt": "Possible crash countdown with the I'm OK button",
        "trip_h": "It saves a picture of every ride",
        "trip": "When you finish, the app draws your track over the streets, with distance, moving time and speeds. "
                "You can share it or save it to your gallery.",
        "trip_alt": "Picture of a test ride: 8.7 km in 12 minutes across Santiago",
        "trip_note": "Test ride on public streets in Santiago, Chile.",
        "faces_h": "When you are not navigating, it is a rider’s clock",
        "faces": [("esfera-tablero", "Dashboard"), ("esfera-clima-ruta", "Ride weather"),
                  ("esfera-pixel-moto", "Pixel Moto"), ("esfera-copiloto", "Co-pilot")],
        "faces_p": "It also shows notifications and calls, controls your music and takes one of your photos as a background.",
        "face_alt": "Navi Moto {} watch face",
        "how_h": "What you need and how to start",
        "how": [
            ("Get the board", "Waveshare ESP32-S3-Touch-AMOLED-1.75 or 1.75C. They are different: each one has its own firmware file."),
            ("Flash the firmware", f'Download the USB ZIP for your board from the <a href="{FW}/releases/latest">latest firmware release</a>. Instructions (in Spanish) are inside.'),
            ("Install the app", f'Download the APK from the <a href="{APP}/releases/latest">latest app release</a>. It needs Android 8.0 or later.'),
            ("Connect", "Turn the board on, open the app, allow notification access and tap “Conectar con el navegador”."),
        ],
        "lang_note": "The app, the board, the voice directions and the manual are in Spanish for now.",
        "open_h": "No accounts, no servers of its own",
        "open": "The app uses public services for routes, streets and weather. Your rides stay on the phone until "
                "you share them.",
        "lic": "The app and firmware code is under the MIT licence.",
        "code_app": "App source code", "code_fw": "Firmware source code",
        "foot": "Personal project, not affiliated with Waveshare, Google, CoMaps or Chronos. The firmware is based on "
                '<a href="https://github.com/fbiego/esp32-c3-mini">esp32-c3-mini</a> by Felix Biego. '
                'Maps © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors.',
    },
}

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#0c1420);--ink:light-dark(#111a26,#eef3f9);
--soft:light-dark(#4a5666,#a9b6c6);--line:light-dark(#d5dce5,#2a3a4e);--link:light-dark(#0f4fb0,#8dbbff);
--sign:#1453b5;--deep:#0c3576;--red:#b00020}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Overpass,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{line-height:1.08;margin:0;text-wrap:balance}
h1{font-size:clamp(36px,5.2vw,58px);font-weight:800}
h2{font-size:clamp(29px,3.6vw,42px);font-weight:800}
h3{font-size:22px;font-weight:800}
p{margin:0;max-width:62ch}a{color:var(--link);text-underline-offset:3px}
img{max-width:100%;height:auto;display:block}
:focus-visible{outline:3px solid #ffb52e;outline-offset:3px}
.in{max-width:1180px;margin:auto}
.band{padding:clamp(48px,7vw,92px) max(5vw,18px)}
.sign{background:var(--sign);color:#fff}.sign a{color:#fff}
.hero{padding-top:20px;padding-bottom:clamp(48px,6vw,80px);overflow:hidden}
nav{display:flex;justify-content:space-between;align-items:center;gap:16px;font-weight:700}
nav b{white-space:nowrap;font-size:21px;font-weight:800}nav div{display:flex;gap:8px 22px;flex-wrap:wrap;justify-content:flex-end}
nav a{display:inline-flex;align-items:center;min-height:44px}
.top{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(28px,5vw,72px);align-items:center;margin-top:clamp(20px,4vw,48px)}
.top p{font-size:20px;margin:22px 0 30px;max-width:46ch}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;min-height:52px;padding:6px 24px;border-radius:8px;border:2px solid #fff;font-weight:800;text-decoration:none}
.sign .btn.main{background:#fff;color:var(--deep)}
.mount{position:relative;display:grid;place-items:center}
.mount::before{content:"";position:absolute;left:-3%;right:-60vw;top:60%;height:clamp(34px,5vw,56px);border-radius:14px 0 0 14px;background:linear-gradient(#5c6672,#1a1f26 45%,#0a0d11)}
.dev{position:relative;width:min(100%,430px);aspect-ratio:1;border-radius:50%;padding:4.4%;background:linear-gradient(150deg,#59636f,#14181d 38%,#05070a);box-shadow:0 26px 0 -6px #0a2b61}
.dev img,.round{border-radius:50%;background:#000;width:100%}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,4vw,56px);margin-top:44px}
.three h3{margin:22px 0 8px}.three .round{max-width:270px}.soft{color:var(--soft)}
.red{background:var(--red);color:#fff}
.two{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(28px,6vw,88px);align-items:center}
.two p{margin-top:20px;font-size:19px}.two p.small,.small{font-size:16px}
.two .dev{max-width:400px;justify-self:center;box-shadow:0 22px 0 -6px #78000f}
.trip{max-width:400px;justify-self:center;border-radius:20px;width:100%}
.faces{background:#000;color:#fff}.faces p{margin-top:28px;font-size:19px;color:#c9d3df}
.four{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(16px,2.6vw,36px);margin-top:40px}
figure{margin:0;text-align:center}figcaption{margin-top:12px;font-weight:700}
ol{list-style:none;counter-reset:s;padding:0;margin:36px 0 0;border-top:2px solid var(--ink)}
li{counter-increment:s;display:grid;grid-template-columns:52px minmax(0,.7fr) minmax(0,1.3fr);gap:6px 20px;padding:20px 0;border-bottom:1px solid var(--line);align-items:baseline}
li::before{content:counter(s);font-weight:800;font-size:30px;line-height:1;color:var(--link)}
.sign .btns{margin-top:30px}.sign p{font-size:19px;margin-top:18px}
.sign .top p{font-size:20px;margin:22px 0 30px}
footer{padding:28px max(5vw,18px) 44px;font-size:15px;color:var(--soft)}footer p{max-width:90ch}
@media(max-width:760px){.top,.two,.three{grid-template-columns:minmax(0,1fr)}.four{grid-template-columns:repeat(2,minmax(0,1fr))}
.mount::before{left:-60vw;border-radius:0}.dev{width:min(84%,360px)}.three article{display:grid;grid-template-columns:116px minmax(0,1fr);gap:0 18px;align-items:start}.three h3{margin:4px 0 6px}
li{grid-template-columns:38px minmax(0,1fr)}li p{grid-column:2}}
"""


def page(lang):
    t = T[lang]
    up = t["up"]
    img = up + "images/"
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Navi Moto",
          "description": t["desc"], "url": t["url"], "image": BASE + "images/portada.png",
          "applicationCategory": "TravelApplication", "operatingSystem": "Android 8.0+",
          "downloadUrl": APP + "/releases/latest", "license": APP + "/blob/main/LICENSE",
          "isAccessibleForFree": True, "inLanguage": "es",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    modes = "".join(
        f'<article><img class="round" src="{img}placa/{i}.png" width="466" height="466" alt="" loading="lazy">'
        f"<div><h3>{h}</h3><p>{p}</p></div></article>" for i, h, p in t["modes"])
    faces = "".join(
        f'<figure><img class="round" src="{img}placa/{i}.png" width="466" height="466" '
        f'alt="{t["face_alt"].format(n)}" loading="lazy"><figcaption>{n}</figcaption></figure>' for i, n in t["faces"])
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["how"])
    note = f'<p style="margin-top:24px"><strong>{t["lang_note"]}</strong></p>' if t["lang_note"] else ""
    name, href = t["other"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="google-site-verification" content="mPYSep4czOz0VztEqrYL1deMyVRg97bNcfcMFxm_UIY">
<link rel="canonical" href="{t["url"]}">
<link rel="alternate" hreflang="es" href="{BASE}">
<link rel="alternate" hreflang="en" href="{BASE}en/">
<link rel="alternate" hreflang="x-default" href="{BASE}en/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Navi Moto">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:url" content="{t["url"]}">
<meta property="og:image" content="{BASE}images/portada.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{img}placa/navegacion-ruta.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;700;800&display=swap">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="band sign hero"><div class="in">
<nav><b>Navi Moto</b><div><a href="{APP}/blob/main/MANUAL.md">{t["manual"]}</a><a href="{APP}">GitHub</a><a href="{href}" hreflang="{'en' if lang == 'es' else 'es'}">{name}</a></div></nav>
<div class="top"><div><h1>{t["h1"]}</h1><p>{t["lead"]}</p>
<div class="btns"><a class="btn main" href="{APP}/releases/latest">{t["get"]}</a><a class="btn" href="{FW}/releases/latest">{t["fw"]}</a></div></div>
<div class="mount"><div class="dev"><img src="{img}placa/navegacion-ruta.png" width="466" height="466" alt="{t["hero_alt"]}"></div></div></div>
</div></header>
<main>
<section class="band"><div class="in"><h2>{t["modes_h"]}</h2><div class="three">{modes}</div></div></section>
<section class="band red"><div class="in two"><div><h2>{t["crash_h"]}</h2><p>{t["crash"]}</p><p class="small">{t["crash_note"]}</p></div>
<div class="dev"><img src="{img}placa/aviso-caida.png" width="466" height="466" alt="{t["crash_alt"]}" loading="lazy"></div></div></section>
<section class="band"><div class="in two"><div><h2>{t["trip_h"]}</h2><p>{t["trip"]}</p><p class="small soft">{t["trip_note"]}</p></div>
<img class="trip" src="{img}app-ultimo-viaje.png" width="720" height="900" alt="{t["trip_alt"]}" loading="lazy"></div></section>
<section class="band faces"><div class="in"><h2>{t["faces_h"]}</h2><div class="four">{faces}</div><p>{t["faces_p"]}</p></div></section>
<section class="band"><div class="in"><h2>{t["how_h"]}</h2><ol>{steps}</ol>{note}</div></section>
<section class="band sign"><div class="in"><h2>{t["open_h"]}</h2><p>{t["open"]}</p><p>{t["lic"]}</p>
<div class="btns"><a class="btn main" href="{APP}">{t["code_app"]}</a><a class="btn" href="{FW}">{t["code_fw"]}</a></div></div></section>
</main>
<footer><div class="in"><p>{t["foot"]}</p></div></footer>
</body>
</html>
"""


def main():
    (DOCS / "en").mkdir(exist_ok=True)
    (DOCS / ".nojekyll").touch()  # plain files: GitHub must not run them through Jekyll
    out = {DOCS / "index.html": page("es"), DOCS / "en" / "index.html": page("en")}
    out[DOCS / "sitemap.xml"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{T[k]['url']}</loc></url>\n" for k in T) + "</urlset>\n")
    for f, s in out.items():
        f.write_text(s, encoding="utf-8", newline="\n")
        print(f.relative_to(DOCS.parent), len(s))


main()
