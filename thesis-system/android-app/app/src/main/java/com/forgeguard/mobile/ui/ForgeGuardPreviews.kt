package com.forgeguard.mobile.ui

import androidx.compose.runtime.Composable
import androidx.compose.ui.tooling.preview.Preview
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

private fun sampleAuthenticItem() = AnalyzedReceiptItem(
    id = "preview-auth",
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

private fun sampleForgedItem() = AnalyzedReceiptItem(
    id = "preview-forged",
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
    )
)

private fun sampleInvalidItem() = AnalyzedReceiptItem(
    id = "preview-invalid",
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

@Preview(name = "Home Empty", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 844)
@Composable
fun HomeEmptyPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(),
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}

@Preview(name = "Forged Result", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 844)
@Composable
fun ForgedResultPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(
                items = listOf(
                    sampleForgedItem(),
                    sampleAuthenticItem()
                )
            ),
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}

@Preview(name = "Authentic Result", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 844)
@Composable
fun AuthenticResultPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(items = listOf(sampleAuthenticItem())),
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}

@Preview(name = "Batch Multi-Receipt", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 1120)
@Composable
fun BatchMultiReceiptPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(
                items = listOf(
                    sampleAuthenticItem(),
                    sampleForgedItem(),
                    sampleInvalidItem()
                )
            ),
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}

@Preview(name = "Invalid Rejection", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 844)
@Composable
fun InvalidRejectionPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(items = listOf(sampleInvalidItem())),
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}

@Preview(name = "Live Scanning", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 844)
@Composable
fun LiveScanningPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(
                isAnalyzing = true,
                progressCurrent = 2,
                progressTotal = 3,
                liveScan = LiveScanState(
                    activeFileName = "sample_edited.jpg",
                    currentIndex = 2,
                    totalCount = 3,
                    stages = listOf(
                        ScanStageState(0, "Checking GCash receipt format", ScanStageStatus.DONE, 18),
                        ScanStageState(1, "Scanning pixels for hidden edits", ScanStageStatus.ACTIVE),
                        ScanStageState(2, "Running on-device AI check", ScanStageStatus.PENDING)
                    )
                ),
                items = listOf(sampleAuthenticItem())
            ),
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}

@Preview(name = "Help & Privacy", showBackground = true, backgroundColor = 0xFF0A101F, widthDp = 390, heightDp = 1160)
@Composable
fun GuideLegalPreview() {
    ForgeGuardTheme(reducedMotionOverride = true) {
        ForgeGuardApp(
            state = AnalyzeUiState(),
            initialDestination = ForgeGuardDestination.GUIDE_LEGAL,
            onSelectMultiple = {},
            onSelectSingle = {},
            onSelectSample = {},
            onClearResults = {}
        )
    }
}
