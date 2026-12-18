package org.chronoscompanion.app

import android.content.Context
import android.content.res.Configuration
import android.content.res.Resources
import androidx.appcompat.app.AppCompatDelegate
import androidx.core.os.LocaleListCompat
import java.util.Locale

/**
 * App language chosen on the main screen: follow the phone, Spanish or English.
 *
 * Screens use the usual resources (values/ is English, values-es/ Spanish) and AppCompat's
 * per-app locale. Code that runs outside a screen - the Bluetooth service, the spoken
 * directions, the crash SMS, the ride picture - asks here, so it never depends on which
 * context it happens to hold. "Follow the phone" means Spanish on a phone in any Spanish
 * and English on everything else, the same rule Android applies to the resources.
 */
object AppLang {
    private const val PREFS = "navi_lang"
    private const val KEY = "lang"

    const val SYSTEM = ""
    const val ES = "es"
    const val EN = "en"

    private lateinit var app: Context

    /** Call once from Application.onCreate, before anything asks for the language. */
    fun init(ctx: Context) {
        app = ctx.applicationContext
        // Re-assert the saved choice: below Android 13 AppCompat only applies it to screens
        // once one opens, and the share screen is a plain Activity.
        apply(choice())
    }

    /** What the user picked: [SYSTEM], [ES] or [EN]. */
    fun choice(): String =
        app.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, SYSTEM) ?: SYSTEM

    fun set(choice: String) {
        app.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, choice).apply()
        apply(choice)
    }

    private fun apply(choice: String) {
        AppCompatDelegate.setApplicationLocales(
            if (choice == SYSTEM) LocaleListCompat.getEmptyLocaleList()
            else LocaleListCompat.forLanguageTags(choice)
        )
    }

    /** The language actually in use: [ES] or [EN]. */
    fun code(): String = choice().ifEmpty {
        // Resources.getSystem() is never touched by the per-app locale.
        if (Resources.getSystem().configuration.locales[0].language == ES) ES else EN
    }

    val isEs: Boolean get() = code() == ES

    /** For text built in code: the Spanish or the English one. */
    fun t(es: String, en: String): String = if (isEs) es else en

    fun locale(): Locale = if (isEs) Locale("es", "CL") else Locale.UK

    /** A context whose resources are in the app language, for code outside a screen. */
    fun context(ctx: Context): Context {
        val conf = Configuration(ctx.resources.configuration)
        conf.setLocale(locale())
        return ctx.createConfigurationContext(conf)
    }

    fun str(ctx: Context, id: Int, vararg args: Any): String =
        context(ctx).resources.getString(id, *args)
}
