package org.chronoscompanion.app

/**
 * How the app introduces itself to the free public servers it uses (routes, streets,
 * places, weather). Their rules ask for a name and a way to reach the author; the page has
 * the project's contact. Never anything about the rider or the phone.
 */
object ClientId {
    const val USER_AGENT = "NaviMoto/${BuildConfig.VERSION_NAME} (+https://github.com/fvalladaresg1975/navi-moto)"
    /** X-Client-Id: what the Valhalla server asks of published apps. */
    const val CLIENT_ID = "navi-moto"
}
