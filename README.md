# Navi Moto

**[Página del proyecto](https://fvalladaresg1975.github.io/navi-moto/)** · **[Project page in English](https://fvalladaresg1975.github.io/navi-moto/en/)**

> **In English:** Navi Moto is a free, open source **motorcycle navigation display**. This Android app turns a round **Waveshare ESP32-S3 Touch AMOLED 1.75** board on the handlebar into a navigator: turn-by-turn directions from Google Maps, CoMaps or its own routes (OpenStreetMap), speed and speed limit, calls and notifications, music, weather and crash detection, all over Bluetooth LE. It works with the [navi-moto-firmware](https://github.com/fvalladaresg1975/navi-moto-firmware). The app, the voice directions and the display are in English or Spanish (chosen in the app), and there is an [English manual](MANUAL.en.md).

App Android que convierte una pantalla redonda **Waveshare ESP32-S3 Touch AMOLED 1.75** montada en el manillar en un **navegador para moto**. Trabaja junto al firmware de la placa: **[navi-moto-firmware](https://github.com/fvalladaresg1975/navi-moto-firmware)**.

Empezó como una alternativa abierta a la app oficial de Chronos para relojes con el firmware [ChronosESP32 de fbiego](https://github.com/fbiego/chronos-esp32), y conserva su protocolo Bluetooth LE, más comandos propios (0xC1-0xCD) que el firmware decodifica sin modificar la librería.

**¿Cómo se usa?** Mira el [manual de uso](MANUAL.md): primera conexión, modo ruta, modo Google Maps, modo CoMaps y gestos de la placa. *[User manual in English](MANUAL.en.md).*

## Imágenes

| Inicio | Ajustes | Detección de caídas | Actualizar firmware |
|:---:|:---:|:---:|:---:|
| <img src="docs/images/app-principal.png" alt="Pantalla principal de la app" width="210"> | <img src="docs/images/app-ajustes.png" alt="Ajustes de la app" width="210"> | <img src="docs/images/app-caidas.png" alt="Detección de caídas, sin datos personales" width="210"> | <img src="docs/images/app-firmware.png" alt="Actualización de firmware" width="210"> |

## Funciones

- **Modo ruta** — comparte un destino desde CoMaps o Google Maps ("Ruta al navegador"): la app calcula la ruta con [Valhalla](https://valhalla1.openstreetmap.de) (perfil moto, evitar autopistas/peajes; OSRM de respaldo) y la placa dibuja el camino por delante, con flecha y distancia del próximo giro, voz en español, pitido antes de cada giro, recálculo al salirse de la ruta y estimación de avance en túneles.
- **Calles alrededor** — calles de OpenStreetMap ([Overpass](https://wiki.openstreetmap.org/wiki/Overpass_API)) dibujadas tenues bajo la ruta. Las de toda la ruta se guardan en el teléfono al compartirla (cuadrantes de ~1 km, reutilizados en rutas siguientes y sin internet, límite automático de 50 MB).
- **Zoom según la velocidad** — cerca en ciudad, lejos en carretera.
- **Ruta de prueba** («Probar ruta en el navegador») — una ruta inventada para ver el sistema sin salir; la placa no la guarda como último viaje.
- **Velocidad y límite** — velocidad GPS y límite de la vía (OpenStreetMap; en calles residenciales sin dato usa el límite legal del país donde está la moto: Chile 50 km/h, España 30 o 50 según los carriles; en otros países no muestra ninguno), con aviso rojo al excederlo.
- **Navegación de Google Maps** — reenvía las indicaciones y la flecha de Maps, con velocidad y límite.
- **Navegación de CoMaps** (2.3) — con «Seguir la navegación de CoMaps» activado, al iniciar una navegación en [CoMaps](https://comaps.app) la placa la muestra como el modo ruta: el camino que calculó CoMaps con las calles alrededor, flecha, distancia e indicación del próximo giro, velocidad y límite. Lo lee del [proveedor de navegación](https://codeberg.org/comaps/comaps/wiki/Content-Provider) que CoMaps publica para otras apps (con su permiso); toma los recálculos de CoMaps, la voz la da CoMaps y se cierra al detenerla en CoMaps.
- **Notificaciones, llamadas y contactos** — WhatsApp, SMS, etc.; contestar/rechazar y llamar desde la placa.
- **Música, clima (Open-Meteo, con MET Norway de respaldo) y hora**; el clima incluye probabilidad de lluvia por hora y atardecer para las esferas de la placa.
- **Batería del teléfono** en el panel de control de la placa.
- **Widget** de pantalla de inicio: estado, conectar, detener ruta, pitido, calles y brillo de la pantalla de la placa.
- **Esfera con foto** — eliges una foto, la ajustas en el círculo (arrastrar / pellizcar), eliges dónde va la hora y la envías a la esfera «Foto» de la placa, que la guarda.
- **Actualizar firmware del navegador** — eliges el `firmware.bin` y la app se lo envía a la placa por la red WiFi propia de la placa (sin cable USB). Solo acepta firmwares que también se pueden actualizar por WiFi.
- **Imagen del último viaje** (2.6) — al terminar cada navegación guarda una imagen del recorrido sobre las calles de la zona, con distancia, tiempo en movimiento y velocidades media y máxima; historial de los últimos 10, para compartir o guardar en la galería. Queda solo en el teléfono.
- **Acerca de** (2.7) — versión, créditos de los mapas y del clima, qué datos se envían a cada servicio y licencias del software.
- **Reconexión automática** (2.5) — tras reiniciar el teléfono o actualizar la app vuelve a conectarse sola, salvo que se haya tocado «Detener».
- **Pantalla por secciones con color y tema oscuro** (2.4) — opciones agrupadas en Navegación, Llamadas y avisos, Seguridad, La placa, Apariencia y Conexión; el tema sigue al teléfono o se fija en claro u oscuro (fondo negro, ahorra batería en pantallas OLED).
- **Detección de caídas** — hasta 3 contactos de emergencia; si la placa detecta una caída y nadie toca «Estoy bien», el celular les envía un SMS con tu ubicación (y opcionalmente llama al primero). Solo vigila con la moto en marcha: la app le envía a la placa la velocidad del GPS y una caída cuenta solo si venía a más de 20 km/h, así que sacar la placa del anclaje estacionado no la dispara. Incluye un botón de prueba.

## Requisitos

- La placa con el firmware [navi-moto-firmware](https://github.com/fvalladaresg1975/navi-moto-firmware).
- Android 8.0 (API 26) o superior.

## Compilar

```bash
./gradlew assembleDebug
```

El APK queda en `app/build/outputs/apk/debug/`. La versión release (`assembleRelease`) se firma con la clave de `keystore/keystore.properties`, que no está en el repositorio: sin ella se compila igual la versión debug.

## Permisos

| Permiso | Para qué |
|---|---|
| Bluetooth (buscar/conectar) | Hablar con la placa. |
| Acceso a notificaciones | Reenviar notificaciones, leer la navegación de Google Maps y saber cuándo navega CoMaps. |
| Datos de navegación de CoMaps (opcional) | Leer la ruta y el próximo giro de CoMaps (permiso que define CoMaps). |
| Ubicación precisa | Seguir la ruta, velocidad, clima. |
| Teléfono y contactos (opcional) | Mostrar y contestar llamadas, llamar desde la placa. |
| Servicio en primer plano | Mantener la conexión y el GPS con la pantalla apagada. |
| Internet | Rutas, calles, límites y clima. |

## Privacidad

No hay cuentas ni servidores propios. Salen del teléfono solo estas consultas: coordenadas de origen/destino a Valhalla (u OSRM) para la ruta y los límites; la zona de la ruta a un servidor Overpass para las calles ([dresel.systems](https://ovp.dresel.systems) y, de respaldo, [private.coffee](https://overpass.private.coffee), dos servidores que aceptan apps); el nombre del destino a Nominatim cuando viene de Google Maps sin coordenadas; las coordenadas a Open-Meteo para el clima (y, solo si Open-Meteo falla, a MET Norway). Todos son servicios públicos y gratuitos hechos por terceros. La app se identifica ante ellos con su nombre, su versión y la dirección de este proyecto, como piden sus condiciones; no envía nada que identifique a la persona.

## Licencia

MIT — ver [LICENSE](LICENSE). Datos de mapas © [colaboradores de OpenStreetMap](https://www.openstreetmap.org/copyright) (ODbL). Datos del clima: [Open-Meteo.com](https://open-meteo.com/) y [MET Norway](https://www.met.no/en) (CC BY 4.0). Las licencias de las librerías incluidas están en [licencias.txt](app/src/main/assets/licencias.txt) y, en la app, en «Acerca de».

El servicio gratuito de Open-Meteo es solo para uso no comercial: quien quiera vender una versión de esta app necesita su plan de pago o cambiar esa fuente.

Proyecto personal, sin relación con fbiego/ChronosESP32 ni con la app oficial de Chronos.
