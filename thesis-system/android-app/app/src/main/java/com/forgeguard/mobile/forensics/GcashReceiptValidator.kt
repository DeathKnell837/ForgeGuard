package com.forgeguard.mobile.forensics

import android.graphics.Bitmap
import com.forgeguard.mobile.model.ValidationCheckResult
import java.util.Locale
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt
import kotlin.math.sqrt

/**
 * Deterministic hard-rejection validator for downloadable GCash transaction receipts.
 * Mirrors thesis-system/preprocessing/receipt_validator.py identically using standard HSV
 * (H in [0, 360), S in [0, 1], V in [0, 1]).
 *
 * Pure pixel-array entry point is decoupled from Android Bitmap for fast JVM unit tests.
 */
object GcashReceiptValidator {

    const val REJECTION_HEADLINE = "Invalid Input: Not a Downloadable GCash Receipt"

    // Canonical numeric thresholds synced with core-ml receipt_validator.py
    const val THUMB_WIDTH = 120
    const val THUMB_MIN_HEIGHT = 20
    const val THUMB_MAX_HEIGHT = 260

    const val MIN_WIDTH = 220
    const val MIN_HEIGHT = 380
    const val MIN_ASPECT_RATIO = 0.35f // width / height
    const val MAX_ASPECT_RATIO = 0.72f // width / height

    // Standard HSV GCash blue definition
    const val BLUE_HUE_MIN = 190.0f
    const val BLUE_HUE_MAX = 240.0f
    const val BLUE_SAT_MIN = 0.35f
    const val BLUE_VAL_MIN = 0.35f
    const val BLUE_B_MINUS_R_MIN = 0.15f

    // White receipt body definition
    const val WHITE_SAT_MAX = 0.14f
    const val WHITE_VAL_MIN = 0.82f

    // Non-blue saturated hue exclusion band (allows GCash blue / cyan-blue accents)
    const val NON_BLUE_EXCLUSION_HUE_MIN = 180.0f
    const val NON_BLUE_EXCLUSION_HUE_MAX = 250.0f
    const val NON_BLUE_SAT_MIN = 0.35f
    const val NON_BLUE_VAL_MIN = 0.25f

    // Darkness thresholds
    const val DARK_VAL_MAX = 0.25f
    const val EDGE_DARK_VAL_MAX = 0.20f

    // Region bounds (fractions of thumb height/width)
    const val TOP_BAND_END = 0.25f
    const val TOP_EDGE_END = 0.04f
    const val BOT_EDGE_START = 0.96f
    const val BODY_Y_START = 0.18f
    const val BODY_Y_END = 0.80f
    const val BODY_X_START = 0.15f
    const val BODY_X_END = 0.85f
    const val SIDE_Y_START = 0.10f
    const val SIDE_Y_END = 0.80f
    const val LEFT_EDGE_END = 0.06f
    const val RIGHT_EDGE_START = 0.94f

    // Pass/fail cutoffs
    const val MIN_BLUE_RATIO = 0.18f
    const val MIN_TOP_BLUE_RATIO = 0.15f
    const val MIN_SIDE_BLUE_RATIO = 0.55f
    const val MIN_CENTER_WHITE_RATIO = 0.28f
    const val MIN_CENTER_STD = 0.04f
    const val MAX_DARK_RATIO = 0.20f
    const val MAX_TOP_EDGE_DARK_RATIO = 0.35f
    const val MAX_BOT_EDGE_DARK_RATIO = 0.35f
    const val MAX_NON_BLUE_SAT_RATIO = 0.18f

    fun validate(bitmap: Bitmap): ValidationCheckResult {
        val width = bitmap.width
        val height = bitmap.height
        val pixels = IntArray(width * height)
        bitmap.getPixels(pixels, 0, width, 0, 0, width, height)
        return validatePixels(pixels, width, height)
    }

    fun validatePixels(
        pixels: IntArray,
        width: Int,
        height: Int
    ): ValidationCheckResult {
        if (width <= 0 || height <= 0 || pixels.size != width * height) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Image has empty or mismatched dimensions.",
                checks = mapOf("width" to width.toString(), "height" to height.toString())
            )
        }

        val aspectRatio = width.toFloat() / height.toFloat()

        // Bilinear resize to canonical thumbnail preserving aspect ratio
        val thumbW = THUMB_WIDTH
        val thumbH = ((thumbW * height.toFloat()) / width.toFloat())
            .roundToInt()
            .coerceIn(THUMB_MIN_HEIGHT, THUMB_MAX_HEIGHT)
        val thumb = ElaPreprocessor.resizeBilinearPixels(
            src = pixels,
            srcWidth = width,
            srcHeight = height,
            dstWidth = thumbW,
            dstHeight = thumbH
        )

        val total = thumbW * thumbH
        val blueMask = BooleanArray(total)
        val whiteMask = BooleanArray(total)
        val edgeDarkMask = BooleanArray(total)
        val luma = FloatArray(total)

        var blueTotal = 0
        var darkTotal = 0
        var nonBlueSatTotal = 0

        for (i in 0 until total) {
            val p = thumb[i]
            val r = ((p shr 16) and 0xFF) / 255.0f
            val g = ((p shr 8) and 0xFF) / 255.0f
            val b = (p and 0xFF) / 255.0f

            val mx = max(max(r, g), b)
            val mn = min(min(r, g), b)
            val diff = mx - mn

            val hue = if (diff > 1e-6f) {
                val rawH = when (mx) {
                    r -> (60.0f * ((g - b) / diff)) % 360.0f
                    g -> 60.0f * (((b - r) / diff) + 2.0f)
                    else -> 60.0f * (((r - g) / diff) + 4.0f)
                }
                if (rawH < 0f) rawH + 360.0f else rawH
            } else {
                0.0f
            }
            val sat = if (mx > 1e-6f) diff / mx else 0.0f
            val v = mx

            luma[i] = 0.299f * r + 0.587f * g + 0.114f * b

            val isBlue = hue >= BLUE_HUE_MIN &&
                hue <= BLUE_HUE_MAX &&
                sat >= BLUE_SAT_MIN &&
                v >= BLUE_VAL_MIN &&
                (b - r) > BLUE_B_MINUS_R_MIN
            blueMask[i] = isBlue
            if (isBlue) blueTotal++

            if (sat < WHITE_SAT_MAX && v > WHITE_VAL_MIN) {
                whiteMask[i] = true
            }

            if (v < DARK_VAL_MAX) darkTotal++
            if (v < EDGE_DARK_VAL_MAX) edgeDarkMask[i] = true

            val inBlueBand = hue >= NON_BLUE_EXCLUSION_HUE_MIN && hue <= NON_BLUE_EXCLUSION_HUE_MAX
            if (sat >= NON_BLUE_SAT_MIN && v >= NON_BLUE_VAL_MIN && !inBlueBand) {
                nonBlueSatTotal++
            }
        }

        // Region boundaries matching receipt_validator.py identically
        val topEnd = max(1, (thumbH * TOP_BAND_END).toInt())
        val topEdgeEnd = max(1, (thumbH * TOP_EDGE_END).toInt())
        val botEdgeStart = min(thumbH - 1, max(0, (thumbH * BOT_EDGE_START).toInt()))
        val bodyY0 = (thumbH * BODY_Y_START).toInt()
        val bodyY1 = max(bodyY0 + 1, (thumbH * BODY_Y_END).toInt())
        val bodyX0 = (thumbW * BODY_X_START).toInt()
        val bodyX1 = max(bodyX0 + 1, (thumbW * BODY_X_END).toInt())
        val sideY0 = (thumbH * SIDE_Y_START).toInt()
        val sideY1 = max(sideY0 + 1, (thumbH * SIDE_Y_END).toInt())
        val leftX1 = max(1, (thumbW * LEFT_EDGE_END).toInt())
        val rightX0 = min(thumbW - 1, max(0, (thumbW * RIGHT_EDGE_START).toInt()))

        val blueRatio = blueTotal.toFloat() / total.toFloat()
        val darkRatio = darkTotal.toFloat() / total.toFloat()
        val nonBlueSatRatio = nonBlueSatTotal.toFloat() / total.toFloat()

        var topBlueCount = 0
        val topBlueArea = topEnd * thumbW
        for (y in 0 until topEnd) {
            val row = y * thumbW
            for (x in 0 until thumbW) {
                if (blueMask[row + x]) topBlueCount++
            }
        }
        val topBlueRatio = topBlueCount.toFloat() / max(topBlueArea, 1).toFloat()

        var leftBlueCount = 0
        var rightBlueCount = 0
        val sideH = sideY1 - sideY0
        val leftArea = sideH * leftX1
        val rightArea = sideH * (thumbW - rightX0)
        for (y in sideY0 until sideY1) {
            val row = y * thumbW
            for (x in 0 until leftX1) {
                if (blueMask[row + x]) leftBlueCount++
            }
            for (x in rightX0 until thumbW) {
                if (blueMask[row + x]) rightBlueCount++
            }
        }
        val leftSideBlue = leftBlueCount.toFloat() / max(leftArea, 1).toFloat()
        val rightSideBlue = rightBlueCount.toFloat() / max(rightArea, 1).toFloat()
        val sideBlueRatio = 0.5f * (leftSideBlue + rightSideBlue)

        var bodyWhiteCount = 0
        var bodyLumaSum = 0.0
        val bodyArea = (bodyY1 - bodyY0) * (bodyX1 - bodyX0)
        for (y in bodyY0 until bodyY1) {
            val row = y * thumbW
            for (x in bodyX0 until bodyX1) {
                val idx = row + x
                if (whiteMask[idx]) bodyWhiteCount++
                bodyLumaSum += luma[idx]
            }
        }
        val centerWhiteRatio = bodyWhiteCount.toFloat() / max(bodyArea, 1).toFloat()
        val bodyMean = bodyLumaSum / max(bodyArea, 1)
        var bodyVarSum = 0.0
        for (y in bodyY0 until bodyY1) {
            val row = y * thumbW
            for (x in bodyX0 until bodyX1) {
                val d = luma[row + x] - bodyMean
                bodyVarSum += d * d
            }
        }
        val centerStd = sqrt(bodyVarSum / max(bodyArea, 1)).toFloat()

        var topEdgeDarkCount = 0
        val topEdgeArea = topEdgeEnd * thumbW
        for (y in 0 until topEdgeEnd) {
            val row = y * thumbW
            for (x in 0 until thumbW) {
                if (edgeDarkMask[row + x]) topEdgeDarkCount++
            }
        }
        val topEdgeDarkRatio = topEdgeDarkCount.toFloat() / max(topEdgeArea, 1).toFloat()

        var botEdgeDarkCount = 0
        val botEdgeArea = (thumbH - botEdgeStart) * thumbW
        for (y in botEdgeStart until thumbH) {
            val row = y * thumbW
            for (x in 0 until thumbW) {
                if (edgeDarkMask[row + x]) botEdgeDarkCount++
            }
        }
        val botEdgeDarkRatio = botEdgeDarkCount.toFloat() / max(botEdgeArea, 1).toFloat()

        val resolutionOk = width >= MIN_WIDTH && height >= MIN_HEIGHT
        val aspectOk = aspectRatio in MIN_ASPECT_RATIO..MAX_ASPECT_RATIO
        val notDarkOk = darkRatio <= MAX_DARK_RATIO
        val topEdgeOk = topEdgeDarkRatio <= MAX_TOP_EDGE_DARK_RATIO
        val botEdgeOk = botEdgeDarkRatio <= MAX_BOT_EDGE_DARK_RATIO
        val paletteOk = nonBlueSatRatio <= MAX_NON_BLUE_SAT_RATIO
        val blueOverallOk = blueRatio >= MIN_BLUE_RATIO
        val blueHeaderOk = topBlueRatio >= MIN_TOP_BLUE_RATIO
        val sideFrameOk = sideBlueRatio >= MIN_SIDE_BLUE_RATIO
        val whiteBodyOk = centerWhiteRatio >= MIN_CENTER_WHITE_RATIO
        val contrastOk = centerStd >= MIN_CENTER_STD

        val checks = linkedMapOf(
            "resolution" to if (resolutionOk) "PASS (${width}x${height})" else "FAIL (${width}x${height})",
            "aspect_ratio" to if (aspectOk) "PASS (${fmt4(aspectRatio)})" else "FAIL (${fmt4(aspectRatio)})",
            "not_dark_image" to if (notDarkOk) "PASS (${fmtPct(darkRatio)})" else "FAIL (${fmtPct(darkRatio)})",
            "no_dark_status_bar" to if (topEdgeOk) "PASS (${fmtPct(topEdgeDarkRatio)})" else "FAIL (${fmtPct(topEdgeDarkRatio)})",
            "no_dark_nav_bar" to if (botEdgeOk) "PASS (${fmtPct(botEdgeDarkRatio)})" else "FAIL (${fmtPct(botEdgeDarkRatio)})",
            "gcash_palette_dominance" to if (paletteOk) "PASS (${fmtPct(nonBlueSatRatio)})" else "FAIL (${fmtPct(nonBlueSatRatio)})",
            "gcash_blue_overall" to if (blueOverallOk) "PASS (${fmtPct(blueRatio)})" else "FAIL (${fmtPct(blueRatio)})",
            "gcash_blue_header" to if (blueHeaderOk) "PASS (${fmtPct(topBlueRatio)})" else "FAIL (${fmtPct(topBlueRatio)})",
            "gcash_blue_side_frame" to if (sideFrameOk) "PASS (${fmtPct(sideBlueRatio)})" else "FAIL (${fmtPct(sideBlueRatio)})",
            "white_receipt_body" to if (whiteBodyOk) "PASS (${fmtPct(centerWhiteRatio)})" else "FAIL (${fmtPct(centerWhiteRatio)})",
            "receipt_content_contrast" to if (contrastOk) "PASS (${fmt4(centerStd)})" else "FAIL (${fmt4(centerStd)})"
        )

        if (!resolutionOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Image resolution (${width}x${height}) is below the minimum required size (${MIN_WIDTH}x${MIN_HEIGHT}).",
                checks = checks
            )
        }
        if (!aspectOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Image aspect ratio (${fmt2(aspectRatio)}) does not match a portrait downloadable GCash receipt (${fmt2(MIN_ASPECT_RATIO)}-${fmt2(MAX_ASPECT_RATIO)}).",
                checks = checks
            )
        }
        if (!notDarkOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Image is predominantly dark (${fmtPct(darkRatio)} dark pixels), which does not match a downloadable GCash receipt.",
                checks = checks
            )
        }
        if (!topEdgeOk || !botEdgeOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Detected dark status bar or navigation bar edges indicative of a mobile screenshot rather than a downloadable GCash receipt.",
                checks = checks
            )
        }
        if (!paletteOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Detected excessive non-GCash saturated colors (${fmtPct(nonBlueSatRatio)}), consistent with another wallet or non-receipt image.",
                checks = checks
            )
        }
        if (!blueOverallOk || !blueHeaderOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Missing characteristic GCash blue header/branding (blue=${fmtPct(blueRatio)}, header=${fmtPct(topBlueRatio)}).",
                checks = checks
            )
        }
        if (!sideFrameOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Missing downloadable GCash blue outer side frame (side_blue=${fmtPct(sideBlueRatio)}).",
                checks = checks
            )
        }
        if (!whiteBodyOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Missing bright white central receipt card (center_white=${fmtPct(centerWhiteRatio)}).",
                checks = checks
            )
        }
        if (!contrastOk) {
            return ValidationCheckResult(
                isValid = false,
                reason = "Central receipt area appears blank or lacks text contrast (std=${fmt3(centerStd)}).",
                checks = checks
            )
        }

        return ValidationCheckResult(
            isValid = true,
            reason = "Valid downloadable GCash receipt format detected.",
            checks = checks
        )
    }

    private fun fmt2(v: Float): String = String.format(Locale.US, "%.2f", v)
    private fun fmt3(v: Float): String = String.format(Locale.US, "%.3f", v)
    private fun fmt4(v: Float): String = String.format(Locale.US, "%.4f", v)
    private fun fmtPct(v: Float): String = String.format(Locale.US, "%.1f%%", v * 100f)
}
