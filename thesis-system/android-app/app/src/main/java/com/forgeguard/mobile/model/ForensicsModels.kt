package com.forgeguard.mobile.model

import android.graphics.Bitmap

enum class ReceiptVerdict {
    AUTHENTIC,
    FORGED,
    INVALID
}

enum class InspectionLayer(val label: String, val caption: String) {
    COMPARE(
        label = "Compare",
        caption = "Drag the slider to compare Original vs altered areas"
    ),
    ORIGINAL(
        label = "Original",
        caption = "Your uploaded GCash receipt image"
    ),
    ELA(
        label = "Edit Scan",
        caption = "Bright spots show possible hidden edits"
    ),
    HEATMAP(
        label = "Highlights",
        caption = "Red and yellow areas highlight unusual changes"
    )
}

enum class CompareOverlayTarget(val label: String) {
    HIGHLIGHTS("Highlights"),
    EDIT_SCAN("Edit Scan")
}

enum class SamplePreset(val label: String, val assetPath: String, val displayName: String) {
    AUTHENTIC("Authentic", "samples/authentic.jpg", "sample_authentic.jpg"),
    EDITED("Edited", "samples/edited.jpg", "sample_edited.jpg"),
    GENERATED("Generated", "samples/generated.jpg", "sample_generated.jpg")
}

enum class ScanStageStatus {
    PENDING,
    ACTIVE,
    DONE,
    FAILED
}

data class ScanStageState(
    val index: Int,
    val label: String,
    val status: ScanStageStatus = ScanStageStatus.PENDING,
    val elapsedMs: Long? = null
)

data class LiveScanState(
    val activeFileName: String,
    val currentIndex: Int,
    val totalCount: Int,
    val activeBitmap: Bitmap? = null,
    val stages: List<ScanStageState> = defaultStages()
) {
    companion object {
        fun defaultStages(): List<ScanStageState> = listOf(
            ScanStageState(0, "Checking GCash receipt format"),
            ScanStageState(1, "Scanning pixels for hidden edits"),
            ScanStageState(2, "Running on-device AI check")
        )
    }
}

data class ValidationCheckResult(
    val isValid: Boolean,
    val reason: String,
    val checks: Map<String, String> = emptyMap()
)

data class ElaMetrics(
    val meanError: Float,
    val variance: Float,
    val maxPeak: Float,
    val discontinuity: Float
)

data class ClassificationResult(
    val verdict: ReceiptVerdict,
    val rawForgedProbability: Float,
    val confidence: Float,
    val latencyMs: Double,
    val memoryUsedMb: Double,
    val elaMetrics: ElaMetrics,
    val modelName: String = "Basic CNN (SOP 5 Winner)",
    /** Plain-words reason for a FORGED verdict, from [com.forgeguard.mobile.forensics.ForgeryReasons]. */
    val reason: String? = null
)

data class AnalyzedReceiptItem(
    val id: String,
    val displayName: String,
    val width: Int,
    val height: Int,
    val isSample: Boolean,
    val validation: ValidationCheckResult,
    val classification: ClassificationResult? = null,
    val originalBitmap: Bitmap? = null,
    val elaBitmap: Bitmap? = null,
    val heatmapBitmap: Bitmap? = null
) {
    val verdict: ReceiptVerdict
        get() = if (!validation.isValid) {
            ReceiptVerdict.INVALID
        } else {
            classification?.verdict ?: ReceiptVerdict.INVALID
        }
}

data class BatchSummary(
    val totalCount: Int,
    val authenticCount: Int,
    val forgedCount: Int,
    val invalidCount: Int,
    val avgLatencyMs: Double
) {
    companion object {
        fun fromItems(items: List<AnalyzedReceiptItem>): BatchSummary {
            val authentic = items.count { it.verdict == ReceiptVerdict.AUTHENTIC }
            val forged = items.count { it.verdict == ReceiptVerdict.FORGED }
            val invalid = items.count { it.verdict == ReceiptVerdict.INVALID }
            val latencies = items.mapNotNull { it.classification?.latencyMs }
            val avgLatency = if (latencies.isNotEmpty()) latencies.average() else 0.0
            return BatchSummary(
                totalCount = items.size,
                authenticCount = authentic,
                forgedCount = forged,
                invalidCount = invalid,
                avgLatencyMs = avgLatency
            )
        }
    }
}

data class AnalyzeUiState(
    val isAnalyzing: Boolean = false,
    val liveScan: LiveScanState? = null,
    val progressCurrent: Int = 0,
    val progressTotal: Int = 0,
    val items: List<AnalyzedReceiptItem> = emptyList(),
    val capWarningMessage: String? = null,
    val errorMessage: String? = null,
    val lastResultEventId: Long = 0L
) {
    val batchSummary: BatchSummary?
        get() = if (items.size >= 2) BatchSummary.fromItems(items) else null
}
