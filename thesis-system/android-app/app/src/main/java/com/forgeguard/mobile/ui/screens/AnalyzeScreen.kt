package com.forgeguard.mobile.ui.screens

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ReceiptLong
import androidx.compose.material.icons.rounded.AddPhotoAlternate
import androidx.compose.material.icons.rounded.Cancel
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.DeleteSweep
import androidx.compose.material.icons.rounded.Download
import androidx.compose.material.icons.rounded.ErrorOutline
import androidx.compose.material.icons.rounded.VerifiedUser
import androidx.compose.material.icons.rounded.WarningAmber
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.BatchSummary
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.ui.components.DarkChipPill
import com.forgeguard.mobile.ui.components.ForgeGuardLogoMark
import com.forgeguard.mobile.ui.components.LiveViewfinderScanCard
import com.forgeguard.mobile.ui.components.MetricChip
import com.forgeguard.mobile.ui.components.ReceiptForensicCard
import com.forgeguard.mobile.ui.components.SectionHeader
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import java.util.Locale

@Composable
fun AnalyzeScreen(
    state: AnalyzeUiState,
    onSelectMultiple: () -> Unit,
    onSelectSingle: () -> Unit,
    onSelectSample: (SamplePreset) -> Unit,
    onClearResults: () -> Unit,
    modifier: Modifier = Modifier
) {
    val haptics = LocalHapticFeedback.current
    LaunchedEffect(state.lastResultEventId) {
        if (state.lastResultEventId > 0L && state.items.isNotEmpty()) {
            haptics.performHapticFeedback(HapticFeedbackType.LongPress)
        }
    }

    LazyColumn(
        modifier = modifier
            .fillMaxSize()
            .background(ForgeGuardPalette.MistBackground),
        contentPadding = PaddingValues(bottom = 28.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        // Executive Navy Gradient Header + Floating Elevated White Action Card (-18dp overlap)
        item(key = "hero_and_action") {
            Box(modifier = Modifier.fillMaxWidth()) {
                // Navy gradient top banner
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(
                            Brush.verticalGradient(
                                colors = listOf(
                                    ForgeGuardPalette.NavyTop,
                                    ForgeGuardPalette.NavyBottom
                                )
                            )
                        )
                        .padding(start = 20.dp, end = 20.dp, top = 22.dp, bottom = 52.dp)
                ) {
                    Column(
                        modifier = Modifier.fillMaxWidth(),
                        verticalArrangement = Arrangement.spacedBy(14.dp)
                    ) {
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(14.dp)
                        ) {
                            ForgeGuardLogoMark(size = 52.dp)
                            Column(
                                modifier = Modifier.weight(1f),
                                verticalArrangement = Arrangement.spacedBy(2.dp)
                            ) {
                                Text(
                                    text = "ForgeGuard",
                                    style = MaterialTheme.typography.headlineSmall,
                                    color = ForgeGuardPalette.TextOnDark
                                )
                                Text(
                                    text = "Check if a GCash receipt is real or forged",
                                    style = MaterialTheme.typography.bodySmall,
                                    color = ForgeGuardPalette.TextOnDarkMuted
                                )
                            }
                        }
                        DarkChipPill(text = "Works Offline  |  Private")
                    }
                }

                // Floating elevated white hero card overlapping header by 18dp
                Surface(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(top = 132.dp, start = 16.dp, end = 16.dp),
                    color = ForgeGuardPalette.SurfaceCard,
                    border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                    shape = RoundedCornerShape(24.dp),
                    shadowElevation = 6.dp
                ) {
                    Column(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(18.dp),
                        verticalArrangement = Arrangement.spacedBy(14.dp)
                    ) {
                        // Primary Cobalt CTA (54dp height, 16dp radius)
                        Button(
                            onClick = onSelectMultiple,
                            enabled = !state.isAnalyzing,
                            modifier = Modifier
                                .fillMaxWidth()
                                .height(54.dp),
                            shape = RoundedCornerShape(16.dp),
                            colors = ButtonDefaults.buttonColors(
                                containerColor = ForgeGuardPalette.Cobalt,
                                contentColor = Color.White,
                                disabledContainerColor = ForgeGuardPalette.CardBorder,
                                disabledContentColor = ForgeGuardPalette.TextMuted
                            )
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.AddPhotoAlternate,
                                contentDescription = null,
                                modifier = Modifier.size(20.dp)
                            )
                            Spacer(modifier = Modifier.width(8.dp))
                            Text(
                                text = "Select GCash Receipts (1-10)",
                                style = MaterialTheme.typography.labelLarge.copy(fontWeight = FontWeight.Bold),
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                        }

                        // Subtle inline "Try a sample:" chips
                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                horizontalArrangement = Arrangement.SpaceBetween,
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Text(
                                    text = "Try a sample:",
                                    style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.SemiBold),
                                    color = ForgeGuardPalette.TextMuted
                                )
                                TextButton(
                                    onClick = onSelectSingle,
                                    enabled = !state.isAnalyzing,
                                    contentPadding = PaddingValues(horizontal = 8.dp, vertical = 0.dp),
                                    modifier = Modifier.height(32.dp)
                                ) {
                                    Text(
                                        text = "Pick 1 photo",
                                        style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.SemiBold),
                                        color = ForgeGuardPalette.Cobalt
                                    )
                                }
                            }

                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                horizontalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                SamplePreset.entries.forEach { preset ->
                                    OutlinedButton(
                                        onClick = { onSelectSample(preset) },
                                        enabled = !state.isAnalyzing,
                                        modifier = Modifier
                                            .weight(1f)
                                            .heightIn(min = 44.dp),
                                        shape = RoundedCornerShape(12.dp),
                                        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                                        colors = ButtonDefaults.outlinedButtonColors(
                                            containerColor = ForgeGuardPalette.SurfaceSubtle,
                                            contentColor = ForgeGuardPalette.TextPrimary
                                        ),
                                        contentPadding = PaddingValues(horizontal = 6.dp, vertical = 6.dp)
                                    ) {
                                        Text(
                                            text = preset.label,
                                            style = MaterialTheme.typography.labelLarge.copy(fontWeight = FontWeight.Medium),
                                            maxLines = 1,
                                            overflow = TextOverflow.Ellipsis
                                        )
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }

        // Real-time Stripe Identity / Onfido-style Live Viewfinder Scanner
        state.liveScan?.let { scan ->
            item(key = "live_scanner") {
                LiveViewfinderScanCard(
                    scan = scan,
                    modifier = Modifier.padding(horizontal = 16.dp)
                )
            }
        }

        // Cap warning (if >10 selected)
        if (!state.capWarningMessage.isNullOrBlank()) {
            item(key = "cap_warning") {
                InlineNoticeBanner(
                    title = "Showing first 10 receipts",
                    message = state.capWarningMessage,
                    accent = ForgeGuardPalette.InvalidAmber,
                    bg = ForgeGuardPalette.InvalidContainer,
                    border = ForgeGuardPalette.InvalidBorder,
                    icon = Icons.Rounded.WarningAmber,
                    modifier = Modifier.padding(horizontal = 16.dp)
                )
            }
        }

        // Error banner
        if (!state.errorMessage.isNullOrBlank()) {
            item(key = "error_banner") {
                InlineNoticeBanner(
                    title = "Could not read image",
                    message = state.errorMessage,
                    accent = ForgeGuardPalette.ForgedCrimson,
                    bg = ForgeGuardPalette.ForgedContainer,
                    border = ForgeGuardPalette.ForgedBorder,
                    icon = Icons.Rounded.ErrorOutline,
                    modifier = Modifier.padding(horizontal = 16.dp)
                )
            }
        }

        // Batch Summary strip for 2-10 receipts
        state.batchSummary?.let { summary ->
            item(key = "batch_summary") {
                BatchSummaryCard(
                    summary = summary,
                    modifier = Modifier.padding(horizontal = 16.dp)
                )
            }
        }

        // Results list or friendly empty-state guide
        if (state.items.isNotEmpty()) {
            item(key = "results_header") {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(horizontal = 16.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    SectionHeader(
                        title = if (state.items.size == 1) {
                            "Check Result"
                        } else {
                            "Results (${state.items.size} receipts)"
                        },
                        subtitle = "Checked privately on your phone. Nothing is saved.",
                        modifier = Modifier.weight(1f)
                    )
                    TextButton(
                        onClick = onClearResults,
                        modifier = Modifier.heightIn(min = 48.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.DeleteSweep,
                            contentDescription = "Clear results",
                            tint = ForgeGuardPalette.TextSecondary,
                            modifier = Modifier.size(18.dp)
                        )
                        Spacer(modifier = Modifier.width(4.dp))
                        Text(
                            text = "Clear",
                            color = ForgeGuardPalette.TextSecondary
                        )
                    }
                }
            }

            itemsIndexed(
                items = state.items,
                key = { _, item -> item.id }
            ) { index, item ->
                ReceiptForensicCard(
                    item = item,
                    initiallyExpanded = state.items.size == 1 || index == 0,
                    modifier = Modifier.padding(horizontal = 16.dp)
                )
            }
        } else if (!state.isAnalyzing) {
            item(key = "how_to_save_card") {
                HowToSaveReceiptCard(
                    modifier = Modifier.padding(horizontal = 16.dp)
                )
            }
        }
    }
}

@Composable
fun BatchSummaryCard(
    summary: BatchSummary,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.SurfaceCard,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = RoundedCornerShape(20.dp),
        shadowElevation = 1.dp
    ) {
        Column(
            modifier = Modifier.padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    text = "Batch Summary",
                    style = MaterialTheme.typography.titleMedium,
                    color = ForgeGuardPalette.TextPrimary
                )
                Text(
                    text = String.format(Locale.US, "Avg %.1f ms", summary.avgLatencyMs),
                    style = MaterialTheme.typography.labelSmall,
                    color = ForgeGuardPalette.TextMuted
                )
            }
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                MetricChip(
                    label = "Checked",
                    value = summary.totalCount.toString(),
                    accentColor = ForgeGuardPalette.DeepNavy,
                    modifier = Modifier.weight(1f)
                )
                MetricChip(
                    label = "Authentic",
                    value = summary.authenticCount.toString(),
                    accentColor = ForgeGuardPalette.AuthenticEmerald,
                    modifier = Modifier.weight(1f)
                )
                MetricChip(
                    label = "Forged",
                    value = summary.forgedCount.toString(),
                    accentColor = ForgeGuardPalette.ForgedCrimson,
                    modifier = Modifier.weight(1f)
                )
                MetricChip(
                    label = "Not GCash",
                    value = summary.invalidCount.toString(),
                    accentColor = ForgeGuardPalette.InvalidAmber,
                    modifier = Modifier.weight(1f)
                )
            }
        }
    }
}

@Composable
private fun HowToSaveReceiptCard(modifier: Modifier = Modifier) {
    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.SurfaceCard,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = RoundedCornerShape(20.dp)
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            SectionHeader(
                title = "How to save your receipt",
                subtitle = "Use the official download button for best accuracy"
            )

            GuideStepItem(
                icon = Icons.AutoMirrored.Rounded.ReceiptLong,
                iconBg = ForgeGuardPalette.CobaltSoft,
                iconTint = ForgeGuardPalette.Cobalt,
                title = "1. Open your GCash receipt",
                description = "After a payment, open the receipt screen directly inside the GCash app."
            )
            GuideStepItem(
                icon = Icons.Rounded.Download,
                iconBg = ForgeGuardPalette.AuthenticContainer,
                iconTint = ForgeGuardPalette.AuthenticEmerald,
                title = "2. Tap the Download button",
                description = "Save the full image to your gallery instead of taking a phone screenshot."
            )
            GuideStepItem(
                icon = Icons.Rounded.VerifiedUser,
                iconBg = ForgeGuardPalette.SurfaceSubtle,
                iconTint = ForgeGuardPalette.DeepNavy,
                title = "3. Upload here for a quick check",
                description = "Get an instant result right on your phone without internet or saving your image."
            )

            Surface(
                color = ForgeGuardPalette.SurfaceSubtle,
                border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                shape = RoundedCornerShape(14.dp),
                modifier = Modifier.fillMaxWidth()
            ) {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(horizontal = 12.dp, vertical = 10.dp),
                    horizontalArrangement = Arrangement.spacedBy(12.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    QuickRuleBadge(
                        icon = Icons.Rounded.CheckCircle,
                        color = ForgeGuardPalette.AuthenticEmerald,
                        text = "Downloaded GCash",
                        modifier = Modifier.weight(1f)
                    )
                    QuickRuleBadge(
                        icon = Icons.Rounded.Cancel,
                        color = ForgeGuardPalette.ForgedCrimson,
                        text = "No screenshots",
                        modifier = Modifier.weight(1f)
                    )
                }
            }
        }
    }
}

@Composable
private fun GuideStepItem(
    icon: ImageVector,
    iconBg: Color,
    iconTint: Color,
    title: String,
    description: String
) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        verticalAlignment = Alignment.Top,
        horizontalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Box(
            modifier = Modifier
                .size(38.dp)
                .clip(CircleShape)
                .background(iconBg),
            contentAlignment = Alignment.Center
        ) {
            Icon(
                imageVector = icon,
                contentDescription = null,
                tint = iconTint,
                modifier = Modifier.size(20.dp)
            )
        }
        Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
            Text(
                text = title,
                style = MaterialTheme.typography.titleSmall,
                color = ForgeGuardPalette.TextPrimary
            )
            Text(
                text = description,
                style = MaterialTheme.typography.bodySmall,
                color = ForgeGuardPalette.TextSecondary
            )
        }
    }
}

@Composable
private fun QuickRuleBadge(
    icon: ImageVector,
    color: Color,
    text: String,
    modifier: Modifier = Modifier
) {
    Row(
        modifier = modifier,
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        Icon(
            imageVector = icon,
            contentDescription = null,
            tint = color,
            modifier = Modifier.size(16.dp)
        )
        Text(
            text = text,
            style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.SemiBold),
            color = ForgeGuardPalette.TextPrimary,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis
        )
    }
}

@Composable
private fun InlineNoticeBanner(
    title: String,
    message: String,
    accent: Color,
    bg: Color,
    border: Color,
    icon: ImageVector,
    modifier: Modifier = Modifier
) {
    AnimatedVisibility(visible = true) {
        Surface(
            modifier = modifier.fillMaxWidth(),
            color = bg,
            border = BorderStroke(1.dp, border),
            shape = RoundedCornerShape(14.dp)
        ) {
            Row(
                modifier = Modifier.padding(14.dp),
                verticalAlignment = Alignment.Top,
                horizontalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Icon(
                    imageVector = icon,
                    contentDescription = null,
                    tint = accent,
                    modifier = Modifier
                        .padding(top = 1.dp)
                        .size(18.dp)
                )
                Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text(
                        text = title,
                        style = MaterialTheme.typography.titleSmall,
                        color = accent
                    )
                    Text(
                        text = message,
                        style = MaterialTheme.typography.bodySmall,
                        color = ForgeGuardPalette.TextPrimary
                    )
                }
            }
        }
    }
}
