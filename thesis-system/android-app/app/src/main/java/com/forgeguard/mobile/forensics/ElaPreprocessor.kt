package com.forgeguard.mobile.forensics

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import com.forgeguard.mobile.model.ElaMetrics
import java.io.ByteArrayOutputStream
import kotlin.math.abs
import kotlin.math.floor
import kotlin.math.max
import kotlin.math.roundToInt

/**
 * Error Level Analysis (ELA) preprocessor aligned with ForgeGuard thesis methodology:
 * 1. Re-compress source image to JPEG at quality Q = 90.
 * 2. Compute per-channel pixel-wise absolute difference vs original.
 * 3. Amplify residual difference by fixed scale factor 15.0x (clamped to [0, 255]).
 * 4. Bilinearly resize to 224 x 224 and normalize RGB channels to [0.0, 1.0] Float32 tensor
 *    with shape [1, 224, 224, 3].
 * 5. Build thermal tamper heatmap overlay using 25th / 99.5th percentile noise normalization.
 *
 * Pure pixel-array functions are kept free of Android Bitmap APIs for deterministic JVM tests.
 */
object ElaPreprocessor {

    const val DEFAULT_JPEG_QUALITY = 90
    const val DEFAULT_SCALE = 15.0f
    const val MODEL_INPUT_SIZE = 224

    data class ElaArtifacts(
        val elaBitmap: Bitmap,
        val heatmapBitmap: Bitmap,
        val inputTensor: FloatArray,
        val metrics: ElaMetrics
    )

    data class PixelHeatmapResult(
        val overlayPixels: IntArray,
        val metrics: ElaMetrics
    )

    /**
     * Full on-device ELA pipeline for an Android Bitmap.
     * Caller owns the returned Bitmaps and should recycle them when clearing ephemeral state.
     */
    fun process(
        source: Bitmap,
        quality: Int = DEFAULT_JPEG_QUALITY,
        scale: Float = DEFAULT_SCALE,
        targetSize: Int = MODEL_INPUT_SIZE
    ): ElaArtifacts {
        val rgbSource = if (source.config == Bitmap.Config.ARGB_8888) {
            source
        } else {
            source.copy(Bitmap.Config.ARGB_8888, false)
        }

        val width = rgbSource.width
        val height = rgbSource.height

        // 1. Re-compress to JPEG at Q=90 in memory
        val jpegStream = ByteArrayOutputStream()
        rgbSource.compress(Bitmap.CompressFormat.JPEG, quality, jpegStream)
        val jpegBytes = jpegStream.toByteArray()
        val resaved = BitmapFactory.decodeByteArray(
            jpegBytes,
            0,
            jpegBytes.size,
            BitmapFactory.Options().apply { inPreferredConfig = Bitmap.Config.ARGB_8888 }
        ) ?: throw IllegalStateException("Failed to decode re-compressed JPEG buffer for ELA")

        val origPixels = IntArray(width * height)
        val resavedPixels = IntArray(width * height)
        rgbSource.getPixels(origPixels, 0, width, 0, 0, width, height)
        resaved.getPixels(resavedPixels, 0, width, 0, 0, width, height)

        if (rgbSource !== source) {
            rgbSource.recycle()
        }
        resaved.recycle()

        // 2-3. Compute amplified ELA residual pixels
        val elaPixels = computeElaPixels(origPixels, resavedPixels, scale)

        // 4. Resize bilinearly to 224x224 and normalize to [0, 1] Float32 RGB tensor
        val resizedElaPixels = resizeBilinearPixels(
            src = elaPixels,
            srcWidth = width,
            srcHeight = height,
            dstWidth = targetSize,
            dstHeight = targetSize
        )
        val tensor = toNormalizedFloatTensor(resizedElaPixels, targetSize, targetSize)

        // 5. Compute thermal tamper heatmap overlay
        val heatmapResult = computeThermalHeatmapPixels(origPixels, elaPixels)

        val elaBitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        elaBitmap.setPixels(elaPixels, 0, width, 0, 0, width, height)

        val heatmapBitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        heatmapBitmap.setPixels(heatmapResult.overlayPixels, 0, width, 0, 0, width, height)

        return ElaArtifacts(
            elaBitmap = elaBitmap,
            heatmapBitmap = heatmapBitmap,
            inputTensor = tensor,
            metrics = heatmapResult.metrics
        )
    }

    /**
     * Pure JVM-testable per-pixel ELA calculation matching PIL ImageChops.difference +
     * ImageEnhance.Brightness(scale).
     */
    fun computeElaPixels(
        originalPixels: IntArray,
        resavedPixels: IntArray,
        scale: Float = DEFAULT_SCALE
    ): IntArray {
        require(originalPixels.size == resavedPixels.size) {
            "Pixel buffers must have identical sizes (${originalPixels.size} vs ${resavedPixels.size})"
        }
        val out = IntArray(originalPixels.size)
        for (i in originalPixels.indices) {
            val o = originalPixels[i]
            val r = resavedPixels[i]

            val dR = abs(((o shr 16) and 0xFF) - ((r shr 16) and 0xFF))
            val dG = abs(((o shr 8) and 0xFF) - ((r shr 8) and 0xFF))
            val dB = abs((o and 0xFF) - (r and 0xFF))

            val eR = (dR * scale).roundToInt().coerceIn(0, 255)
            val eG = (dG * scale).roundToInt().coerceIn(0, 255)
            val eB = (dB * scale).roundToInt().coerceIn(0, 255)

            out[i] = (0xFF shl 24) or (eR shl 16) or (eG shl 8) or eB
        }
        return out
    }

    /**
     * Pure JVM-testable bilinear resize matching PIL Image.Resampling.BILINEAR behavior.
     */
    fun resizeBilinearPixels(
        src: IntArray,
        srcWidth: Int,
        srcHeight: Int,
        dstWidth: Int,
        dstHeight: Int
    ): IntArray {
        require(srcWidth > 0 && srcHeight > 0 && dstWidth > 0 && dstHeight > 0) {
            "Image dimensions must be positive"
        }
        require(src.size == srcWidth * srcHeight) {
            "Source buffer size ${src.size} does not match ${srcWidth}x${srcHeight}"
        }

        if (srcWidth == dstWidth && srcHeight == dstHeight) {
            return src.copyOf()
        }

        val dst = IntArray(dstWidth * dstHeight)
        val xScale = srcWidth.toFloat() / dstWidth.toFloat()
        val yScale = srcHeight.toFloat() / dstHeight.toFloat()

        for (y in 0 until dstHeight) {
            val srcY = ((y + 0.5f) * yScale - 0.5f).coerceIn(0f, (srcHeight - 1).toFloat())
            val y0 = floor(srcY).toInt()
            val y1 = (y0 + 1).coerceAtMost(srcHeight - 1)
            val fy = srcY - y0
            val wy0 = 1f - fy

            val row0 = y0 * srcWidth
            val row1 = y1 * srcWidth
            val dstRow = y * dstWidth

            for (x in 0 until dstWidth) {
                val srcX = ((x + 0.5f) * xScale - 0.5f).coerceIn(0f, (srcWidth - 1).toFloat())
                val x0 = floor(srcX).toInt()
                val x1 = (x0 + 1).coerceAtMost(srcWidth - 1)
                val fx = srcX - x0
                val wx0 = 1f - fx

                val p00 = src[row0 + x0]
                val p10 = src[row0 + x1]
                val p01 = src[row1 + x0]
                val p11 = src[row1 + x1]

                val r = interpolateChannel(
                    (p00 shr 16) and 0xFF,
                    (p10 shr 16) and 0xFF,
                    (p01 shr 16) and 0xFF,
                    (p11 shr 16) and 0xFF,
                    wx0, fx, wy0, fy
                )
                val g = interpolateChannel(
                    (p00 shr 8) and 0xFF,
                    (p10 shr 8) and 0xFF,
                    (p01 shr 8) and 0xFF,
                    (p11 shr 8) and 0xFF,
                    wx0, fx, wy0, fy
                )
                val b = interpolateChannel(
                    p00 and 0xFF,
                    (p10 and 0xFF),
                    (p01 and 0xFF),
                    (p11 and 0xFF),
                    wx0, fx, wy0, fy
                )
                dst[dstRow + x] = (0xFF shl 24) or (r shl 16) or (g shl 8) or b
            }
        }
        return dst
    }

    private fun interpolateChannel(
        c00: Int,
        c10: Int,
        c01: Int,
        c11: Int,
        wx0: Float,
        wx1: Float,
        wy0: Float,
        wy1: Float
    ): Int {
        val top = c00 * wx0 + c10 * wx1
        val bottom = c01 * wx0 + c11 * wx1
        return (top * wy0 + bottom * wy1).roundToInt().coerceIn(0, 255)
    }

    /**
     * Converts ARGB pixels into a flat NHWC Float32 RGB tensor [1, height, width, 3]
     * normalized strictly to [0.0f, 1.0f].
     */
    fun toNormalizedFloatTensor(
        pixels: IntArray,
        width: Int = MODEL_INPUT_SIZE,
        height: Int = MODEL_INPUT_SIZE
    ): FloatArray {
        require(pixels.size == width * height) {
            "Pixel count ${pixels.size} must equal ${width * height}"
        }
        val tensor = FloatArray(width * height * 3)
        var outIdx = 0
        for (pixel in pixels) {
            tensor[outIdx++] = ((pixel shr 16) and 0xFF) / 255.0f
            tensor[outIdx++] = ((pixel shr 8) and 0xFF) / 255.0f
            tensor[outIdx++] = (pixel and 0xFF) / 255.0f
        }
        return tensor
    }

    /**
     * Generates a dynamic thermal tamper heatmap overlay over the original image pixels.
     * Mirrors ForgeGuard's web forensic heatmap: quiet regions stay natural/clean while
     * high-residual regions glow vivid orange-red.
     */
    fun computeThermalHeatmapPixels(
        originalPixels: IntArray,
        elaPixels: IntArray
    ): PixelHeatmapResult {
        require(originalPixels.size == elaPixels.size) {
            "Original and ELA pixel arrays must match in length"
        }
        val n = elaPixels.size
        if (n == 0) {
            return PixelHeatmapResult(
                overlayPixels = IntArray(0),
                metrics = ElaMetrics(0f, 0f, 0f, 0f)
            )
        }

        val histogram = IntArray(256)
        val gray = FloatArray(n)
        var sum = 0.0
        var maxVal = 0f

        for (i in 0 until n) {
            val p = elaPixels[i]
            val r = (p shr 16) and 0xFF
            val g = (p shr 8) and 0xFF
            val b = p and 0xFF
            val lum = (0.299f * r + 0.587f * g + 0.114f * b).coerceIn(0f, 255f)
            gray[i] = lum
            val bin = lum.roundToInt().coerceIn(0, 255)
            histogram[bin]++
            sum += lum
            if (lum > maxVal) maxVal = lum
        }

        val mean = (sum / n).toFloat()
        var varSum = 0.0
        for (lum in gray) {
            val diff = lum - mean
            varSum += diff * diff
        }
        val variance = (varSum / n).toFloat()

        val p25 = percentileFromHistogram(histogram, n, 0.25)
        val p995 = percentileFromHistogram(histogram, n, 0.995)
        val span = max(p995 - p25, 1.0f)

        val overlay = IntArray(n)
        for (i in 0 until n) {
            val norm = ((gray[i] - p25) / span).coerceIn(0f, 1f)
            val hr = ((norm - 0.20f) * 2.2f).coerceIn(0f, 1f) * 255f
            val hg = (1.2f - abs(norm - 0.50f) * 2.5f).coerceIn(0f, 1f) * 255f
            val hb = ((0.45f - norm) * 2.5f).coerceIn(0f, 1f) * 255f
            val alpha = ((norm - 0.18f) * 1.6f).coerceIn(0f, 0.70f)
            val invAlpha = 1f - alpha

            val orig = originalPixels[i]
            val oR = (orig shr 16) and 0xFF
            val oG = (orig shr 8) and 0xFF
            val oB = orig and 0xFF

            val outR = (oR * invAlpha + hr * alpha).roundToInt().coerceIn(0, 255)
            val outG = (oG * invAlpha + hg * alpha).roundToInt().coerceIn(0, 255)
            val outB = (oB * invAlpha + hb * alpha).roundToInt().coerceIn(0, 255)

            overlay[i] = (0xFF shl 24) or (outR shl 16) or (outG shl 8) or outB
        }

        val discontinuity = (p995 - p25) / (mean + 1e-6f)
        return PixelHeatmapResult(
            overlayPixels = overlay,
            metrics = ElaMetrics(
                meanError = mean,
                variance = variance,
                maxPeak = maxVal,
                discontinuity = discontinuity
            )
        )
    }

    private fun percentileFromHistogram(histogram: IntArray, total: Int, fraction: Double): Float {
        val target = (total * fraction).coerceIn(0.0, total.toDouble())
        var cumulative = 0
        for (i in histogram.indices) {
            cumulative += histogram[i]
            if (cumulative >= target) {
                return i.toFloat()
            }
        }
        return 255f
    }
}
