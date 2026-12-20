package com.forgeguard.mobile.model

/**
 * One past check, kept in memory for this session only (no images, no disk, no database).
 * Cleared when the user taps Clear or the app process ends.
 */
data class HistoryEntry(
    val item: AnalyzedReceiptItem,
    val checkedAtMillis: Long
)
