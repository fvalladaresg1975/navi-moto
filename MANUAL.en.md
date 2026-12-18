# Navi Moto user manual

*[Manual en español](MANUAL.md)*

Navi Moto has two parts that work together:

- **The display**: the round screen on the handlebar, running this firmware.
- **The Navi Moto app** on your Android phone: it calculates routes, reads Google Maps or CoMaps navigation and sends everything to the display over Bluetooth.

The display doesn't navigate on its own: it always needs the app connected.

The pictures in this manual show the Spanish version; in English the screens are the same with the texts in English.

## What you need

- The Waveshare ESP32-S3 Touch AMOLED 1.75 or 1.75C board, with this firmware. To flash it, see [Build and flash](https://github.com/fvalladaresg1975/navi-moto-firmware#compilar-y-grabar) or the files of each [release](https://github.com/fvalladaresg1975/navi-moto-firmware/releases). The display is in English from firmware 2.8.
- The Navi Moto app: download the APK from the [latest app release](https://github.com/fvalladaresg1975/navi-moto/releases/latest). It needs Android 8.0 or later.
- Bluetooth, GPS and internet turned on on the phone.
- For CoMaps mode: the [CoMaps](https://comaps.app) app, August 2026 version or newer.

## 1. First time: connect the app to the display

1. Turn the display on with the **PWR** button.
2. Open the app and tap **1. Allow notification access**. Turn on *Navi Moto* in the list and go back to the app. Without this step, notifications and the Google Maps and CoMaps modes don't work.
3. Tap **2. Connect to the display** and accept the permissions it asks for (Bluetooth, location and, if you want, calls and contacts).
4. When the coloured header says **Connected** (with the green dot), you're done. From then on the app reconnects by itself, also after restarting the phone or updating the app. If you tap **Stop** in the app's persistent notification, it stays stopped until you tap button 2 again.

Below buttons 1 and 2, the options are grouped in sections, each with its colour: **Navigation**, **Calls and alerts**, **Safety**, **The display**, **Appearance** and **Connection**. If you have more than one display, use **Change display** in the Connection section.

<img src="docs/images/app-principal.png" alt="App main screen, connected" width="260">

## 2. The three navigation modes

| | Route mode | Google Maps mode | CoMaps mode |
|---|---|---|---|
| **How it starts** | You share a destination with the app («Route to the display») | You start navigating in Google Maps as usual | You start navigating in CoMaps as usual |
| **Who calculates the route** | The Navi Moto app (OpenStreetMap) | Google Maps | CoMaps (OpenStreetMap) |
| **What the display shows** | The path drawn with the streets around it, like a map | A big arrow with the written instruction | The CoMaps path drawn with the streets around it, as in route mode |
| **Who speaks** | The Navi Moto app | Google Maps | CoMaps |
| **Options** | Avoid motorways, avoid tolls | Google Maps' own | CoMaps' own |
| **Needs** | GPS and internet when calculating | Notification access (step 2 above) | Notification access and the **Follow CoMaps navigation** switch |

In all three modes the display shows your speed and the road's speed limit, which turns red if you go over it.

The limit comes from the map (OpenStreetMap). On residential streets without it, the legal limit of the country the bike is in, according to the GPS, is used: **Chile**, 50 km/h; **Spain**, 30 km/h, or 50 if the street has two or more lanes per direction. In other countries, if the map doesn't have it, the display shows none. It's an aid: the road sign always rules.

## 3. Route mode

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/navegacion-ruta.png" alt="Route mode on the display" width="260">

### Start a route

1. Find the destination in **Google Maps** or **CoMaps**.
2. Tap **Share** and choose **Route to the display**.
3. The app finds your location and calculates the route. Here you can tick **Avoid motorways** and **Avoid tolls**, and read a summary with the distance, the time and the first turn.
4. Tap **Start on the display**. The display opens navigation by itself (see section 6).

From **CoMaps** the destination arrives with exact coordinates. From **Google Maps**, the app sometimes has to look the place up by name: check that the destination it shows is the right one.

### What you see on the display

- **Blue box**: the arrow of the next turn and how many metres are left.
- **White line**: the path ahead of you, over the streets of the area.
- **Number on the left**: your speed. It turns red if you go over the limit.
- **Red circle**: the road's speed limit.
- **Bottom**: the distance left to the destination.
- **Orange ring**: how much is left to the next turn.
- **Automatic zoom**: close in town and further out on the open road.

The phone gives voice directions and a beep before each turn (the beep can be turned off in the app). If you leave the path, the app recalculates the route by itself.

### End the route

Any of these three:
- On the display, **swipe left** and tap **Exit**.
- In the app, tap **Stop the route on the display**.
- In the home screen widget, tap **Stop route**.

### Try it without riding

In the app tap **Try a route on the display**: the display runs through a made-up route, first in route mode and then with the arrow. It's for getting to know the screens before going out, and it isn't saved as a ride.

## 4. Google Maps mode

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/navegacion-flecha.png" alt="Google Maps mode on the display" width="260">

1. Check that the app has **notification access** (step 2 of the first time) and that Google Maps has its notifications turned on in Android.
2. With the display connected, open **Google Maps**, choose the destination and tap **Start**.
3. The display opens navigation by itself.

### What you see on the display

- **Top centre**: the arrow of the next maneuver, the same one Google Maps draws.
- **Number on the left**: your speed (from the phone's GPS). It turns red if you go over the limit.
- **Red circle**: the road's speed limit, when it's known.
- **Centre**: the metres to the maneuver and the written instruction, as Google Maps sends it.
- **Bottom**: time left · distance left · arrival time.
- **Orange ring**: how much is left to the maneuver; it fills up as you get closer.

To finish, leave navigation in Google Maps, or on the display **swipe left** and tap **Exit**: the app ends the Google Maps navigation on the phone.

## 5. CoMaps mode

**CoMaps** navigation looks on the display just like route mode: the path CoMaps calculated drawn over the streets of the area, the arrow and distance of the next turn, your speed and the road's limit.

### Turn it on (once)

1. Install or update **CoMaps** (August 2026 version or newer).
2. In the Navi Moto app turn on **Follow CoMaps navigation** and accept the CoMaps permission Android asks for.

<img src="docs/images/app-comaps.png" alt="Follow CoMaps navigation switch" width="400">

### Navigate

1. With the display connected, open **CoMaps**, choose the destination and tap **Start**.
2. The display opens navigation by itself. CoMaps gives the voice directions; the beep before each turn still works (it can be turned off in the app).
3. If you leave the path, CoMaps recalculates the route and the display takes the new one.

### End

- **Stop navigating in CoMaps**: the display closes it at once.
- On the display, **swipe left** and tap **Exit**: navigation closes on the display, but **CoMaps keeps navigating on the phone**, because CoMaps doesn't let another app stop it. The next navigation you start in CoMaps opens on the display by itself.

## 6. The display while navigating

| Gesture | What it does |
|---|---|
| Swipe down | Music, volume and batteries panel. Swipe up to go back to navigation. |
| Swipe left | **Exit** button to end navigation. Swipe right to close it without leaving. |
| Swipe right | Goes to the app list without ending navigation. |

With **Start navigation automatically** on in the display's **Settings** (it comes that way), navigation opens by itself when it starts, and if you go to another screen the display **goes back to navigation by itself** after 15 seconds without touching it, so you don't have to look for it while riding.

## 7. Getting around the display

From the watch face (the screen with the time):

| Gesture | What it opens |
|---|---|
| Swipe down | Control panel: music, volume and the display's and phone's batteries |
| Swipe up | Weather |
| Swipe left | App list |
| Swipe right | Notifications |
| Long press | Choose another watch face |

### Watch faces

The watch face is the screen with the time. To change it, **long-press** the face and choose another. They all show the phone's time and update by themselves with the weather the app sends.

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/esfera-pixel-moto.png" alt="Pixel Moto face" width="220">

**Pixel Moto** — the time in large with the date and, below, four figures: temperature, wind, the display's battery and the phone's battery (with a bolt while charging). At the top, the motorcycle with a green dot when the display is connected to the phone. At the bottom, the last trip (distance and duration).

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/esfera-tablero.png" alt="Dashboard face" width="220">

**Dashboard** — the time as a tachometer: the needle shows the hour on a 0 to 12 scale. **BT** in green = connected to the phone. The **E–F** bar is the display's battery, like a fuel gauge. Next to it, the temperature and the weather; at the bottom, **TRIP** with the distance of the last trip.

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/esfera-clima-ruta.png" alt="Ride weather face" width="220">

**Ride weather** — to decide whether to go out: the temperature now and for the next 5 hours, each with its chance of rain. Below, a summary («No rain in 5 hours» or «Rain from 16:00»), the wind and the sunset time. The arcs around the edge are the batteries, the display on the left and the phone on the right: they fill with the charge and are green, orange below 50 % and red below 20 % (blue while charging).

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/esfera-copiloto.png" alt="Co-pilot face" width="220">

**Co-pilot** — the time in huge, high-contrast digits, to read at a glance while riding. At the bottom, whether it's connected to the phone and the temperature. The arcs around the edge are the batteries, as in Ride weather.

**Photo** — a photo of yours as the background with the time on top. You choose and fit it in the app (see [section 9](#9-other-features)).

### Control panel (swipe down)

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/placa-control.png" alt="Control panel" width="220">

- **Top**: the display's and the phone's battery, in percent. The arcs around the edge show the same: the display on the left, the phone on the right.
- **Centre buttons**: previous track, play / pause and next track of the phone's music.
- **Bottom buttons**: phone volume down and up.
- **Bluetooth icon**: in colour when the display is connected to the phone.

Swipe up (or tap the arrow at the bottom) to go back. While navigating, this panel opens the same way, by swiping down.

### Weather (swipe up)

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/placa-clima.png" alt="Weather screen" width="220">

The weather where you are: icon, temperature and the time the app updated it. The app sends it when it connects and every 30 minutes. It asks [Open-Meteo](https://open-meteo.com); if that doesn't answer, it asks the Norwegian weather service ([MET Norway](https://api.met.no)) and, if neither answers, it tries again 10 minutes later.

## 8. App settings

These switches are on the app's main screen: the navigation ones in the **Navigation** section and the calls one in **Calls and alerts**. They're saved: you only need to turn them on once.

### Show incoming calls on the display

<img src="docs/images/app-llamadas.png" alt="Show incoming calls on the display switch" width="400">

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/llamada-entrante.png" alt="Incoming call on the display" width="220">

When a call comes in, the display shows **Incoming call** and who is calling (with their name if they're in your contacts). Tap the **green** button to answer or the **red** one to decline; the conversation goes on through the phone or the helmet intercom. When you turn it on, Android asks for the phone, call log and contacts permissions; if you don't grant them all, the switch turns itself off again.

With **Choose display contacts** you pick up to 20 contacts that appear on the display: tap one and the phone calls them.

### Follow CoMaps navigation

<img src="docs/images/app-comaps.png" alt="Follow CoMaps navigation switch" width="400">

Shows on the display the navigation you start in CoMaps. When you turn it on, Android asks for the CoMaps permission. How to use it: [section 5](#5-comaps-mode).

### Beep before each turn

<img src="docs/images/app-pitido.png" alt="Beep before each turn switch" width="400">

A short beep right at the turn, about 2 seconds before the corner, after the voice direction. On arrival there's a double beep. It sounds on the phone or on the helmet's Bluetooth intercom, like the voice (the display has no speaker). It works in all three modes.

### Show nearby streets (route mode)

<img src="docs/images/app-calles.png" alt="Show nearby streets switch and saved streets" width="400">

Draws the streets of the area faintly under the path, in route mode and CoMaps mode. They're downloaded from OpenStreetMap when the route starts and saved on the phone, so another route through the same area uses them without internet. Above 50 MB the ones unused the longest are deleted automatically; **Delete saved streets** deletes them all. With it off, the display shows only the path.

The **beep** and the **streets** can also be changed from the Navi Moto widget on Android's home screen.

### App theme

<img src="docs/images/app-tema.png" alt="App theme, in the Appearance section" width="400">

In the **Appearance** section, **App theme** chooses between **Same as the phone** (the usual), **Light** or **Dark**. Dark uses a pure black background: on phones with an OLED or AMOLED screen those pixels stay off and it uses less battery; on LCD screens the saving is close to nothing. The display doesn't change, it always uses a black background.

### Language

In the **Appearance** section, **Language** chooses between **Same as the phone** (the usual), **Español** or **English**. It changes the app, the voice directions, the crash SMS and the ride picture. The display follows the app: it gets the language when it connects and, if it changed, it restarts once to apply it (never in the middle of a navigation). It needs firmware 2.8 or newer; older ones stay in Spanish.

With **Same as the phone**, a phone in any variant of Spanish uses Spanish and one in any other language uses English.

The voice directions use the phone's text-to-speech voice for that language: if there's none installed, the app gives no voice directions (Android settings → Text-to-speech output).

### About

At the end of the main screen. It shows the app version, where the maps (OpenStreetMap) and the weather (Open-Meteo and MET Norway) come from, what data is sent to each service and the software licences. If a name or a speed limit is wrong on the map, **Fix a map error** explains how to tell OpenStreetMap.

## 9. Other features

### Last ride

<img src="docs/images/app-ultimo-viaje.png" alt="Last ride picture: track over the streets, distance, time and speeds" width="320">

When each navigation ends (route mode, Google Maps or CoMaps), the app saves a picture of the ride with:

- the track you rode over the streets of the area, with the start (green dot) and the arrival (flag);
- the distance;
- the moving time, not counting the time stopped;
- the average and top speed.

**Where to see it**: in the app, **Last ride** in the **Navigation** section. Below the picture are the last 10 rides; tap one to see it.

**What you can do with the picture**:

- **Share** sends it by WhatsApp or another app.
- **Save to gallery** puts it in **Pictures › Navi Moto**.
- **Delete this ride** removes it from the app. Copies you already saved or shared aren't deleted.

**Details**:

- Rides under 300 m or under 1 minute of moving time aren't saved, nor is the test route.
- In Google Maps mode the app downloads the missing streets at the end, if there's internet. Without internet, the picture shows only the streets already saved on the phone.
- The distance may differ a little from the last trip shown on the display's face. The app measures it with the phone's GPS; the display works it out from the distance that was left to the destination.
- The picture shows where you rode, including the starting point. It stays only on the phone until you share it or save it to the gallery.

### Crash detection

<img src="docs/images/app-caidas.png" alt="Crash detection in the app" width="220"> <img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/aviso-caida.png" alt="Possible crash countdown" width="220">

**Turn it on**: in the app, **Crash detection**. Add up to 3 emergency contacts and turn the switch on. The **Test** button really sends an SMS saying «TEST»: let your contacts know first.

**How it works**: the display's sensor looks for a hard impact followed by the bike lying on its side, and it only counts if you were going faster than 20 km/h according to the phone's GPS (taking the display off its mount while parked doesn't trigger it). Then the display turns red and counts down 30 seconds:

- If you're OK, tap **I'm OK** and nothing happens.
- If nobody taps it, the phone sends your contacts an SMS with your location.

### Display low battery

<img src="https://raw.githubusercontent.com/fvalladaresg1975/navi-moto-firmware/main/docs/images/aviso-bateria.png" alt="Battery very low countdown" width="220">

- At **15 %** the display shows a warning.
- At **5 %** it turns orange and counts down 30 seconds to turn off. Tap **Keep it on** if you need it a little longer.
- While navigating it only shows small warnings and stays on until the battery is almost empty; if a possible crash is in progress, that always comes first.
- To turn it on again, press **PWR** (better with the charger connected).

### More features

- **Update the firmware without a cable**: in the app, **Update the display firmware**, choose the `.bin` for your board (1.75 or 1.75C) from the [releases page](https://github.com/fvalladaresg1975/navi-moto-firmware/releases) and tap **Update the display**. If the new firmware fails, the display goes back to the previous version by itself.
- **Photo watch face**: in the app, **Photo watch face**. Choose a photo, fit it in the circle and send it; then, on the display, long-press the face and choose **Photo**.
- **Notifications**: in the app, **Choose notification apps** decides which apps reach the display. Calls are explained in [section 8](#8-app-settings).

## Common problems

| What happens | What to do |
|---|---|
| The app says «I couldn't find a destination» or «I couldn't get the location of the Google Maps place» | Share the destination from CoMaps, which sends exact coordinates. |
| The app asks for **precise location** | In Android: Settings → Apps → Navi Moto → Location → Use precise location. |
| «I couldn't reach the route server» | Check the phone's internet connection and share the destination again. |
| With Google Maps the display shows nothing | Check the app's notification access (button 1) and that Google Maps has notifications turned on. |
| With CoMaps the display shows nothing | Check that **Follow CoMaps navigation** is on in the app, the notification access (button 1) and that CoMaps is up to date. |
| «Couldn't leave navigation» | There's no Google Maps navigation running; if you were in route mode, stop it from the app. |
| The app says **Stopped** or the display doesn't connect | Check that the display is on and Bluetooth is turned on, and tap **2. Connect to the display**. |
| The app stays on «Looking for the display…» although the display is on and nearby | The display's Bluetooth may be stuck: turn it off and on with **PWR**. The app connects by itself within a few seconds. |
| The display's Weather screen doesn't update | Check that the app says **Connected**: without a connection the display gets no weather (nor the time or notifications). |
| The voice directions are in another language or missing | Check that the phone has a text-to-speech voice for the app's language (Android settings → Text-to-speech output). |
