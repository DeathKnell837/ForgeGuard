package com.forgeguard.mobile.viewmodel

import android.app.Application
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.ImageDecoder
import android.net.Uri
import android.os.Build
import android.provider.OpenableColumns
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.forgeguard.mobile.forensics.BasicCnnClassifier
import com.forgeguard.mobile.forensics.ElaPreprocessor
import com.forgeguard.mobile.forensics.ForgeryReasons
import com.forgeguard.mobile.forensics.GcashReceiptValidator
import com.forgeguard.mobile.forensics.StripClassifier
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.AnalyzedReceiptItem
import com.forgeguard.mobile.model.HistoryEntry
import com.forgeguard.mobile.model.LiveScanState
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.model.ScanStageStatus
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.util.UUID

/**
 * Strictly ephemeral in-memory state holder for ForgeGuard Mobile.
 * Emits genuine real-time pipeline stages (zero fake delays).
 * Zero database, zero SharedPreferences history, zero cloud APIs.
 */
class AnalyzeViewModel(application: Application) : AndroidViewModel(application) {

    private val classifier = BasicCnnClassifier(application.applicationContext)
    private val stripClassifier = StripClassifier(application.applicationContext)

    private val _uiState = MutableStateFlow(AnalyzeUiState())
    val uiState: StateFlow<AnalyzeUiState> = _uiState.asStateFlow()

    /** Session-only history: verdicts without images, kept in memory and gone when the app closes. */
    private val _history = MutableStateFlow<List<HistoryEntry>>(emptyList())
    val history: StateFlow<List<HistoryEntry>> = _history.asStateFlow()

    private var eventCounter = 0L

    private fun recordHistory(items: List<AnalyzedReceiptItem>) {
        if (items.isEmpty()) return
        val now = System.currentTimeMillis()
        val entries = items.asReversed().map { item ->
            HistoryEntry(item.copy(originalBitmap = null, elaBitmap = null, heatmapBitmap = null), now)
        }
        _history.value = (entries + _history.value).take(MAX_HISTORY)
    }

    fun clearHistory() {
        _history.value = emptyList()
    }

    fun analyzeUris(uris: List<Uri>) {
        if (uris.isEmpty()) return
        val cappedUris = uris.take(MAX_BATCH_SIZE)
        val capWarning = if (uris.size > MAX_BATCH_SIZE) {
            "You selected ${uris.size} images. Checking the first $MAX_BATCH_SIZE receipts."
        } else {
            null
        }

        viewModelScope.launch {
            recycleCurrentBitmaps()
            _uiState.value = AnalyzeUiState(
                isAnalyzing = true,
                liveScan = null,
                progressCurrent = 0,
                progressTotal = cappedUris.size,
                items = emptyList(),
                capWarningMessage = capWarning
            )

            val results = mutableListOf<AnalyzedReceiptItem>()
            var lastError: String? = null
            val context = getApplication<Application>().applicationContext

            for ((index, uri) in cappedUris.withIndex()) {
                val displayName = resolveDisplayName(context, uri) ?: "receipt_${index + 1}.jpg"
                try {
                    val bitmap = withContext(Dispatchers.IO) { decodeBitmapFromUri(context, uri) }
                        ?: throw IllegalStateException("Could not decode image: $displayName")
                    val item = analyzeSingleBitmap(
                        original = bitmap,
                        displayName = displayName,
                        isSample = false,
                        currentIndex = index + 1,
                        totalCount = cappedUris.size,
                        accumulatedItems = results,
                        capWarning = capWarning
                    )
                    results.add(item)
                    _uiState.value = _uiState.value.copy(
                        items = results.toList(),
                        progressCurrent = index + 1,
                        lastResultEventId = ++eventCounter
                    )
                } catch (ex: Exception) {
                    lastError = ex.message ?: "Failed to process selected image."
                }
            }

            _uiState.value = AnalyzeUiState(
                isAnalyzing = false,
                liveScan = null,
                progressCurrent = results.size,
                progressTotal = results.size,
                items = results.toList(),
                capWarningMessage = capWarning,
                errorMessage = lastError,
                lastResultEventId = ++eventCounter
            )
            recordHistory(results)
        }
    }

    fun analyzeSample(preset: SamplePreset) {
        viewModelScope.launch {
            recycleCurrentBitmaps()
            _uiState.value = AnalyzeUiState(
                isAnalyzing = true,
                liveScan = LiveScanState(
                    activeFileName = preset.displayName,
                    currentIndex = 1,
                    totalCount = 1,
                    activeBitmap = null
                ),
                progressCurrent = 1,
                progressTotal = 1,
                items = emptyList()
            )
            try {
                val context = getApplication<Application>().applicationContext
                val bitmap = withContext(Dispatchers.IO) {
                    context.assets.open(preset.assetPath).use { stream ->
                        BitmapFactory.decodeStream(
                            stream,
                            null,
                            BitmapFactory.Options().apply { inPreferredConfig = Bitmap.Config.ARGB_8888 }
                        )
                    }
                } ?: throw IllegalStateException("Sample asset missing: ${preset.assetPath}")

                val item = analyzeSingleBitmap(
                    original = bitmap,
                    displayName = preset.displayName,
                    isSample = true,
                    currentIndex = 1,
                    totalCount = 1,
                    accumulatedItems = emptyList(),
                    capWarning = null
                )
                _uiState.value = AnalyzeUiState(
                    isAnalyzing = false,
                    liveScan = null,
                    progressCurrent = 1,
                    progressTotal = 1,
                    items = listOf(item),
                    lastResultEventId = ++eventCounter
                )
                recordHistory(listOf(item))
            } catch (ex: Exception) {
                _uiState.value = AnalyzeUiState(
                    isAnalyzing = false,
                    liveScan = null,
                    errorMessage = ex.message ?: "Failed to load bundled sample."
                )
            }
        }
    }

    fun clearResults() {
        recycleCurrentBitmaps()
        _uiState.value = AnalyzeUiState()
    }

    private suspend fun analyzeSingleBitmap(
        original: Bitmap,
        displayName: String,
        isSample: Boolean,
        currentIndex: Int,
        totalCount: Int,
        accumulatedItems: List<AnalyzedReceiptItem>,
        capWarning: String?
    ): AnalyzedReceiptItem {
        val id = UUID.randomUUID().toString()
        val width = original.width
        val height = original.height

        var stages = LiveScanState.defaultStages().mapIndexed { i, s ->
            if (i == 0) s.copy(status = ScanStageStatus.ACTIVE) else s
        }
        _uiState.value = _uiState.value.copy(
            isAnalyzing = true,
            progressCurrent = currentIndex,
            progressTotal = totalCount,
            items = accumulatedItems.toList(),
            capWarningMessage = capWarning,
            liveScan = LiveScanState(
                activeFileName = displayName,
                currentIndex = currentIndex,
                totalCount = totalCount,
                activeBitmap = original,
                stages = stages
            )
        )

        // Stage 1: Real GCash receipt format validation
        val t0 = System.nanoTime()
        val validation = withContext(Dispatchers.Default) {
            GcashReceiptValidator.validate(original)
        }
        val stage0Ms = (System.nanoTime() - t0) / 1_000_000L

        if (!validation.isValid) {
            stages = stages.mapIndexed { i, s ->
                if (i == 0) s.copy(status = ScanStageStatus.FAILED, elapsedMs = stage0Ms) else s
            }
            _uiState.value = _uiState.value.copy(
                liveScan = _uiState.value.liveScan?.copy(
                    activeBitmap = null,
                    stages = stages
                )
            )
            // Hard reject: suppress CNN inference and verdict display completely.
            original.recycle()
            return AnalyzedReceiptItem(
                id = id,
                displayName = displayName,
                width = width,
                height = height,
                isSample = isSample,
                validation = validation,
                classification = null,
                originalBitmap = null,
                elaBitmap = null,
                heatmapBitmap = null
            )
        }

        // Advance to Stage 2: ELA 90Q / 15.0x + bilinear 224x224 + thermal heatmap
        stages = stages.mapIndexed { i, s ->
            when (i) {
                0 -> s.copy(status = ScanStageStatus.DONE, elapsedMs = stage0Ms)
                1 -> s.copy(status = ScanStageStatus.ACTIVE)
                else -> s
            }
        }
        _uiState.value = _uiState.value.copy(
            liveScan = _uiState.value.liveScan?.copy(stages = stages)
        )

        val t1 = System.nanoTime()
        val elaArtifacts = withContext(Dispatchers.Default) {
            ElaPreprocessor.process(original)
        }
        val stage1Ms = (System.nanoTime() - t1) / 1_000_000L

        // Advance to Stage 3: Real on-device Basic CNN LiteRT inference
        stages = stages.mapIndexed { i, s ->
            when (i) {
                1 -> s.copy(status = ScanStageStatus.DONE, elapsedMs = stage1Ms)
                2 -> s.copy(status = ScanStageStatus.ACTIVE)
                else -> s
            }
        }
        _uiState.value = _uiState.value.copy(
            liveScan = _uiState.value.liveScan?.copy(stages = stages)
        )

        val t2 = System.nanoTime()
        val rawClassification = classifier.classify(
            inputTensor = elaArtifacts.inputTensor,
            elaMetrics = elaArtifacts.metrics
        )
        // Line-strip model (if bundled) looks at each text line at full detail; the receipt is
        // forged if either model says so, and the top strip is the reason shown.
        val classification = withContext(Dispatchers.Default) {
            runCatching {
                val px = IntArray(width * height)
                original.getPixels(px, 0, width, 0, 0, width, height)
                val lines = ForgeryReasons.findFieldLines(px, width, height)
                var stripMax = 0f
                var stripField: ForgeryReasons.Field? = null
                if (lines != null && stripClassifier.isAvailable) {
                    val ela = IntArray(width * height)
                    elaArtifacts.elaBitmap.getPixels(ela, 0, width, 0, 0, width, height)
                    for ((field, strip) in ForgeryReasons.cutStrips(ela, width, height, lines)) {
                        val p = stripClassifier.score(strip)
                        if (p > stripMax) { stripMax = p; stripField = field }
                    }
                }
                val whole = rawClassification.rawForgedProbability
                val stripForged = stripMax >= StripClassifier.THRESHOLD
                val forged = whole >= BasicCnnClassifier.FORGED_THRESHOLD || stripForged
                val prob = if (stripForged) maxOf(whole, stripMax) else whole
                val reason = when {
                    !forged -> null
                    stripForged && stripField != null -> stripField.phrase
                    else -> ForgeryReasons.summary(
                        if (lines == null) emptyList() else ForgeryReasons.rankFields(
                            tensor = elaArtifacts.inputTensor,
                            lines = lines,
                            imageHeight = height,
                            size = ElaPreprocessor.MODEL_INPUT_SIZE,
                            baseScore = whole,
                            score = classifier::score
                        )
                    )
                }
                rawClassification.copy(
                    verdict = if (forged) ReceiptVerdict.FORGED else ReceiptVerdict.AUTHENTIC,
                    rawForgedProbability = prob,
                    confidence = if (forged) prob else 1f - prob,
                    reason = reason
                )
            }.getOrDefault(rawClassification)
        }
        val stage2Ms = (System.nanoTime() - t2) / 1_000_000L

        stages = stages.mapIndexed { i, s ->
            if (i == 2) s.copy(status = ScanStageStatus.DONE, elapsedMs = stage2Ms) else s
        }
        _uiState.value = _uiState.value.copy(
            liveScan = _uiState.value.liveScan?.copy(stages = stages)
        )

        return AnalyzedReceiptItem(
            id = id,
            displayName = displayName,
            width = width,
            height = height,
            isSample = isSample,
            validation = validation,
            classification = classification,
            originalBitmap = original,
            elaBitmap = elaArtifacts.elaBitmap,
            heatmapBitmap = elaArtifacts.heatmapBitmap
        )
    }

    private fun decodeBitmapFromUri(context: Context, uri: Uri): Bitmap? {
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            val source = ImageDecoder.createSource(context.contentResolver, uri)
            ImageDecoder.decodeBitmap(source) { decoder, _, _ ->
                decoder.allocator = ImageDecoder.ALLOCATOR_SOFTWARE
                decoder.isMutableRequired = false
            }
        } else {
            context.contentResolver.openInputStream(uri)?.use { stream ->
                BitmapFactory.decodeStream(
                    stream,
                    null,
                    BitmapFactory.Options().apply { inPreferredConfig = Bitmap.Config.ARGB_8888 }
                )
            }
        }
    }

    private fun resolveDisplayName(context: Context, uri: Uri): String? {
        return try {
            context.contentResolver.query(uri, arrayOf(OpenableColumns.DISPLAY_NAME), null, null, null)
                ?.use { cursor ->
                    if (cursor.moveToFirst()) {
                        val idx = cursor.getColumnIndex(OpenableColumns.DISPLAY_NAME)
                        if (idx >= 0) cursor.getString(idx) else null
                    } else null
                }
        } catch (_: Exception) {
            null
        }
    }

    private fun recycleCurrentBitmaps() {
        _uiState.value.items.forEach { item ->
            item.originalBitmap?.takeIf { !it.isRecycled }?.recycle()
            item.elaBitmap?.takeIf { !it.isRecycled }?.recycle()
            item.heatmapBitmap?.takeIf { !it.isRecycled }?.recycle()
        }
    }

    override fun onCleared() {
        recycleCurrentBitmaps()
        classifier.close()
        stripClassifier.close()
        super.onCleared()
    }

    companion object {
        const val MAX_BATCH_SIZE = 10
        const val MAX_HISTORY = 50
    }
}
