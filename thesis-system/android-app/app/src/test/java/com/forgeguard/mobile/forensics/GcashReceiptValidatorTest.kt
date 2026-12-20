package com.forgeguard.mobile.forensics

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class GcashReceiptValidatorTest {

    @Test
    fun rejectsLowResolutionImage() {
        val w = 200
        val h = 360
        val pixels = syntheticGcashReceipt(w, h)
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(result.checks["resolution"]!!.startsWith("FAIL"))
    }

    @Test
    fun rejectsLandscapeAspectRatio() {
        val w = 800
        val h = 450
        val pixels = IntArray(w * h) { packRgb(255, 255, 255) }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(result.checks["aspect_ratio"]!!.startsWith("FAIL"))
    }

    @Test
    fun rejectsDarkScreenshot() {
        val w = 540
        val h = 1120
        val pixels = IntArray(w * h) { packRgb(18, 22, 30) }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(result.checks["not_dark_image"]!!.startsWith("FAIL"))
    }

    @Test
    fun rejectsGcashReceiptWithDarkStatusAndNavBars() {
        val w = 540
        val h = 1120
        val pixels = syntheticGcashReceipt(w, h)
        val barH = (h * 0.05).toInt()
        for (y in 0 until barH) {
            for (x in 0 until w) {
                pixels[y * w + x] = packRgb(10, 12, 16)
            }
        }
        for (y in (h - barH) until h) {
            for (x in 0 until w) {
                pixels[y * w + x] = packRgb(10, 12, 16)
            }
        }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(
            result.checks["no_dark_status_bar"]!!.startsWith("FAIL") ||
                result.checks["no_dark_nav_bar"]!!.startsWith("FAIL")
        )
    }

    @Test
    fun rejectsSolidWhiteBlankPage() {
        val w = 540
        val h = 1120
        val pixels = IntArray(w * h) { packRgb(255, 255, 255) }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
    }

    @Test
    fun rejectsOtherWalletGreenPalette() {
        val w = 540
        val h = 1120
        val pixels = IntArray(w * h) { idx ->
            val x = idx % w
            val y = idx / w
            if (y < h * 0.22 || x < w * 0.08 || x > w * 0.92) {
                packRgb(0, 177, 79) // Maya green frame
            } else {
                packRgb(255, 255, 255)
            }
        }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(result.checks["gcash_palette_dominance"]!!.startsWith("FAIL"))
    }

    @Test
    fun rejectsBlankBlueFramedCardWithoutTextContrast() {
        val w = 540
        val h = 1120
        val pixels = IntArray(w * h) { idx ->
            val x = idx % w
            val y = idx / w
            when {
                y < h * 0.14 || y > h * 0.90 -> packRgb(0, 125, 254)
                x < w * 0.08 || x > w * 0.92 -> packRgb(0, 125, 254)
                else -> packRgb(255, 255, 255)
            }
        }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(result.checks["receipt_content_contrast"]!!.startsWith("FAIL"))
    }

    @Test
    fun rejectsReceiptWithoutBlueSideFrame() {
        val w = 540
        val h = 1120
        val pixels = IntArray(w * h) { idx ->
            val y = idx / w
            when {
                y < h * 0.20 -> packRgb(0, 125, 254)
                y % 40 in 0..8 -> packRgb(60, 70, 85)
                else -> packRgb(255, 255, 255)
            }
        }
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertFalse(result.isValid)
        assertTrue(result.checks["gcash_blue_side_frame"]!!.startsWith("FAIL"))
    }

    @Test
    fun acceptsSyntheticDownloadableGcashReceipt() {
        val w = 540
        val h = 1120
        val pixels = syntheticGcashReceipt(w, h)
        val result = GcashReceiptValidator.validatePixels(pixels, w, h)
        assertTrue(
            "Expected valid downloadable GCash receipt, got: ${result.reason} ${result.checks}",
            result.isValid
        )
    }

    private fun syntheticGcashReceipt(w: Int, h: Int): IntArray {
        val out = IntArray(w * h)
        for (y in 0 until h) {
            for (x in 0 until w) {
                val inBlueFrame = y < h * 0.14 || y > h * 0.88 || x < w * 0.08 || x > w * 0.92
                val isTextLine = y in (h * 0.24).toInt()..(h * 0.76).toInt() &&
                    x in (w * 0.18).toInt()..(w * 0.82).toInt() &&
                    ((y % 64) in 0..10)
                out[y * w + x] = when {
                    inBlueFrame -> packRgb(0, 125, 254) // GCash blue (#007DFE)
                    isTextLine -> packRgb(70, 80, 95)   // Crisp receipt text contrast
                    else -> packRgb(255, 255, 255)      // White card body
                }
            }
        }
        return out
    }

    private fun packRgb(r: Int, g: Int, b: Int): Int =
        (0xFF shl 24) or ((r and 0xFF) shl 16) or ((g and 0xFF) shl 8) or (b and 0xFF)
}
