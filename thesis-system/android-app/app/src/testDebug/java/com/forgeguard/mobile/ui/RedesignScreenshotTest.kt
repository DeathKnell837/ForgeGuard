package com.forgeguard.mobile.ui

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Shader
import android.graphics.drawable.ColorDrawable
import android.os.Looper
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.unit.Density
import androidx.core.view.drawToBitmap
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.AnalyzedReceiptItem
import com.forgeguard.mobile.model.ClassificationResult
import com.forgeguard.mobile.model.ElaMetrics
import com.forgeguard.mobile.model.HistoryEntry
import com.forgeguard.mobile.model.LiveScanState
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.model.ScanStageStatus
import com.forgeguard.mobile.model.ValidationCheckResult
import com.forgeguard.mobile.ui.design.FgTab
import com.forgeguard.mobile.ui.screens.CheckingScreen
import com.forgeguard.mobile.ui.screens.HelpScreen
import com.forgeguard.mobile.ui.screens.OnboardingScreen
import com.forgeguard.mobile.ui.screens.ResultDetailScreen
import com.forgeguard.mobile.ui.screens.ResultsScreen
import com.forgeguard.mobile.ui.screens.SplashScreen
import com.forgeguard.mobile.ui.theme.ForgeGuardTheme
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.Shadows
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.io.File
import java.io.FileOutputStream

@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [34], qualifiers = "w390dp-h844dp-xxhdpi")
class RedesignScreenshotTest {

    @get:Rule
    val rule = createAndroidComposeRule<ComponentActivity>()

    private val outDir = File("build/outputs/redesign").apply { mkdirs() }

    private fun asset(path: String): Bitmap =
        RuntimeEnvironment.getApplication().assets.open(path).use { BitmapFactory.decodeStream(it) }

    private fun overlay(src: Bitmap, a: Int, b: Int): Bitmap {
        val out = Bitmap.createBitmap(src.width, src.height, Bitmap.Config.ARGB_8888)
        val c = Canvas(out)
        c.drawBitmap(src, 0f, 0f, null)
        val p = Paint().apply { shader = LinearGradient(0f, 0f, src.width.toFloat(), src.height.toFloat(), a, b, Shader.TileMode.CLAMP) }
        c.drawRect(0f, 0f, src.width.toFloat(), src.height.toFloat(), p)
        return out
    }

    private fun item(
        id: String,
        name: String,
        verdict: ReceiptVerdict,
        conf: Float,
        images: Boolean = false,
        sampleAsset: String = "samples/authentic.jpg"
    ): AnalyzedReceiptItem {
        val valid = verdict != ReceiptVerdict.INVALID
        val original = if (images) asset(sampleAsset) else null
        return AnalyzedReceiptItem(
            id = id,
            displayName = name,
            width = 1080,
            height = 2133,
            isSample = false,
            validation = ValidationCheckResult(
                isValid = valid,
                reason = if (valid) "OK" else "This looks like a phone screenshot, not a receipt saved with Download."
            ),
            classification = if (!valid) null else ClassificationResult(
                verdict = verdict,
                rawForgedProbability = if (verdict == ReceiptVerdict.FORGED) conf else 1f - conf,
                confidence = conf,
                latencyMs = 184.0,
                memoryUsedMb = 42.0,
                elaMetrics = ElaMetrics(1f, 1f, 1f, 1f),
                reason = if (verdict == ReceiptVerdict.FORGED) "Amount looks edited" else null
            ),
            originalBitmap = original,
            elaBitmap = original?.let { overlay(it, 0x553060FF, 0x5500E0FF) },
            heatmapBitmap = original?.let { overlay(it, 0x66FF3040, 0x55FFC000) }
        )
    }

    private val batch by lazy {
        listOf(
            item("1", "receipt_0412.jpg", ReceiptVerdict.AUTHENTIC, 0.999f),
            item("2", "gcash_receipt_2.jpg", ReceiptVerdict.FORGED, 0.998f),
            item("3", "IMG_20261220_1132.jpg", ReceiptVerdict.AUTHENTIC, 0.97f),
            item("4", "Screenshot_2026-12-20.png", ReceiptVerdict.INVALID, 0f),
            item("5", "received_1893.jpg", ReceiptVerdict.FORGED, 0.96f)
        )
    }

    private val history by lazy {
        val base = 1797771000000L
        batch.mapIndexed { i, it -> HistoryEntry(it, base - i * 420_000L) }
    }

    private fun render(fontScale: Float? = null, content: @Composable () -> Unit) {
        rule.activityRule.scenario.onActivity { it.window.setBackgroundDrawable(ColorDrawable(0xFF070C18.toInt())) }
        rule.setContent {
            val base = LocalDensity.current
            val d = if (fontScale != null) Density(base.density, fontScale) else base
            CompositionLocalProvider(LocalDensity provides d) {
                ForgeGuardTheme(reducedMotionOverride = true) { content() }
            }
        }
        rule.waitForIdle()
        Shadows.shadowOf(Looper.getMainLooper()).idle()
    }

    private fun capture(name: String) {
        rule.waitForIdle()
        Shadows.shadowOf(Looper.getMainLooper()).idle()
        var bmp: Bitmap? = null
        rule.activityRule.scenario.onActivity { activity ->
            val decor = activity.window.decorView
            if (decor.width == 0 || decor.height == 0) {
                val dm = activity.resources.displayMetrics
                decor.measure(
                    android.view.View.MeasureSpec.makeMeasureSpec(dm.widthPixels, android.view.View.MeasureSpec.EXACTLY),
                    android.view.View.MeasureSpec.makeMeasureSpec(dm.heightPixels, android.view.View.MeasureSpec.EXACTLY)
                )
                decor.layout(0, 0, dm.widthPixels, dm.heightPixels)
            }
            bmp = decor.drawToBitmap(Bitmap.Config.ARGB_8888)
        }
        val b = requireNotNull(bmp)
        val f = File(outDir, "$name.png")
        FileOutputStream(f).use { b.compress(Bitmap.CompressFormat.PNG, 100, it) }
        assertTrue(f.length() > 1000)
    }

    @Composable
    private fun app(startScreen: AppScreen, tab: FgTab = FgTab.CHECK, state: AnalyzeUiState = AnalyzeUiState(), hist: List<HistoryEntry> = history) {
        ForgeGuardApp(
            state = state,
            history = hist,
            showOnboarding = false,
            onOnboardingDone = {},
            onSelectReceipts = {},
            onSelectSample = {},
            onClearResults = {},
            onClearHistory = {},
            startScreen = startScreen,
            startTab = tab
        )
    }

    @Test fun s01_splash() { render { SplashScreen(onFinished = {}, staticProgress = 0.62f) }; capture("01_splash") }
    @Test fun s02_tutorial1() { render { OnboardingScreen(onDone = {}, initialPage = 0) }; capture("02_tutorial_1") }
    @Test fun s03_tutorial2() { render { OnboardingScreen(onDone = {}, initialPage = 1) }; capture("03_tutorial_2") }
    @Test fun s04_tutorial3() { render { OnboardingScreen(onDone = {}, initialPage = 2) }; capture("04_tutorial_3") }
    @Test fun s05_home() { render { app(AppScreen.Main) }; capture("05_home") }
    @Test fun s06_homeEmpty() { render { app(AppScreen.Main, hist = emptyList()) }; capture("06_home_empty") }

    @Test fun s07_checking() {
        val stages = LiveScanState.defaultStages().mapIndexed { i, s ->
            s.copy(status = when (i) { 0 -> ScanStageStatus.DONE; 1 -> ScanStageStatus.ACTIVE; else -> ScanStageStatus.PENDING })
        }
        val scan = LiveScanState("gcash_receipt_2.jpg", 2, 5, asset("samples/authentic.jpg"), stages)
        render { CheckingScreen(scan, 2, 5) }
        capture("07_checking")
    }

    @Test fun s08_results() { render { ResultsScreen(batch, {}, {}, {}) }; capture("08_results") }

    @Test fun s09_authentic() {
        val it = item("a", "sample_authentic.jpg", ReceiptVerdict.AUTHENTIC, 0.999f, images = true)
        render { ResultDetailScreen(it, {}, true, {}) }
        capture("09_result_authentic")
    }

    @Test fun s10_forged() {
        val it = item("f", "sample_edited.jpg", ReceiptVerdict.FORGED, 0.998f, images = true, sampleAsset = "samples/edited.jpg")
        render { ResultDetailScreen(it, {}, true, {}) }
        capture("10_result_forged")
    }

    @Test fun s11_forgedDetails() {
        val it = item("f", "sample_edited.jpg", ReceiptVerdict.FORGED, 0.998f, images = true, sampleAsset = "samples/edited.jpg")
        render { ResultDetailScreen(it, {}, true, {}) }
        rule.onNodeWithText("Details").performClick()
        capture("11_result_forged_details")
    }

    @Test fun s12_invalid() {
        val it = item("i", "Screenshot_2026-12-20.png", ReceiptVerdict.INVALID, 0f)
        render { ResultDetailScreen(it, {}, true, {}) }
        capture("12_result_not_gcash")
    }

    @Test fun s13_history() { render { app(AppScreen.Main, FgTab.HISTORY) }; capture("13_history") }
    @Test fun s14_historyEmpty() { render { app(AppScreen.Main, FgTab.HISTORY, hist = emptyList()) }; capture("14_history_empty") }

    @Config(qualifiers = "w390dp-h2500dp-xxhdpi")
    @Test fun s15_helpFull() { render { HelpScreen({}, {}, bottomPadding = androidx.compose.ui.unit.Dp(96f)) }; capture("15_help_full") }

    @Test fun s16_help() { render { app(AppScreen.Main, FgTab.HELP) }; capture("16_help") }
    @Test fun s17_homeLargeText() { render(fontScale = 1.15f) { app(AppScreen.Main) }; capture("17_home_fontscale115") }

    /** Launcher icon: full layers, circle mask, rounded-square mask and the themed (monochrome) icon. */
    @Test fun s00_launcherIcon() {
        val ctx = RuntimeEnvironment.getApplication()
        fun layer(id: Int) = requireNotNull(androidx.core.content.ContextCompat.getDrawable(ctx, id))
        val bg = layer(com.forgeguard.mobile.R.drawable.ic_launcher_background)
        val fg = layer(com.forgeguard.mobile.R.drawable.ic_launcher_foreground)
        val mono = layer(com.forgeguard.mobile.R.drawable.ic_launcher_monochrome)
        val s = 432
        val gap = 40
        val out = Bitmap.createBitmap(gap + 4 * (s + gap), s + 2 * gap, Bitmap.Config.ARGB_8888)
        val c = Canvas(out)
        c.drawColor(0xFF2A2F3A.toInt())
        fun tile(i: Int, mask: android.graphics.Path?, layers: List<android.graphics.drawable.Drawable>, base: Int? = null) {
            val t = Bitmap.createBitmap(s, s, Bitmap.Config.ARGB_8888)
            val tc = Canvas(t)
            if (base != null) tc.drawColor(base)
            layers.forEach { it.setBounds(0, 0, s, s); it.draw(tc) }
            val x = (gap + i * (s + gap)).toFloat()
            val y = gap.toFloat()
            c.save()
            c.translate(x, y)
            if (mask != null) c.clipPath(mask)
            c.drawBitmap(t, 0f, 0f, null)
            c.restore()
        }
        // The launcher shows the middle 72/108 of the layers; scale the masks to that window.
        val inset = s * 18f / 108f
        val circle = android.graphics.Path().apply { addCircle(s / 2f, s / 2f, s / 2f - inset, android.graphics.Path.Direction.CW) }
        val squircle = android.graphics.Path().apply {
            addRoundRect(inset, inset, s - inset, s - inset, s * 0.16f, s * 0.16f, android.graphics.Path.Direction.CW)
        }
        tile(0, null, listOf(bg, fg))
        tile(1, circle, listOf(bg, fg))
        tile(2, squircle, listOf(bg, fg))
        mono.setTint(0xFF0B1A3A.toInt())
        tile(3, circle, listOf(mono), base = 0xFFD5E3FF.toInt())
        val f = File(outDir, "00_launcher_icon.png")
        FileOutputStream(f).use { out.compress(Bitmap.CompressFormat.PNG, 100, it) }
        assertTrue(f.length() > 1000)
    }

    @Test fun s18_forgedLargeText() {
        val it = item("f", "sample_edited.jpg", ReceiptVerdict.FORGED, 0.998f, images = true, sampleAsset = "samples/edited.jpg")
        render(fontScale = 1.15f) { ResultDetailScreen(it, {}, true, {}) }
        capture("18_result_forged_fontscale115")
    }
}
