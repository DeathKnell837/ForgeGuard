package com.forgeguard.mobile.ui.components

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Cancel
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.ExpandLess
import androidx.compose.material.icons.rounded.ExpandMore
import androidx.compose.material.icons.rounded.Image
import androidx.compose.material.icons.rounded.Info
import androidx.compose.material.icons.rounded.Shield
import androidx.compose.material.icons.rounded.WarningAmber
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.AnalyzedReceiptItem
import com.forgeguard.mobile.model.CompareOverlayTarget
import com.forgeguard.mobile.model.InspectionLayer
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import java.util.Locale

@Composable
fun ReceiptForensicCard(
    item: AnalyzedReceiptItem,
    initiallyExpanded: Boolean = true,
    modifier: Modifier = Modifier
) {
    if (!item.validation.isValid) {
        InvalidRejectionCard(
            item = item,
            initiallyExpanded = initiallyExpanded,
            modifier = modifier
        )
        return
    }

    val classification = item.classification ?: return
    val isForged = classification.verdict == ReceiptVerdict.FORGED
    val accent = if (isForged) ForgeGuardPalette.ForgedCrimson else ForgeGuardPalette.AuthenticEmerald
    val accentSoft = if (isForged) ForgeGuardPalette.ForgedContainer else ForgeGuardPalette.AuthenticContainer
    val borderColor = if (isForged) ForgeGuardPalette.ForgedBorder else ForgeGuardPalette.AuthenticBorder

    var expanded by remember(item.id) { mutableStateOf(initiallyExpanded) }
    var techExpanded by remember(item.id) { mutableStateOf(false) }
    var activeLayer by remember(item.id) { mutableStateOf(InspectionLayer.COMPARE) }
    var compareTarget by remember(item.id) { mutableStateOf(CompareOverlayTarget.HIGHLIGHTS) }

    val confidentPct = String.format(Locale.US, "%.1f%% confident", classification.confidence * 100f)

    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.SurfaceCard,
        border = BorderStroke(1.dp, borderColor),
        shape = RoundedCornerShape(20.dp),
        shadowElevation = 2.dp
    ) {
        Column(modifier = Modifier.fillMaxWidth()) {
            // Unmistakable plain-language hero verdict header
            Surface(
                modifier = Modifier
                    .fillMaxWidth()
                    .clickable { expanded = !expanded },
                color = accentSoft,
                shape = RoundedCornerShape(
                    topStart = 20.dp,
                    topEnd = 20.dp,
                    bottomStart = if (expanded) 0.dp else 20.dp,
                    bottomEnd = if (expanded) 0.dp else 20.dp
                )
            ) {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(horizontal = 16.dp, vertical = 14.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    Box(
                        modifier = Modifier
                            .size(42.dp)
                            .clip(CircleShape)
                            .background(Color.White),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            imageVector = if (isForged) {
                                Icons.Rounded.WarningAmber
                            } else {
                                Icons.Rounded.CheckCircle
                            },
                            contentDescription = if (isForged) "Warning: Likely Forged" else "Looks Authentic",
                            tint = accent,
                            modifier = Modifier.size(26.dp)
                        )
                    }

                    Column(
                        modifier = Modifier.weight(1f),
                        verticalArrangement = Arrangement.spacedBy(2.dp)
                    ) {
                        Text(
                            text = if (isForged) "Warning: Likely Forged" else "Looks Authentic",
                            style = MaterialTheme.typography.titleMedium.copy(fontWeight = FontWeight.Bold),
                            color = accent
                        )
                        Text(
                            text = "${item.displayName}  |  $confidentPct",
                            style = MaterialTheme.typography.bodySmall,
                            color = ForgeGuardPalette.TextSecondary,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
                    }

                    Icon(
                        imageVector = if (expanded) Icons.Rounded.ExpandLess else Icons.Rounded.ExpandMore,
                        contentDescription = if (expanded) "Collapse details" else "Expand details",
                        tint = accent,
                        modifier = Modifier.size(24.dp)
                    )
                }
            }

            AnimatedVisibility(
                visible = expanded,
                enter = expandVertically() + fadeIn(),
                exit = shrinkVertically() + fadeOut()
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(16.dp),
                    verticalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    // Confidence bar in plain English
                    Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalArrangement = Arrangement.SpaceBetween,
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Text(
                                text = if (isForged) {
                                    "Unusual edits or fake template found"
                                } else {
                                    "No signs of editing detected"
                                },
                                style = MaterialTheme.typography.bodySmall.copy(fontWeight = FontWeight.SemiBold),
                                color = ForgeGuardPalette.TextPrimary
                            )
                            Text(
                                text = confidentPct,
                                style = MaterialTheme.typography.labelMedium.copy(fontWeight = FontWeight.Bold),
                                color = accent
                            )
                        }
                        AnimatedConfidenceBar(
                            confidence = classification.confidence,
                            color = accent,
                            trackColor = accentSoft
                        )
                    }

                    // Friendly merchant safety reminder
                    Surface(
                        color = ForgeGuardPalette.SurfaceSubtle,
                        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                        shape = RoundedCornerShape(12.dp),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Row(
                            modifier = Modifier.padding(12.dp),
                            verticalAlignment = Alignment.Top,
                            horizontalArrangement = Arrangement.spacedBy(8.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Rounded.Info,
                                contentDescription = null,
                                tint = ForgeGuardPalette.Cobalt,
                                modifier = Modifier
                                    .padding(top = 1.dp)
                                    .size(16.dp)
                            )
                            Text(
                                text = if (isForged) {
                                    "Do not release items yet. Always verify the balance inside your GCash app before releasing items."
                                } else {
                                    "Always verify the balance inside your GCash app before releasing items."
                                },
                                style = MaterialTheme.typography.bodySmall,
                                color = ForgeGuardPalette.TextSecondary
                            )
                        }
                    }

                    // Clean pill switcher: Original | Edit Scan | Highlights
                    Surface(
                        color = ForgeGuardPalette.MistBackground,
                        shape = RoundedCornerShape(14.dp)
                    ) {
                        Row(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(4.dp),
                            horizontalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            InspectionLayer.entries.forEach { layer ->
                                val selected = layer == activeLayer
                                Surface(
                                    modifier = Modifier
                                        .weight(1f)
                                        .height(42.dp)
                                        .clip(RoundedCornerShape(10.dp))
                                        .clickable { activeLayer = layer },
                                    color = if (selected) Color.White else Color.Transparent,
                                    shadowElevation = if (selected) 1.dp else 0.dp,
                                    shape = RoundedCornerShape(10.dp)
                                ) {
                                    Box(contentAlignment = Alignment.Center) {
                                        Text(
                                            text = layer.label,
                                            style = MaterialTheme.typography.labelSmall.copy(
                                                fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium
                                            ),
                                            color = if (selected) {
                                                ForgeGuardPalette.DeepNavy
                                            } else {
                                                ForgeGuardPalette.TextMuted
                                            },
                                            maxLines = 1
                                        )
                                    }
                                }
                            }
                        }
                    }

                    // Clean image viewport (interactive split-curtain Compare or single layer)
                    Surface(
                        modifier = Modifier.fillMaxWidth(),
                        color = Color(0xFF0A1628),
                        shape = RoundedCornerShape(14.dp)
                    ) {
                        Column(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(10.dp),
                            verticalArrangement = Arrangement.spacedBy(8.dp),
                            horizontalAlignment = Alignment.CenterHorizontally
                        ) {
                            if (activeLayer == InspectionLayer.COMPARE) {
                                val overlayBmp = when (compareTarget) {
                                    CompareOverlayTarget.HIGHLIGHTS -> item.heatmapBitmap
                                    CompareOverlayTarget.EDIT_SCAN -> item.elaBitmap
                                }
                                SplitCurtainCompare(
                                    originalBitmap = item.originalBitmap,
                                    overlayBitmap = overlayBmp,
                                    overlayTarget = compareTarget,
                                    isForged = isForged,
                                    onToggleTarget = { compareTarget = it }
                                )
                            } else {
                                val activeBitmap = when (activeLayer) {
                                    InspectionLayer.ORIGINAL -> item.originalBitmap
                                    InspectionLayer.ELA -> item.elaBitmap
                                    InspectionLayer.HEATMAP -> item.heatmapBitmap
                                    InspectionLayer.COMPARE -> item.originalBitmap
                                }
                                if (activeBitmap != null) {
                                    Image(
                                        bitmap = activeBitmap.asImageBitmap(),
                                        contentDescription = "${activeLayer.label} view",
                                        contentScale = ContentScale.Fit,
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .height(260.dp)
                                            .clip(RoundedCornerShape(10.dp))
                                    )
                                } else {
                                    ReceiptPreviewPlaceholder(
                                        layer = activeLayer,
                                        isForged = isForged,
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .height(190.dp)
                                    )
                                }
                            }

                            Text(
                                text = activeLayer.caption,
                                style = MaterialTheme.typography.labelSmall,
                                color = ForgeGuardPalette.TextOnDarkMuted
                            )
                        }
                    }

                    // Collapsible Technical Details (collapsed by default for everyday users!)
                    Surface(
                        modifier = Modifier.fillMaxWidth(),
                        color = ForgeGuardPalette.SurfaceSubtle,
                        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                        shape = RoundedCornerShape(12.dp)
                    ) {
                        Column(modifier = Modifier.fillMaxWidth()) {
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .heightIn(min = 48.dp)
                                    .clickable { techExpanded = !techExpanded }
                                    .padding(horizontal = 14.dp, vertical = 10.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.SpaceBetween
                            ) {
                                Row(
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                                ) {
                                    Icon(
                                        imageVector = Icons.Rounded.Shield,
                                        contentDescription = null,
                                        tint = ForgeGuardPalette.TextMuted,
                                        modifier = Modifier.size(16.dp)
                                    )
                                    Text(
                                        text = "Technical Details",
                                        style = MaterialTheme.typography.titleSmall,
                                        color = ForgeGuardPalette.TextSecondary
                                    )
                                }
                                Icon(
                                    imageVector = if (techExpanded) Icons.Rounded.ExpandLess else Icons.Rounded.ExpandMore,
                                    contentDescription = if (techExpanded) "Hide technical details" else "Show technical details",
                                    tint = ForgeGuardPalette.TextMuted,
                                    modifier = Modifier.size(20.dp)
                                )
                            }

                            AnimatedVisibility(
                                visible = techExpanded,
                                enter = expandVertically() + fadeIn(),
                                exit = shrinkVertically() + fadeOut()
                            ) {
                                Column(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .padding(start = 14.dp, end = 14.dp, bottom = 14.dp),
                                    verticalArrangement = Arrangement.spacedBy(8.dp)
                                ) {
                                    HorizontalDivider(color = ForgeGuardPalette.CardBorder)
                                    Row(
                                        modifier = Modifier.fillMaxWidth(),
                                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                                    ) {
                                        MetricChip(
                                            label = "Speed",
                                            value = String.format(Locale.US, "%.1f ms", classification.latencyMs),
                                            accentColor = ForgeGuardPalette.DeepNavy,
                                            modifier = Modifier.weight(1f)
                                        )
                                        MetricChip(
                                            label = "Memory",
                                            value = String.format(Locale.US, "%.1f MB", classification.memoryUsedMb),
                                            accentColor = ForgeGuardPalette.DeepNavy,
                                            modifier = Modifier.weight(1f)
                                        )
                                    }
                                    DetailRow("Model", classification.modelName)
                                    DetailRow(
                                        "Forged Score",
                                        String.format(Locale.US, "%.4f (Cutoff 0.50)", classification.rawForgedProbability)
                                    )
                                    DetailRow(
                                        "ELA Stats",
                                        String.format(
                                            Locale.US,
                                            "Mean %.1f | Peak %.0f | Var %.1f",
                                            classification.elaMetrics.meanError,
                                            classification.elaMetrics.maxPeak,
                                            classification.elaMetrics.variance
                                        )
                                    )
                                    DetailRow("Privacy", "100% offline on device, zero database")
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun DetailRow(label: String, value: String) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.SpaceBetween,
        verticalAlignment = Alignment.CenterVertically
    ) {
        Text(
            text = label,
            style = MaterialTheme.typography.labelSmall,
            color = ForgeGuardPalette.TextMuted
        )
        Text(
            text = value,
            style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.SemiBold),
            color = ForgeGuardPalette.TextPrimary,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis
        )
    }
}

@Composable
private fun ReceiptPreviewPlaceholder(
    layer: InspectionLayer,
    isForged: Boolean,
    modifier: Modifier = Modifier
) {
    val bgBrush = when (layer) {
        InspectionLayer.ORIGINAL, InspectionLayer.COMPARE -> Brush.verticalGradient(
            listOf(Color(0xFF1D4ED8), Color(0xFF1E3A8A))
        )
        InspectionLayer.ELA -> Brush.verticalGradient(
            listOf(Color(0xFF0F172A), Color(0xFF1E293B))
        )
        InspectionLayer.HEATMAP -> Brush.verticalGradient(
            listOf(Color(0xFF1E293B), Color(0xFF7C2D12))
        )
    }
    Box(
        modifier = modifier
            .clip(RoundedCornerShape(10.dp))
            .background(bgBrush),
        contentAlignment = Alignment.Center
    ) {
        Canvas(modifier = Modifier.size(width = 108.dp, height = 152.dp)) {
            drawRoundRect(
                color = if (layer == InspectionLayer.ELA) Color(0xFF111827) else Color.White,
                cornerRadius = CornerRadius(14f, 14f),
                size = size
            )
            drawRoundRect(
                color = Color(0xFF007DFE),
                size = Size(size.width, size.height * 0.22f),
                cornerRadius = CornerRadius(14f, 14f)
            )
            if (isForged && layer != InspectionLayer.ORIGINAL) {
                drawCircle(
                    color = if (layer == InspectionLayer.HEATMAP) {
                        Color(0xCCEF4444)
                    } else {
                        Color(0xCC38BDF8)
                    },
                    radius = size.width * 0.22f,
                    center = Offset(size.width * 0.56f, size.height * 0.56f)
                )
            }
            for (row in 0..4) {
                val y = size.height * (0.34f + row * 0.11f)
                drawLine(
                    color = if (layer == InspectionLayer.ELA) Color(0xFF475569) else Color(0xFFCBD5E1),
                    start = Offset(size.width * 0.16f, y),
                    end = Offset(size.width * 0.84f, y),
                    strokeWidth = 6f
                )
            }
        }
        Surface(
            modifier = Modifier
                .align(Alignment.BottomEnd)
                .padding(8.dp),
            color = Color(0xCC0A1628),
            shape = RoundedCornerShape(6.dp)
        ) {
            Row(
                modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(4.dp)
            ) {
                Icon(
                    imageVector = Icons.Rounded.Image,
                    contentDescription = null,
                    tint = Color.White,
                    modifier = Modifier.size(12.dp)
                )
                Text(
                    text = layer.label,
                    style = MaterialTheme.typography.labelSmall,
                    color = Color.White
                )
            }
        }
    }
}

@Composable
fun InvalidRejectionCard(
    item: AnalyzedReceiptItem,
    initiallyExpanded: Boolean = true,
    modifier: Modifier = Modifier
) {
    var expanded by remember(item.id) { mutableStateOf(initiallyExpanded) }
    var checksExpanded by remember(item.id) { mutableStateOf(false) }

    val friendlyExplanation = humanizeRejectionReason(item.validation.reason)

    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.InvalidContainer,
        border = BorderStroke(1.dp, ForgeGuardPalette.InvalidBorder),
        shape = RoundedCornerShape(20.dp),
        shadowElevation = 1.dp
    ) {
        Column(modifier = Modifier.fillMaxWidth()) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .clickable { expanded = !expanded }
                    .padding(horizontal = 16.dp, vertical = 14.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Box(
                    modifier = Modifier
                        .size(42.dp)
                        .clip(CircleShape)
                        .background(Color(0xFFFEF3C7)),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.WarningAmber,
                        contentDescription = "Not a Downloaded GCash Receipt",
                        tint = ForgeGuardPalette.InvalidAmber,
                        modifier = Modifier.size(24.dp)
                    )
                }

                Column(
                    modifier = Modifier.weight(1f),
                    verticalArrangement = Arrangement.spacedBy(2.dp)
                ) {
                    Text(
                        text = "Not a Downloaded GCash Receipt",
                        style = MaterialTheme.typography.titleMedium.copy(fontWeight = FontWeight.Bold),
                        color = ForgeGuardPalette.InvalidAmber
                    )
                    Text(
                        text = item.displayName,
                        style = MaterialTheme.typography.bodySmall,
                        color = ForgeGuardPalette.TextSecondary,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                }

                Icon(
                    imageVector = if (expanded) Icons.Rounded.ExpandLess else Icons.Rounded.ExpandMore,
                    contentDescription = if (expanded) "Collapse details" else "Expand details",
                    tint = ForgeGuardPalette.InvalidAmber,
                    modifier = Modifier.size(22.dp)
                )
            }

            AnimatedVisibility(
                visible = expanded,
                enter = expandVertically() + fadeIn(),
                exit = shrinkVertically() + fadeOut()
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(start = 16.dp, end = 16.dp, bottom = 16.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    HorizontalDivider(color = ForgeGuardPalette.InvalidBorder)

                    Text(
                        text = friendlyExplanation,
                        style = MaterialTheme.typography.bodyMedium,
                        color = ForgeGuardPalette.TextPrimary
                    )

                    Surface(
                        color = Color.White,
                        border = BorderStroke(1.dp, ForgeGuardPalette.InvalidBorder),
                        shape = RoundedCornerShape(14.dp),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier.padding(14.dp),
                            verticalArrangement = Arrangement.spacedBy(8.dp)
                        ) {
                            DoDontRow(
                                allowed = true,
                                text = "Use the Download button inside the GCash app after paying"
                            )
                            DoDontRow(
                                allowed = false,
                                text = "Do not upload phone screenshots, photos, or other e-wallet receipts"
                            )
                        }
                    }

                    Text(
                        text = "No authenticity score was shown because this file is not a valid GCash receipt.",
                        style = MaterialTheme.typography.labelSmall,
                        color = ForgeGuardPalette.TextSecondary
                    )

                    // Collapsed technical checks expander
                    if (item.validation.checks.isNotEmpty()) {
                        Surface(
                            modifier = Modifier.fillMaxWidth(),
                            color = Color.White,
                            border = BorderStroke(1.dp, ForgeGuardPalette.InvalidBorder),
                            shape = RoundedCornerShape(12.dp)
                        ) {
                            Column(modifier = Modifier.fillMaxWidth()) {
                                Row(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .heightIn(min = 48.dp)
                                        .clickable { checksExpanded = !checksExpanded }
                                        .padding(horizontal = 12.dp, vertical = 10.dp),
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.SpaceBetween
                                ) {
                                    Text(
                                        text = "Show technical checks",
                                        style = MaterialTheme.typography.titleSmall,
                                        color = ForgeGuardPalette.InvalidAmber
                                    )
                                    Icon(
                                        imageVector = if (checksExpanded) Icons.Rounded.ExpandLess else Icons.Rounded.ExpandMore,
                                        contentDescription = if (checksExpanded) "Hide technical checks" else "Show technical checks",
                                        tint = ForgeGuardPalette.InvalidAmber,
                                        modifier = Modifier.size(18.dp)
                                    )
                                }
                                AnimatedVisibility(
                                    visible = checksExpanded,
                                    enter = expandVertically() + fadeIn(),
                                    exit = shrinkVertically() + fadeOut()
                                ) {
                                    Column(
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .padding(start = 12.dp, end = 12.dp, bottom = 12.dp),
                                        verticalArrangement = Arrangement.spacedBy(4.dp)
                                    ) {
                                        HorizontalDivider(color = ForgeGuardPalette.InvalidBorder)
                                        item.validation.checks.forEach { (key, value) ->
                                            DetailRow(
                                                label = key.replace('_', ' '),
                                                value = value
                                            )
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun DoDontRow(allowed: Boolean, text: String) {
    Row(
        verticalAlignment = Alignment.Top,
        horizontalArrangement = Arrangement.spacedBy(8.dp)
    ) {
        Icon(
            imageVector = if (allowed) Icons.Rounded.CheckCircle else Icons.Rounded.Cancel,
            contentDescription = if (allowed) "Accepted" else "Not accepted",
            tint = if (allowed) ForgeGuardPalette.AuthenticEmerald else ForgeGuardPalette.ForgedCrimson,
            modifier = Modifier
                .padding(top = 1.dp)
                .size(16.dp)
        )
        Text(
            text = text,
            style = MaterialTheme.typography.bodySmall,
            color = ForgeGuardPalette.TextSecondary
        )
    }
}

private fun humanizeRejectionReason(raw: String): String {
    val lower = raw.lowercase(Locale.US)
    return when {
        "status bar" in lower || "navigation bar" in lower || "screenshot" in lower ->
            "This looks like a phone screenshot instead of a saved receipt. Open GCash, tap the receipt's Download button, and try uploading that saved image."
        "aspect ratio" in lower || "landscape" in lower ->
            "This image is shaped differently from a tall GCash receipt. Please select the full vertical receipt saved directly from the GCash app."
        "dark" in lower ->
            "This image is too dark to be an official GCash receipt. Download the original white-and-blue receipt from GCash and upload it again."
        "resolution" in lower || "too low" in lower ->
            "This image is too small to read clearly. Please upload the full-size receipt saved from GCash."
        "non-gcash" in lower || "another wallet" in lower || "blue" in lower || "white" in lower ->
            "This image does not match the white card and blue border of an official GCash receipt. Other e-wallets and regular photos are not supported."
        else ->
            "This file does not look like an official downloaded GCash receipt. Please save the receipt using the GCash Download button and try again."
    }
}
