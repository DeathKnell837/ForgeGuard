package com.forgeguard.mobile.ui

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Shader
import android.graphics.drawable.ColorDrawable
import android.os.Looper
import androidx.activity.ComponentActivity
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.dp
import androidx.core.view.drawToBitmap
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.AnalyzedReceiptItem
import com.forgeguard.mobile.model.ClassificationResult
import com.forgeguard.mobile.model.ElaMetrics
import com.forgeguard.mobile.model.LiveScanState
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.model.ScanStageState
import com.forgeguard.mobile.model.ScanStageStatus
import com.forgeguard.mobile.model.ValidationCheckResult
import com.forgeguard.mobile.ui.theme.ForgeGuardTheme
import org.junit.Assert.assertEquals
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
class ForgeGuardUiScreenshotTest {

    @get:Rule
    val composeRule = createAndroidComposeRule<ComponentActivity>()

    private val screenshotDir: File
        get() = File("build/outputs/screenshots").apply { mkdirs() }

    private val artifactDir = File("C:\\Users\\USER\\.gemini\\antigravity\\brain\\05951ba0-a4a4-4618-9d0c-a988fad87dd2")

    private fun renderApp(
        state: AnalyzeUiState,
        initialDestination: ForgeGuardDestination = ForgeGuardDestination.ANALYZE,
        reducedMotionOverride: Boolean? = true,
        fontScale: Float? = null,
        onClearResults: () -> Unit = {}
    ) {
        composeRule.activityRule.scenario.onActivity { activity ->
            activity.window.setBackgroundDrawable(ColorDrawable(0xFF0A101F.toInt()))
        }
        composeRule.setContent {
            val baseDensity = LocalDensity.current
            val effectiveDensity = if (fontScale != null) {
                Density(density = baseDensity.density, fontScale = fontScale)
            } else {
                baseDensity
            }
            CompositionLocalProvider(LocalDensity provides effectiveDensity) {
                ForgeGuardTheme(reducedMotionOverride = reducedMotionOverride) {
                    ForgeGuardApp(
                        state = state,
                        initialDestination = initialDestination,
                        onSelectMultiple = {},
                        onSelectSingle = {},
                        onSelectSample = {},
                        onClearResults = onClearResults
                    )
                }
            }
        }
        composeRule.waitForIdle()
        Shadows.shadowOf(Looper.getMainLooper()).idle()
    }

    private fun captureScreenshot(fileName: String) {
        composeRule.waitForIdle()
        Shadows.shadowOf(Looper.getMainLooper()).idle()
        var captured: Bitmap? = null
        composeRule.activityRule.scenario.onActivity { activity ->
            val decor = activity.window.decorView
            if (decor.width == 0 || decor.height == 0) {
                val dm = activity.resources.displayMetrics
                decor.measure(
                    android.view.View.MeasureSpec.makeMeasureSpec(dm.widthPixels, android.view.View.MeasureSpec.EXACTLY),
                    android.view.View.MeasureSpec.makeMeasureSpec(dm.heightPixels, android.view.View.MeasureSpec.EXACTLY)
                )
                decor.layout(0, 0, dm.widthPixels, dm.heightPixels)
            }
            captured = decor.drawToBitmap(Bitmap.Config.ARGB_8888)
        }
        val bitmap = requireNotNull(captured) { "Failed to capture bitmap for $fileName" }
        assertTrue("Screenshot $fileName must have non-zero width", bitmap.width > 0)
        assertTrue("Screenshot $fileName must have non-zero height", bitmap.height > 0)

        val outFile = File(screenshotDir, fileName)
        FileOutputStream(outFile).use { stream ->
            bitmap.compress(Bitmap.CompressFormat.PNG, 100, stream)
        }
        assertTrue("Screenshot file was not written: ${outFile.absolutePath}", outFile.exists() && outFile.length() > 1000L)

        if (artifactDir.exists()) {
            val copyFile = File(artifactDir, fileName)
            outFile.copyTo(copyFile, overwrite = true)
        }
    }

    private fun assertAllInteractiveNodesMinHeight(label: String, fontScale: Float? = null) {
        val nodes = composeRule.onAllNodes(hasClickAction(), useUnmergedTree = false)
            .fetchSemanticsNodes()
        assertTrue("$label should have interactive nodes", nodes.isNotEmpty())
        val density = Density(
            density = composeRule.density.density,
            fontScale = fontScale ?: composeRule.density.fontScale
        )
        val failures = mutableListOf<String>()
        nodes.forEach { node ->
            val measuredHeightPx = node.size.height.toFloat()
            val measuredWidthPx = node.size.width.toFloat()
            if (measuredHeightPx > 0f && measuredWidthPx > 0f) {
                val heightDp = with(density) { measuredHeightPx.toDp() }
                if (heightDp < 47.5.dp) {
                    val text = node.config.getOrElseNullable(SemanticsProperties.Text) { null }
                        ?.joinToString(" ") { it.text }
                        ?: node.config.getOrElseNullable(SemanticsProperties.ContentDescription) { null }
                            ?.joinToString(" ")
                        ?: "node-${node.id}"
                    failures += "$text height=${heightDp.value}dp"
                }
            }
        }
        assertTrue(
            "$label has tap targets below 48dp: ${failures.joinToString(", ")}",
            failures.isEmpty()
        )
    }

    private fun loadSampleOrSynthetic(assetPath: String, width: Int = 540, height: Int = 1120): Bitmap {
        val loaded = runCatching {
            RuntimeEnvironment.getApplication().assets.open(assetPath).use { input ->
                BitmapFactory.decodeStream(input)
            }
        }.getOrNull()
        if (loaded != null) return loaded

        val bmp = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        canvas.drawColor(Color.rgb(245, 248, 255))
        val headerPaint = Paint().apply { color = Color.rgb(0, 125, 254) }
        canvas.drawRect(0f, 0f, width.toFloat(), height * 0.22f, headerPaint)
        val linePaint = Paint().apply {
            color = Color.rgb(180, 194, 220)
            strokeWidth = 10f
            isAntiAlias = true
        }
        for (i in 0..8) {
            val y = height * (0.30f + i * 0.065f)
            canvas.drawLine(width * 0.12f, y, width * 0.88f, y, linePaint)
        }
        return bmp
    }

    private fun createSyntheticElaBitmap(width: Int = 540, height: Int = 1120): Bitmap {
        val bmp = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        canvas.drawColor(Color.rgb(10, 14, 24))
        val paint = Paint(Paint.ANTI_ALIAS_FLAG)
        paint.color = Color.rgb(55, 85, 130)
        for (i in 0..10) {
            val y = height * (0.20f + i * 0.06f)
            canvas.drawRect(width * 0.10f, y, width * 0.90f, y + 8f, paint)
        }
        paint.color = Color.rgb(245, 250, 255)
        canvas.drawRect(width * 0.18f, height * 0.42f, width * 0.82f, height * 0.50f, paint)
        paint.color = Color.rgb(190, 230, 255)
        canvas.drawRect(width * 0.22f, height * 0.62f, width * 0.78f, height * 0.66f, paint)
        return bmp
    }

    private fun createSyntheticHeatmapBitmap(width: Int = 540, height: Int = 1120): Bitmap {
        val bmp = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        val bgPaint = Paint().apply {
            shader = LinearGradient(
                0f, 0f, 0f, height.toFloat(),
                intArrayOf(Color.rgb(12, 24, 90), Color.rgb(20, 75, 145), Color.rgb(12, 24, 90)),
                null,
                Shader.TileMode.CLAMP
            )
        }
        canvas.drawRect(0f, 0f, width.toFloat(), height.toFloat(), bgPaint)
        val hotPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.argb(220, 255, 70, 50)
        }
        canvas.drawRoundRect(width * 0.16f, height * 0.41f, width * 0.84f, height * 0.51f, 24f, 24f, hotPaint)
        val corePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.argb(230, 255, 230, 75)
        }
        canvas.drawRoundRect(width * 0.26f, height * 0.43f, width * 0.74f, height * 0.49f, 16f, 16f, corePaint)
        return bmp
    }

    private fun sampleAuthenticItem() = AnalyzedReceiptItem(
        id = "test-auth",
        displayName = "sample_authentic.jpg",
        width = 1080,
        height = 2240,
        isSample = true,
        validation = ValidationCheckResult(
            isValid = true,
            reason = "Valid downloadable GCash receipt format detected."
        ),
        classification = ClassificationResult(
            verdict = ReceiptVerdict.AUTHENTIC,
            rawForgedProbability = 0.03f,
            confidence = 0.97f,
            latencyMs = 42.6,
            memoryUsedMb = 28.4,
            elaMetrics = ElaMetrics(
                meanError = 4.2f,
                variance = 38.6f,
                maxPeak = 92.0f,
                discontinuity = 4.8f
            )
        )
    )

    private fun sampleForgedItem(withBitmaps: Boolean = false) = AnalyzedReceiptItem(
        id = "test-forged",
        displayName = "sample_edited.jpg",
        width = 1080,
        height = 2240,
        isSample = true,
        validation = ValidationCheckResult(
            isValid = true,
            reason = "Valid downloadable GCash receipt format detected."
        ),
        classification = ClassificationResult(
            verdict = ReceiptVerdict.FORGED,
            rawForgedProbability = 0.998f,
            confidence = 0.998f,
            latencyMs = 44.1,
            memoryUsedMb = 29.1,
            elaMetrics = ElaMetrics(
                meanError = 11.7f,
                variance = 214.5f,
                maxPeak = 248.0f,
                discontinuity = 14.3f
            )
        ),
        originalBitmap = if (withBitmaps) loadSampleOrSynthetic("samples/edited.jpg") else null,
        elaBitmap = if (withBitmaps) createSyntheticElaBitmap() else null,
        heatmapBitmap = if (withBitmaps) createSyntheticHeatmapBitmap() else null
    )

    private fun sampleInvalidItem() = AnalyzedReceiptItem(
        id = "test-invalid",
        displayName = "phone_screenshot.png",
        width = 1080,
        height = 2400,
        isSample = false,
        validation = ValidationCheckResult(
            isValid = false,
            reason = "Detected dark status bar or navigation bar edges indicative of a mobile screenshot rather than a downloadable GCash receipt.",
            checks = mapOf(
                "resolution" to "PASS (1080x2400)",
                "aspect_ratio" to "PASS (0.4500)",
                "no_dark_status_bar" to "FAIL (94.2%)",
                "no_dark_nav_bar" to "FAIL (88.5%)"
            )
        ),
        classification = null
    )

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture01_home_390() {
        renderApp(state = AnalyzeUiState())

        composeRule.onNodeWithText("Is this receipt real?").assertIsDisplayed()
        composeRule.onNodeWithText("Select receipts").assertIsDisplayed()
        composeRule.onNodeWithText("1 to 10 photos at a time").assertIsDisplayed()
        composeRule.onNodeWithText("Check receipt").assertIsDisplayed()
        composeRule.onNodeWithText("Help and privacy").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("01_home_390")

        captureScreenshot("01_home_390.png")

        // Click "Help and privacy" tab -> verify Help header renders; press Back -> returns to "Check receipt"
        composeRule.onNodeWithText("Help and privacy").performClick()
        composeRule.waitForIdle()
        composeRule.onNodeWithText("How to download a receipt from GCash").assertIsDisplayed()
        composeRule.activityRule.scenario.onActivity { activity ->
            activity.onBackPressedDispatcher.onBackPressed()
        }
        composeRule.waitForIdle()
        composeRule.onNodeWithText("Is this receipt real?").assertIsDisplayed()
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture02_forged_390() {
        var clearedCount = 0
        renderApp(
            state = AnalyzeUiState(items = listOf(sampleForgedItem(), sampleAuthenticItem())),
            onClearResults = { clearedCount++ }
        )

        composeRule.onNodeWithText("Checked privately on your phone. Nothing is saved.").assertIsDisplayed()
        composeRule.onNodeWithText(
            "Do not release items yet. Always verify the balance inside your GCash app before releasing items."
        ).performScrollTo().assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("02_forged_390")

        captureScreenshot("02_forged_390.png")

        // Click collapsed sample_authentic.jpg row -> verify it expands and reveals authentic message box
        composeRule.onNodeWithText("sample_authentic.jpg").performScrollTo().performClick()
        composeRule.waitForIdle()
        composeRule.onNodeWithText(
            "Nothing suspicious here. For big payments, still glance at your GCash balance before you release items."
        ).performScrollTo().assertIsDisplayed()

        // Press Back on Results screen -> invokes onClearResults()
        composeRule.activityRule.scenario.onActivity { activity ->
            activity.onBackPressedDispatcher.onBackPressed()
        }
        composeRule.waitForIdle()
        assertEquals("Back on Results screen should invoke onClearResults()", 1, clearedCount)
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture03_authentic_390() {
        renderApp(state = AnalyzeUiState(items = listOf(sampleAuthenticItem())))

        composeRule.onNodeWithText("Checked privately on your phone. Nothing is saved.").assertIsDisplayed()
        composeRule.onNodeWithText(
            "Nothing suspicious here. For big payments, still glance at your GCash balance before you release items."
        ).performScrollTo().assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("03_authentic_390")

        captureScreenshot("03_authentic_390.png")
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture04_batch_390() {
        renderApp(
            state = AnalyzeUiState(
                items = listOf(sampleAuthenticItem(), sampleForgedItem(), sampleInvalidItem())
            )
        )

        composeRule.onNodeWithText("Batch summary").assertIsDisplayed()
        composeRule.onNodeWithText("Checked privately on your phone. Nothing is saved.").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("04_batch_390")

        captureScreenshot("04_batch_390.png")

        // Expand collapsed forged row in batch triage
        composeRule.onNodeWithText("sample_edited.jpg").performScrollTo().performClick()
        composeRule.waitForIdle()
        composeRule.onNodeWithText(
            "Do not release items yet. Always verify the balance inside your GCash app before releasing items."
        ).performScrollTo().assertIsDisplayed()
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture05_invalid_390() {
        renderApp(state = AnalyzeUiState(items = listOf(sampleInvalidItem())))

        composeRule.onNodeWithText("phone_screenshot.png").assertIsDisplayed()
        composeRule.onNodeWithText("Checked privately on your phone. Nothing is saved.").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("05_invalid_390")

        captureScreenshot("05_invalid_390.png")
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture06_live_scan_390() {
        renderApp(
            state = AnalyzeUiState(
                isAnalyzing = true,
                progressCurrent = 2,
                progressTotal = 3,
                liveScan = LiveScanState(
                    activeFileName = "sample_edited.jpg",
                    currentIndex = 2,
                    totalCount = 3,
                    activeBitmap = loadSampleOrSynthetic("samples/edited.jpg"),
                    stages = listOf(
                        ScanStageState(0, "Checking GCash receipt format", ScanStageStatus.DONE, 18),
                        ScanStageState(1, "Scanning pixels for hidden edits", ScanStageStatus.ACTIVE),
                        ScanStageState(2, "Running on-device AI check", ScanStageStatus.PENDING)
                    )
                ),
                items = listOf(sampleAuthenticItem())
            )
        )

        composeRule.onNodeWithText("Checking receipt 2 of 3").assertIsDisplayed()
        composeRule.onNodeWithText("LIVE").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("06_live_scan_390")

        captureScreenshot("06_live_scan_390.png")
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun capture07_help_390() {
        renderApp(
            state = AnalyzeUiState(),
            initialDestination = ForgeGuardDestination.GUIDE_LEGAL
        )

        composeRule.onAllNodesWithText("Help and privacy").onFirst().assertIsDisplayed()
        composeRule.onNodeWithText("How to download a receipt from GCash").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("07_help_390")

        captureScreenshot("07_help_390.png")
    }

    @Test
    @Config(qualifiers = "w390dp-h1340dp-xxhdpi")
    fun capture08_forged_details_390() {
        renderApp(state = AnalyzeUiState(items = listOf(sampleForgedItem(withBitmaps = true))))

        composeRule.onNodeWithText("Inspect scan visuals & details").performScrollTo().performClick()
        composeRule.waitForIdle()
        composeRule.onAllNodesWithText("Compare").onFirst().assertIsDisplayed()
        composeRule.onAllNodesWithText("Original").onFirst().assertIsDisplayed()
        composeRule.onAllNodesWithText("Edit Scan").onFirst().assertIsDisplayed()
        composeRule.onAllNodesWithText("Highlights").onFirst().assertIsDisplayed()

        composeRule.onNodeWithText("Technical Details").performScrollTo().performClick()
        composeRule.waitForIdle()
        composeRule.onNodeWithText("Speed").assertIsDisplayed()
        composeRule.onNodeWithText("Memory").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("08_forged_details_390")

        captureScreenshot("08_forged_details_390.png")
    }

    @Test
    @Config(qualifiers = "w360dp-h800dp-xxhdpi")
    fun capture09_home_360_fs115() {
        renderApp(state = AnalyzeUiState(), fontScale = 1.15f)

        composeRule.onNodeWithText("Is this receipt real?").assertIsDisplayed()
        composeRule.onNodeWithText("Select receipts").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("09_home_360_fs115", fontScale = 1.15f)

        captureScreenshot("09_home_360_fs115.png")
    }

    @Test
    @Config(qualifiers = "w360dp-h844dp-xxhdpi")
    fun capture10_forged_360_fs115() {
        renderApp(
            state = AnalyzeUiState(items = listOf(sampleForgedItem(), sampleAuthenticItem())),
            fontScale = 1.15f
        )

        composeRule.onNodeWithText(
            "Do not release items yet. Always verify the balance inside your GCash app before releasing items."
        ).performScrollTo().assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("10_forged_360_fs115", fontScale = 1.15f)

        captureScreenshot("10_forged_360_fs115.png")
    }

    @Test
    @Config(qualifiers = "w360dp-h900dp-xxhdpi")
    fun capture11_batch_360_fs115() {
        renderApp(
            state = AnalyzeUiState(
                items = listOf(sampleAuthenticItem(), sampleForgedItem(), sampleInvalidItem())
            ),
            fontScale = 1.15f
        )

        composeRule.onNodeWithText("Batch summary").assertIsDisplayed()
        assertAllInteractiveNodesMinHeight("11_batch_360_fs115", fontScale = 1.15f)

        captureScreenshot("11_batch_360_fs115.png")
    }

    @Test
    @Config(qualifiers = "w390dp-h844dp-xxhdpi")
    fun verifyAnimatedModeAdvancesCleanly() {
        composeRule.mainClock.autoAdvance = false
        renderApp(
            state = AnalyzeUiState(items = listOf(sampleForgedItem())),
            reducedMotionOverride = false
        )
        composeRule.mainClock.advanceTimeBy(250L)
        composeRule.waitForIdle()
        composeRule.mainClock.advanceTimeBy(900L)
        composeRule.waitForIdle()

        composeRule.onAllNodesWithText("99.8%").onFirst().assertIsDisplayed()
        composeRule.onNodeWithText(
            "Do not release items yet. Always verify the balance inside your GCash app before releasing items."
        ).performScrollTo().assertIsDisplayed()
    }
}
