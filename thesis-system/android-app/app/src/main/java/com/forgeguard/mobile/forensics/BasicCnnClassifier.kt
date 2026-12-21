package com.forgeguard.mobile.forensics

import android.content.Context
import android.content.res.AssetFileDescriptor
import com.forgeguard.mobile.model.ClassificationResult
import com.forgeguard.mobile.model.ElaMetrics
import com.forgeguard.mobile.model.ReceiptVerdict
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.tensorflow.lite.Interpreter
import java.io.FileInputStream
import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.nio.MappedByteBuffer
import java.nio.channels.FileChannel
import kotlin.math.max

/**
 * On-device LiteRT (TensorFlow Lite) inference engine for the winning SOP 5 model:
 * Basic CNN (basic_cnn.tflite).
 *
 * Strictly offline, single-model deployment (no MobileNetV2, no ResNet50, no cloud APIs).
 * Decision threshold: probability >= 0.50 -> FORGED, < 0.50 -> AUTHENTIC.
 */
class BasicCnnClassifier(
    private val context: Context,
    private val modelAssetPath: String = DEFAULT_MODEL_ASSET
) : AutoCloseable {

    private var interpreter: Interpreter? = null

    @Synchronized
    private fun getOrCreateInterpreter(): Interpreter {
        interpreter?.let { return it }
        val modelBuffer = loadModelFile(context, modelAssetPath)
        val options = Interpreter.Options().apply {
            setNumThreads(4)
        }
        return Interpreter(modelBuffer, options).also {
            interpreter = it
        }
    }

    suspend fun classify(
        inputTensor: FloatArray,
        elaMetrics: ElaMetrics
    ): ClassificationResult = withContext(Dispatchers.Default) {
        val expectedLength = ElaPreprocessor.MODEL_INPUT_SIZE * ElaPreprocessor.MODEL_INPUT_SIZE * 3
        require(inputTensor.size == expectedLength) {
            "Expected input tensor length $expectedLength, received ${inputTensor.size}"
        }

        val engine = getOrCreateInterpreter()

        val inputBuffer = ByteBuffer.allocateDirect(expectedLength * Float.SIZE_BYTES).apply {
            order(ByteOrder.nativeOrder())
            asFloatBuffer().put(inputTensor)
            rewind()
        }

        val outputShape = engine.getOutputTensor(0).shape()
        val outputUnits = if (outputShape.size >= 2) outputShape[1] else 1
        val output = Array(1) { FloatArray(outputUnits) }

        val runtime = Runtime.getRuntime()
        val memBefore = (runtime.totalMemory() - runtime.freeMemory()).toDouble() / (1024.0 * 1024.0)
        val startNs = System.nanoTime()

        engine.run(inputBuffer, output)

        val elapsedMs = (System.nanoTime() - startNs) / 1_000_000.0
        val memAfter = (runtime.totalMemory() - runtime.freeMemory()).toDouble() / (1024.0 * 1024.0)
        val activeMemMb = max(memAfter, memBefore)

        val rawProb = if (outputUnits == 1) {
            output[0][0].coerceIn(0f, 1f)
        } else {
            // Two-class softmax fallback where index 1 represents Forged
            output[0][1].coerceIn(0f, 1f)
        }

        val isForged = rawProb >= FORGED_THRESHOLD
        val verdict = if (isForged) ReceiptVerdict.FORGED else ReceiptVerdict.AUTHENTIC
        val confidence = if (isForged) rawProb else (1.0f - rawProb)

        ClassificationResult(
            verdict = verdict,
            rawForgedProbability = rawProb,
            confidence = confidence.coerceIn(0f, 1f),
            latencyMs = elapsedMs,
            memoryUsedMb = activeMemMb,
            elaMetrics = elaMetrics,
            modelName = "Basic CNN (SOP 5 Winner)"
        )
    }

    /**
     * Raw forged probability for a 224x224x3 tensor, used to explain a FORGED verdict
     * (see [ForgeryReasons.rankFields]). Same model and preprocessing as [classify].
     */
    @Synchronized
    fun score(inputTensor: FloatArray): Float {
        val engine = getOrCreateInterpreter()
        val buffer = ByteBuffer.allocateDirect(inputTensor.size * Float.SIZE_BYTES).apply {
            order(ByteOrder.nativeOrder())
            asFloatBuffer().put(inputTensor)
            rewind()
        }
        val outputShape = engine.getOutputTensor(0).shape()
        val units = if (outputShape.size >= 2) outputShape[1] else 1
        val output = Array(1) { FloatArray(units) }
        engine.run(buffer, output)
        return (if (units == 1) output[0][0] else output[0][1]).coerceIn(0f, 1f)
    }

    @Synchronized
    override fun close() {
        interpreter?.close()
        interpreter = null
    }

    private fun loadModelFile(context: Context, assetPath: String): MappedByteBuffer {
        val afd: AssetFileDescriptor = context.assets.openFd(assetPath)
        FileInputStream(afd.fileDescriptor).use { inputStream ->
            val fileChannel = inputStream.channel
            return fileChannel.map(
                FileChannel.MapMode.READ_ONLY,
                afd.startOffset,
                afd.declaredLength
            )
        }
    }

    companion object {
        const val DEFAULT_MODEL_ASSET = "basic_cnn.tflite"
        const val FORGED_THRESHOLD = 0.50f
    }
}
