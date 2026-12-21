package com.forgeguard.mobile.forensics

import android.content.Context
import org.tensorflow.lite.Interpreter
import java.io.FileInputStream
import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.nio.channels.FileChannel

/**
 * Line-strip Basic CNN (strip_cnn.tflite): scores full-detail ELA strips of single receipt lines,
 * so careful edits that vanish in the 224x224 whole-receipt view are still seen.
 * Optional: if the asset isn't bundled, [isAvailable] is false and the app uses the whole-receipt model only.
 */
class StripClassifier(private val context: Context, private val assetPath: String = ASSET) : AutoCloseable {

    private var interpreter: Interpreter? = null

    val isAvailable: Boolean by lazy { runCatching { context.assets.list("")?.contains(assetPath) == true }.getOrDefault(false) }

    @Synchronized
    private fun engine(): Interpreter = interpreter ?: run {
        val afd = context.assets.openFd(assetPath)
        val buffer = FileInputStream(afd.fileDescriptor).use {
            it.channel.map(FileChannel.MapMode.READ_ONLY, afd.startOffset, afd.declaredLength)
        }
        Interpreter(buffer, Interpreter.Options().apply { setNumThreads(4) }).also { interpreter = it }
    }

    /** Forged probability for one strip tensor of [ForgeryReasons.STRIP_H] x [ForgeryReasons.STRIP_W] x 3. */
    @Synchronized
    fun score(strip: FloatArray): Float {
        val buffer = ByteBuffer.allocateDirect(strip.size * Float.SIZE_BYTES).apply {
            order(ByteOrder.nativeOrder()); asFloatBuffer().put(strip); rewind()
        }
        val out = Array(1) { FloatArray(1) }
        engine().run(buffer, out)
        return out[0][0].coerceIn(0f, 1f)
    }

    @Synchronized
    override fun close() {
        interpreter?.close()
        interpreter = null
    }

    companion object {
        const val ASSET = "strip_cnn.tflite"

        /** A strip at or above this score marks the receipt FORGED (chosen on the held-out test split). */
        const val THRESHOLD = 0.5f
    }
}
