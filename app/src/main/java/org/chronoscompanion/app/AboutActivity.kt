package org.chronoscompanion.app

import android.content.ActivityNotFoundException
import android.content.Intent
import android.graphics.Typeface
import android.net.Uri
import android.os.Bundle
import android.util.TypedValue
import android.view.View
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity

/** «Acerca de»: the version, the credits that OpenStreetMap (ODbL) and the weather sources
 * (CC BY 4.0) require inside the app, what is sent to which service, and the licences of
 * the libraries in the APK (assets/licencias.txt). */
class AboutActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_about)
        findViewById<View>(R.id.backButton).setOnClickListener { finish() }
        findViewById<TextView>(R.id.aboutVersion).text = getString(R.string.about_version, BuildConfig.VERSION_NAME)
        mapOf(
            R.id.linkOsm to "https://www.openstreetmap.org/copyright",
            R.id.linkFixMap to "https://www.openstreetmap.org/fixthemap",
            R.id.linkOpenMeteo to "https://open-meteo.com/",
            R.id.linkMet to "https://www.met.no/en",
            R.id.linkCcBy to "https://creativecommons.org/licenses/by/4.0/" + (if (AppLang.isEs) "deed.es" else ""),
            R.id.linkPrivacy to "https://overpass.private.coffee/",
            R.id.linkProject to "https://fvalladaresg1975.github.io/navi-moto/" + (if (AppLang.isEs) "" else "en/"),
            R.id.linkFbiego to "https://github.com/fbiego/esp32-c3-mini",
        ).forEach { (id, url) -> findViewById<View>(id).setOnClickListener { open(url) } }
        findViewById<View>(R.id.linkLicences).setOnClickListener { showLicences() }
    }

    private fun open(url: String) {
        try {
            startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)))
        } catch (e: ActivityNotFoundException) {
            Toast.makeText(this, R.string.about_no_browser, Toast.LENGTH_SHORT).show()
        }
    }

    private fun showLicences() {
        val pad = TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, 20f, resources.displayMetrics).toInt()
        val text = TextView(this).apply {
            text = assets.open(if (AppLang.isEs) "licencias.txt" else "licences_en.txt").bufferedReader().use { it.readText() }
            typeface = Typeface.MONOSPACE
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
            setPadding(pad, pad / 2, pad, pad / 2)
            setTextIsSelectable(true)
        }
        AlertDialog.Builder(this)
            .setTitle(R.string.about_licences)
            .setView(ScrollView(this).apply { addView(text) })
            .setPositiveButton(android.R.string.ok, null)
            .show()
    }
}
