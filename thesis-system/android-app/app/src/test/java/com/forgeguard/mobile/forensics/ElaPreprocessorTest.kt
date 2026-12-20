package com.forgeguard.mobile.forensics

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class ElaPreprocessorTest {

    @Test
    fun computeElaPixels_amplifiesDifferenceAndClampsToByteRange() {
        val original = intArrayOf(
            packRgb(100, 120, 140),
            packRgb(255, 10, 0)
        )
        val resaved = intArrayOf(
            packRgb(98, 123, 140),
            packRgb(200, 50, 5)
        )

        val ela = ElaPreprocessor.computeElaPixels(original, resaved, scale = 15.0f)

        assertEquals(30, red(ela[0]))   // |100 - 98| * 15 = 30
        assertEquals(45, green(ela[0])) // |120 - 123| * 15 = 45
        assertEquals(0, blue(ela[0]))   // |140 - 140| * 15 = 0

        assertEquals(255, red(ela[1]))   // |255 - 200| * 15 = 825 -> 255
        assertEquals(255, green(ela[1])) // |10 - 50| * 15 = 600 -> 255
        assertEquals(75, blue(ela[1]))   // |0 - 5| * 15 = 75
    }

    @Test
    fun computeElaPixels_identicalImagesProduceZeroError() {
        val pixels = IntArray(16) { packRgb(240, 248, 255) }
        val ela = ElaPreprocessor.computeElaPixels(pixels, pixels, scale = 15.0f)
        for (p in ela) {
            assertEquals(0, red(p))
            assertEquals(0, green(p))
            assertEquals(0, blue(p))
        }
    }

    @Test
    fun resizeBilinearPixels_outputsExactTargetDimensions() {
        val srcWidth = 8
        val srcHeight = 12
        val src = IntArray(srcWidth * srcHeight) { idx ->
            val x = idx % srcWidth
            val y = idx / srcWidth
            packRgb(x * 30, y * 20, 128)
        }

        val dst = ElaPreprocessor.resizeBilinearPixels(
            src = src,
            srcWidth = srcWidth,
            srcHeight = srcHeight,
            dstWidth = ElaPreprocessor.MODEL_INPUT_SIZE,
            dstHeight = ElaPreprocessor.MODEL_INPUT_SIZE
        )

        assertEquals(
            ElaPreprocessor.MODEL_INPUT_SIZE * ElaPreprocessor.MODEL_INPUT_SIZE,
            dst.size
        )
        // Corner interpolation preserves low-left / high-right monotonicity
        assertTrue(red(dst[0]) < red(dst[ElaPreprocessor.MODEL_INPUT_SIZE - 1]))
        assertTrue(green(dst[0]) < green(dst[dst.size - 1]))
    }

    @Test
    fun toNormalizedFloatTensor_mapsToExpectedShapeAndUnitRange() {
        val size = ElaPreprocessor.MODEL_INPUT_SIZE
        val pixels = IntArray(size * size) { idx ->
            when (idx % 3) {
                0 -> packRgb(0, 0, 0)
                1 -> packRgb(255, 127, 64)
                else -> packRgb(255, 255, 255)
            }
        }

        val tensor = ElaPreprocessor.toNormalizedFloatTensor(pixels, size, size)
        assertEquals(1 * size * size * 3, tensor.size)

        // First pixel: black
        assertEquals(0.0f, tensor[0], 1e-6f)
        assertEquals(0.0f, tensor[1], 1e-6f)
        assertEquals(0.0f, tensor[2], 1e-6f)

        // Second pixel: (255, 127, 64) / 255
        assertEquals(1.0f, tensor[3], 1e-6f)
        assertEquals(127f / 255f, tensor[4], 1e-5f)
        assertEquals(64f / 255f, tensor[5], 1e-5f)

        // All values strictly within [0, 1]
        assertTrue(tensor.all { it in 0.0f..1.0f })
    }

    @Test
    fun computeThermalHeatmapPixels_highlightsLocalizedAnomaly() {
        val width = 20
        val height = 20
        val n = width * height
        val original = IntArray(n) { packRgb(250, 250, 250) }
        val ela = IntArray(n) { idx ->
            val x = idx % width
            val y = idx / width
            if (x in 8..11 && y in 8..11) packRgb(240, 240, 240) else packRgb(2, 2, 2)
        }

        val result = ElaPreprocessor.computeThermalHeatmapPixels(original, ela)
        assertEquals(n, result.overlayPixels.size)
        assertTrue(result.metrics.maxPeak > 200f)
        assertTrue(result.metrics.variance > 100f)

        // Quiet background pixel remains near-white
        val quiet = result.overlayPixels[0]
        assertTrue(red(quiet) > 240 && green(quiet) > 240 && blue(quiet) > 240)

        // Anomaly pixel shifts strongly warm (red >> blue)
        val hot = result.overlayPixels[9 * width + 9]
        assertTrue("Expected warm anomaly pixel, got R=${red(hot)} G=${green(hot)} B=${blue(hot)}", red(hot) > blue(hot) + 80)
    }

    private fun packRgb(r: Int, g: Int, b: Int): Int =
        (0xFF shl 24) or ((r and 0xFF) shl 16) or ((g and 0xFF) shl 8) or (b and 0xFF)

    private fun red(p: Int): Int = (p shr 16) and 0xFF
    private fun green(p: Int): Int = (p shr 8) and 0xFF
    private fun blue(p: Int): Int = p and 0xFF
}
