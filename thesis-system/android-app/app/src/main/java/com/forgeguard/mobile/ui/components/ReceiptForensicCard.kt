package com.forgeguard.mobile.ui.components

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.EnterTransition
import androidx.compose.animation.ExitTransition
import androidx.compose.animation.animateContentSize
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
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
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.model.AnalyzedReceiptItem
import com.forgeguard.mobile.model.CompareOverlayTarget
import com.forgeguard.mobile.model.InspectionLayer
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import com.forgeguard.mobile.ui.theme.ForgeGuardTokens
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.SpaceGroteskFontFamily
import com.forgeguard.mobile.ui.theme.pressScale
import com.forgeguard.mobile.ui.theme.rememberReducedMotion
import java.util.Locale
import kotlin.math.abs
import kotlin.math.round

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
    val reducedMotion = rememberReducedMotion()

    var expanded by remember(item.id) { mutableStateOf(initiallyExpanded) }
    var inspectionExpanded by remember(item.id) { mutableStateOf(false) }
    var techExpanded by remember(item.id) { mutableStateOf(false) }
    var activeLayer by remember(item.id) { mutableStateOf(InspectionLayer.COMPARE) }
    var compareTarget by remember(item.id) { mutableStateOf(CompareOverlayTarget.HIGHLIGHTS) }

    val cardSizeModifier = if (reducedMotion) {
        modifier.fillMaxWidth()
    } else {
        modifier
            .fillMaxWidth()
            .animateContentSize(
                animationSpec = spring(
                    dampingRatio = 0.85f,
                    stiffness = 360f
                )
            )
    }

    AnimatedContent(
        targetState = expanded,
        transitionSpec = {
            if (reducedMotion) {
                EnterTransition.None togetherWith ExitTransition.None
            } else {
                (fadeIn(tween(220, easing = FastOutSlowInEasing))) togetherWith
                    (fadeOut(tween(150, easing = FastOutSlowInEasing)))
            }
        },
        modifier = cardSizeModifier,
        label = "receiptCardExpandState"
    ) { isExpanded ->
        if (!isExpanded) {
            CollapsedReceiptRow(
                displayName = item.displayName,
                verdict = classification.verdict,
                confidence = classification.confidence,
                onClick = { expanded = true }
            )
        } else {
            val cardGradient = if (isForged) {
                Brush.verticalGradient(
                    listOf(ForgeGuardPalette.DangerCardTop, ForgeGuardPalette.DangerCardBottom)
                )
            } else {
                Brush.verticalGradient(
                    listOf(ForgeGuardPalette.SuccessCardTop, ForgeGuardPalette.SuccessCardBottom)
                )
            }
            val borderColor = if (isForged) ForgeGuardPalette.DangerBorder else ForgeGuardPalette.SuccessBorder
            val innerBg = if (isForged) ForgeGuardPalette.DangerInnerBg else ForgeGuardPalette.SuccessInnerBg
            val accentColor = if (isForged) ForgeGuardPalette.DangerRed else ForgeGuardPalette.SuccessGreen
            val softTextColor = if (isForged) ForgeGuardPalette.DangerTextSoft else ForgeGuardPalette.SuccessTextSoft
            val brightTextColor = if (isForged) ForgeGuardPalette.DangerTextBright else ForgeGuardPalette.SuccessTextBright
            val trackColor = if (isForged) ForgeGuardPalette.DangerTrack else ForgeGuardPalette.SuccessTrack

            val forgedFraction = classification.rawForgedProbability.coerceIn(0f, 1f)
            val authenticFraction = (1f - forgedFraction).coerceIn(0f, 1f)

            val heroInteraction = remember { MutableInteractionSource() }
            val inspectionInteraction = remember { MutableInteractionSource() }

            Surface(
                modifier = Modifier.fillMaxWidth(),
                color = Color.Transparent,
                border = BorderStroke(1.dp, borderColor),
                shape = RoundedCornerShape(ForgeGuardTokens.CardRadius)
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(cardGradient)
                        .padding(horizontal = 16.dp, vertical = 20.dp),
                    verticalArrangement = Arrangement.spacedBy(16.dp)
                ) {
                    // Hero Row: 104dp animated confidence ring + verdict info
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .heightIn(min = ForgeGuardTokens.MinTapTarget)
                            .clip(RoundedCornerShape(14.dp))
                            .clickable(
                                interactionSource = heroInteraction,
                                indication = null,
                                role = Role.Button,
                                onClickLabel = "Collapse receipt details",
                                onClick = { expanded = false }
                            ),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        AnimatedConfidenceRing(
                            itemKey = item.id,
                            targetConfidence = classification.confidence.coerceIn(0f, 1f),
                            accentColor = accentColor,
                            trackColor = trackColor,
                            subLabelColor = softTextColor,
                            reducedMotion = reducedMotion
                        )

                        Column(
                            modifier = Modifier.weight(1f),
                            verticalArrangement = Arrangement.spacedBy(8.dp)
                        ) {
                            VerdictPill(verdict = classification.verdict)

                            Text(
                                text = item.displayName,
                                style = MaterialTheme.typography.titleSmall.copy(
                                    fontFamily = InterFontFamily,
                                    fontWeight = FontWeight.SemiBold,
                                    fontSize = 14.sp,
                                    lineHeight = 19.sp
                                ),
                                color = ForgeGuardPalette.TextPrimary,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )

                            Text(
                                text = if (isForged) {
                                    "Unusual edits or fake template found"
                                } else {
                                    "No edits or fake template found"
                                },
                                style = MaterialTheme.typography.bodySmall.copy(
                                    fontFamily = InterFontFamily,
                                    fontWeight = FontWeight.Normal,
                                    fontSize = 13.sp,
                                    lineHeight = 18.sp
                                ),
                                color = softTextColor,
                                maxLines = 3
                            )
                        }
                    }

                    // Plain-English safety message box
                    Surface(
                        color = innerBg,
                        border = BorderStroke(1.dp, borderColor),
                        shape = RoundedCornerShape(ForgeGuardTokens.InnerRadius),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Row(
                            modifier = Modifier.padding(14.dp),
                            verticalAlignment = Alignment.Top,
                            horizontalArrangement = Arrangement.spacedBy(10.dp)
                        ) {
                            Icon(
                                imageVector = ForgeGuardIcons.InfoCircle,
                                contentDescription = null,
                                tint = brightTextColor,
                                modifier = Modifier
                                    .padding(top = 1.dp)
                                    .size(20.dp)
                            )
                            Text(
                                text = if (isForged) {
                                    buildAnnotatedString {
                                        withStyle(SpanStyle(fontWeight = FontWeight.Bold)) {
                                            append("Do not release items yet.")
                                        }
                                        append(" Always verify the balance inside your GCash app before releasing items.")
                                    }
                                } else {
                                    buildAnnotatedString {
                                        append("Nothing suspicious here. For big payments, still glance at your GCash balance before you release items.")
                                    }
                                },
                                style = MaterialTheme.typography.bodyMedium.copy(
                                    fontFamily = InterFontFamily,
                                    fontSize = 14.5.sp,
                                    lineHeight = 21.sp
                                ),
                                color = ForgeGuardPalette.TextPrimary
                            )
                        }
                    }

                    // Two animated probability bars
                    Column(
                        modifier = Modifier.fillMaxWidth(),
                        verticalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        if (isForged) {
                            AnimatedProbabilityBar(
                                label = "Forged",
                                fraction = forgedFraction,
                                valueText = formatCleanPct(forgedFraction),
                                valueColor = ForgeGuardPalette.DangerTextBright,
                                fillColor = ForgeGuardPalette.DangerRed,
                                trackColor = trackColor,
                                delayMs = 80
                            )
                            AnimatedProbabilityBar(
                                label = "Authentic",
                                fraction = authenticFraction,
                                valueText = formatCleanPct(authenticFraction),
                                valueColor = ForgeGuardPalette.TextMuted,
                                fillColor = ForgeGuardPalette.TextSubtle,
                                trackColor = trackColor,
                                delayMs = 180
                            )
                        } else {
                            AnimatedProbabilityBar(
                                label = "Authentic",
                                fraction = authenticFraction,
                                valueText = formatCleanPct(authenticFraction),
                                valueColor = ForgeGuardPalette.SuccessTextBright,
                                fillColor = ForgeGuardPalette.SuccessGreen,
                                trackColor = trackColor,
                                delayMs = 80
                            )
                            AnimatedProbabilityBar(
                                label = "Forged",
                                fraction = forgedFraction,
                                valueText = formatCleanPct(forgedFraction),
                                valueColor = ForgeGuardPalette.TextMuted,
                                fillColor = ForgeGuardPalette.TextSubtle,
                                trackColor = trackColor,
                                delayMs = 180
                            )
                        }
                    }

                    // Collapsed-by-default Forensic Inspection Disclosure
                    Column(modifier = Modifier.fillMaxWidth()) {
                        HorizontalDivider(color = borderColor.copy(alpha = 0.7f))

                        val chevronRotation by animateFloatAsState(
                            targetValue = if (inspectionExpanded) 180f else 0f,
                            animationSpec = if (reducedMotion) tween(0) else tween(200, easing = FastOutSlowInEasing),
                            label = "inspectChevron"
                        )

                        Row(
                            modifier = Modifier
                                .fillMaxWidth()
                                .heightIn(min = ForgeGuardTokens.MinTapTarget)
                                .clip(RoundedCornerShape(12.dp))
                                .pressScale(inspectionInteraction)
                                .clickable(
                                    interactionSource = inspectionInteraction,
                                    indication = null,
                                    role = Role.Button,
                                    onClick = { inspectionExpanded = !inspectionExpanded }
                                )
                                .padding(vertical = 4.dp),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.SpaceBetween
                        ) {
                            Text(
                                text = "Inspect scan visuals & details",
                                style = MaterialTheme.typography.labelLarge.copy(
                                    fontFamily = InterFontFamily,
                                    fontWeight = FontWeight.SemiBold,
                                    fontSize = 14.sp
                                ),
                                color = ForgeGuardPalette.TextPrimary
                            )
                            Icon(
                                imageVector = ForgeGuardIcons.ChevronDown,
                                contentDescription = if (inspectionExpanded) {
                                    "Hide scan visuals and details"
                                } else {
                                    "Show scan visuals and details"
                                },
                                tint = ForgeGuardPalette.TextMuted,
                                modifier = Modifier
                                    .size(20.dp)
                                    .rotate(chevronRotation)
                            )
                        }

                        AnimatedVisibility(
                            visible = inspectionExpanded,
                            enter = if (reducedMotion) EnterTransition.None else expandVertically(tween(240)) + fadeIn(tween(200)),
                            exit = if (reducedMotion) ExitTransition.None else shrinkVertically(tween(180)) + fadeOut(tween(150))
                        ) {
                            Column(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .padding(top = 8.dp),
                                verticalArrangement = Arrangement.spacedBy(12.dp)
                            ) {
                                // Dark segmented layer switcher: Compare | Original | Edit Scan | Highlights
                                Surface(
                                    color = ForgeGuardPalette.Background,
                                    border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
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
                                            val tabInteraction = remember { MutableInteractionSource() }
                                            Surface(
                                                modifier = Modifier
                                                    .weight(1f)
                                                    .heightIn(min = ForgeGuardTokens.MinTapTarget)
                                                    .pressScale(tabInteraction)
                                                    .clip(RoundedCornerShape(10.dp))
                                                    .clickable(
                                                        interactionSource = tabInteraction,
                                                        indication = null,
                                                        role = Role.Tab,
                                                        onClick = { activeLayer = layer }
                                                    ),
                                                color = if (selected) ForgeGuardPalette.NavActivePill else Color.Transparent,
                                                border = if (selected) {
                                                    BorderStroke(1.dp, ForgeGuardPalette.PrimaryBlueBorder)
                                                } else {
                                                    null
                                                },
                                                shape = RoundedCornerShape(10.dp)
                                            ) {
                                                Box(
                                                    contentAlignment = Alignment.Center,
                                                    modifier = Modifier.padding(horizontal = 4.dp)
                                                ) {
                                                    Text(
                                                        text = layer.label,
                                                        style = MaterialTheme.typography.labelSmall.copy(
                                                            fontFamily = InterFontFamily,
                                                            fontWeight = FontWeight.SemiBold,
                                                            fontSize = 11.5.sp
                                                        ),
                                                        color = if (selected) {
                                                            ForgeGuardPalette.TextPrimary
                                                        } else {
                                                            ForgeGuardPalette.TextMuted
                                                        },
                                                        maxLines = 1,
                                                        softWrap = false,
                                                        overflow = TextOverflow.Ellipsis
                                                    )
                                                }
                                            }
                                        }
                                    }
                                }

                                // Dark image viewport
                                Surface(
                                    modifier = Modifier.fillMaxWidth(),
                                    color = ForgeGuardPalette.Background,
                                    border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                                    shape = RoundedCornerShape(16.dp)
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
                                            if (activeBitmap != null && !activeBitmap.isRecycled) {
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
                                            style = MaterialTheme.typography.labelSmall.copy(
                                                fontFamily = InterFontFamily,
                                                fontSize = 12.sp
                                            ),
                                            color = ForgeGuardPalette.TextMuted
                                        )
                                    }
                                }

                                // Nested collapsible Technical Details
                                Surface(
                                    modifier = Modifier.fillMaxWidth(),
                                    color = ForgeGuardPalette.CardSubtle,
                                    border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                                    shape = RoundedCornerShape(14.dp)
                                ) {
                                    Column(modifier = Modifier.fillMaxWidth()) {
                                        val techChevronRotation by animateFloatAsState(
                                            targetValue = if (techExpanded) 180f else 0f,
                                            animationSpec = if (reducedMotion) tween(0) else tween(200, easing = FastOutSlowInEasing),
                                            label = "techChevron"
                                        )
                                        val techInteraction = remember { MutableInteractionSource() }
                                        Row(
                                            modifier = Modifier
                                                .fillMaxWidth()
                                                .heightIn(min = ForgeGuardTokens.MinTapTarget)
                                                .clip(RoundedCornerShape(14.dp))
                                                .pressScale(techInteraction)
                                                .clickable(
                                                    interactionSource = techInteraction,
                                                    indication = null,
                                                    role = Role.Button,
                                                    onClick = { techExpanded = !techExpanded }
                                                )
                                                .padding(horizontal = 14.dp, vertical = 10.dp),
                                            verticalAlignment = Alignment.CenterVertically,
                                            horizontalArrangement = Arrangement.SpaceBetween
                                        ) {
                                            Row(
                                                verticalAlignment = Alignment.CenterVertically,
                                                horizontalArrangement = Arrangement.spacedBy(8.dp)
                                            ) {
                                                Icon(
                                                    imageVector = ForgeGuardIcons.ShieldOutline,
                                                    contentDescription = null,
                                                    tint = ForgeGuardPalette.TextMuted,
                                                    modifier = Modifier.size(16.dp)
                                                )
                                                Text(
                                                    text = "Technical Details",
                                                    style = MaterialTheme.typography.titleSmall.copy(
                                                        fontFamily = InterFontFamily,
                                                        fontWeight = FontWeight.SemiBold,
                                                        fontSize = 13.5.sp
                                                    ),
                                                    color = ForgeGuardPalette.TextPrimary
                                                )
                                            }
                                            Icon(
                                                imageVector = ForgeGuardIcons.ChevronDown,
                                                contentDescription = if (techExpanded) {
                                                    "Hide technical details"
                                                } else {
                                                    "Show technical details"
                                                },
                                                tint = ForgeGuardPalette.TextMuted,
                                                modifier = Modifier
                                                    .size(18.dp)
                                                    .rotate(techChevronRotation)
                                            )
                                        }

                                        AnimatedVisibility(
                                            visible = techExpanded,
                                            enter = if (reducedMotion) EnterTransition.None else expandVertically(tween(220)) + fadeIn(tween(180)),
                                            exit = if (reducedMotion) ExitTransition.None else shrinkVertically(tween(160)) + fadeOut(tween(140))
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
                                                        accentColor = ForgeGuardPalette.TextPrimary,
                                                        modifier = Modifier.weight(1f)
                                                    )
                                                    MetricChip(
                                                        label = "Memory",
                                                        value = String.format(Locale.US, "%.1f MB", classification.memoryUsedMb),
                                                        accentColor = ForgeGuardPalette.TextPrimary,
                                                        modifier = Modifier.weight(1f)
                                                    )
                                                }
                                                DetailRow("Model", classification.modelName, numericValue = false)
                                                DetailRow(
                                                    "Forged Score",
                                                    String.format(Locale.US, "%.4f (Cutoff 0.50)", classification.rawForgedProbability),
                                                    numericValue = true
                                                )
                                                DetailRow(
                                                    "ELA Stats",
                                                    String.format(
                                                        Locale.US,
                                                        "Mean %.1f | Peak %.0f | Var %.1f",
                                                        classification.elaMetrics.meanError,
                                                        classification.elaMetrics.maxPeak,
                                                        classification.elaMetrics.variance
                                                    ),
                                                    numericValue = true
                                                )
                                                DetailRow("Privacy", "100% offline on device, zero database", numericValue = false)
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
}

@Composable
private fun CollapsedReceiptRow(
    displayName: String,
    verdict: ReceiptVerdict,
    confidence: Float? = null,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val pctSuffix = confidence?.let { "  \u00B7  ${formatCleanPct(it)}" }.orEmpty()
    val (icon, iconTint, verdictLabel, verdictColor) = when (verdict) {
        ReceiptVerdict.AUTHENTIC -> CollapsedVisual(
            icon = ForgeGuardIcons.CheckCircle,
            iconTint = ForgeGuardPalette.SuccessGreen,
            label = "Looks authentic$pctSuffix",
            labelColor = ForgeGuardPalette.SuccessTextBright
        )
        ReceiptVerdict.FORGED -> CollapsedVisual(
            icon = ForgeGuardIcons.WarningTriangle,
            iconTint = ForgeGuardPalette.DangerRed,
            label = "Likely forged$pctSuffix",
            labelColor = ForgeGuardPalette.DangerTextBright
        )
        ReceiptVerdict.INVALID -> CollapsedVisual(
            icon = ForgeGuardIcons.WarningTriangle,
            iconTint = ForgeGuardPalette.WarningAmber,
            label = "Not a GCash receipt",
            labelColor = ForgeGuardPalette.WarningAmber
        )
    }

    val interactionSource = remember { MutableInteractionSource() }

    Surface(
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = 64.dp)
            .pressScale(interactionSource)
            .clip(RoundedCornerShape(ForgeGuardTokens.RowCardRadius))
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                role = Role.Button,
                onClickLabel = "Expand receipt result",
                onClick = onClick
            ),
        color = ForgeGuardPalette.Card,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = RoundedCornerShape(ForgeGuardTokens.RowCardRadius)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 16.dp, vertical = 12.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Icon(
                imageVector = icon,
                contentDescription = verdictLabel,
                tint = iconTint,
                modifier = Modifier.size(26.dp)
            )

            Column(
                modifier = Modifier.weight(1f),
                verticalArrangement = Arrangement.spacedBy(2.dp)
            ) {
                Text(
                    text = displayName,
                    style = MaterialTheme.typography.titleSmall.copy(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.SemiBold,
                        fontSize = 15.sp,
                        lineHeight = 20.sp
                    ),
                    color = ForgeGuardPalette.TextPrimary,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
                Text(
                    text = verdictLabel,
                    style = MaterialTheme.typography.bodySmall.copy(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.Medium,
                        fontSize = 13.sp,
                        lineHeight = 17.sp
                    ),
                    color = verdictColor,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }

            Icon(
                imageVector = ForgeGuardIcons.ChevronRight,
                contentDescription = "Expand details",
                tint = ForgeGuardPalette.TextMuted,
                modifier = Modifier.size(20.dp)
            )
        }
    }
}

private data class CollapsedVisual(
    val icon: androidx.compose.ui.graphics.vector.ImageVector,
    val iconTint: Color,
    val label: String,
    val labelColor: Color
)

@Composable
private fun AnimatedConfidenceRing(
    itemKey: String,
    targetConfidence: Float,
    accentColor: Color,
    trackColor: Color,
    subLabelColor: Color,
    reducedMotion: Boolean,
    modifier: Modifier = Modifier
) {
    val ringProgress = remember(itemKey) {
        Animatable(if (reducedMotion) targetConfidence else 0f)
    }

    LaunchedEffect(itemKey, targetConfidence, reducedMotion) {
        if (reducedMotion) {
            ringProgress.snapTo(targetConfidence)
        } else {
            ringProgress.snapTo(0f)
            ringProgress.animateTo(
                targetValue = targetConfidence,
                animationSpec = tween(durationMillis = 720, easing = FastOutSlowInEasing)
            )
        }
    }

    val currentProgress = ringProgress.value.coerceIn(0f, 1f)
    val pctText = formatCleanPct(currentProgress)

    Box(
        modifier = modifier
            .size(104.dp)
            .semantics {
                contentDescription = "$pctText confidence"
            },
        contentAlignment = Alignment.Center
    ) {
        Canvas(modifier = Modifier.size(104.dp)) {
            val glowStrokeWidth = 13.dp.toPx()
            val mainStrokeWidth = 8.5.dp.toPx()
            val inset = glowStrokeWidth / 2f
            val arcDiameter = size.minDimension - inset * 2f
            val arcTopLeft = Offset(inset, inset)
            val arcSize = Size(arcDiameter, arcDiameter)
            val sweepAngle = 360f * currentProgress

            // Background track circle
            drawArc(
                color = trackColor,
                startAngle = 0f,
                sweepAngle = 360f,
                useCenter = false,
                topLeft = arcTopLeft,
                size = arcSize,
                style = Stroke(width = mainStrokeWidth, cap = StrokeCap.Round)
            )

            if (sweepAngle > 0.5f) {
                // Outer subtle glow arc
                drawArc(
                    color = accentColor.copy(alpha = 0.16f),
                    startAngle = -90f,
                    sweepAngle = sweepAngle,
                    useCenter = false,
                    topLeft = arcTopLeft,
                    size = arcSize,
                    style = Stroke(width = glowStrokeWidth, cap = StrokeCap.Round)
                )

                // Main progress arc
                drawArc(
                    color = accentColor,
                    startAngle = -90f,
                    sweepAngle = sweepAngle,
                    useCenter = false,
                    topLeft = arcTopLeft,
                    size = arcSize,
                    style = Stroke(width = mainStrokeWidth, cap = StrokeCap.Round)
                )
            }
        }

        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center,
            modifier = Modifier.padding(horizontal = 10.dp)
        ) {
            Text(
                text = pctText,
                style = MaterialTheme.typography.titleLarge.copy(
                    fontFamily = SpaceGroteskFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 22.sp,
                    lineHeight = 24.sp,
                    letterSpacing = (-0.5).sp
                ),
                color = ForgeGuardPalette.TextPrimary,
                maxLines = 1,
                softWrap = false
            )
            Text(
                text = "sure",
                style = MaterialTheme.typography.labelSmall.copy(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 11.sp,
                    lineHeight = 13.sp
                ),
                color = subLabelColor,
                maxLines = 1,
                softWrap = false
            )
        }
    }
}

@Composable
private fun DetailRow(
    label: String,
    value: String,
    numericValue: Boolean = false
) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.SpaceBetween,
        verticalAlignment = Alignment.Top
    ) {
        Text(
            text = label,
            style = MaterialTheme.typography.labelSmall.copy(
                fontFamily = InterFontFamily,
                fontSize = 12.sp
            ),
            color = ForgeGuardPalette.TextMuted,
            modifier = Modifier.padding(end = 12.dp)
        )
        Text(
            text = value,
            style = MaterialTheme.typography.labelSmall.copy(
                fontFamily = if (numericValue) SpaceGroteskFontFamily else InterFontFamily,
                fontWeight = FontWeight.SemiBold,
                fontSize = 12.sp
            ),
            color = ForgeGuardPalette.TextPrimary,
            textAlign = TextAlign.End,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
            modifier = Modifier.weight(1f, fill = false)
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
            listOf(Color(0xFF142A5E), Color(0xFF0E1D40))
        )
        InspectionLayer.ELA -> Brush.verticalGradient(
            listOf(Color(0xFF0A101F), Color(0xFF152038))
        )
        InspectionLayer.HEATMAP -> Brush.verticalGradient(
            listOf(Color(0xFF141B2D), Color(0xFF4A1F18))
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
                color = if (layer == InspectionLayer.ELA) Color(0xFF111827) else Color(0xFFF1F5FF),
                cornerRadius = CornerRadius(14f, 14f),
                size = size
            )
            drawRoundRect(
                color = Color(0xFF2F6BFF),
                size = Size(size.width, size.height * 0.22f),
                cornerRadius = CornerRadius(14f, 14f)
            )
            if (isForged && layer != InspectionLayer.ORIGINAL) {
                drawCircle(
                    color = if (layer == InspectionLayer.HEATMAP) {
                        Color(0xCCFF6B7A)
                    } else {
                        Color(0xCC7FA6FF)
                    },
                    radius = size.width * 0.22f,
                    center = Offset(size.width * 0.56f, size.height * 0.56f)
                )
            }
            for (row in 0..4) {
                val y = size.height * (0.34f + row * 0.11f)
                drawLine(
                    color = if (layer == InspectionLayer.ELA) Color(0xFF35487A) else Color(0xFFCBD5E1),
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
            color = Color(0xD90A101F),
            border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
            shape = RoundedCornerShape(6.dp)
        ) {
            Row(
                modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(4.dp)
            ) {
                Icon(
                    imageVector = ForgeGuardIcons.PhotoGallery,
                    contentDescription = null,
                    tint = ForgeGuardPalette.TextPrimary,
                    modifier = Modifier.size(12.dp)
                )
                Text(
                    text = layer.label,
                    style = MaterialTheme.typography.labelSmall.copy(
                        fontFamily = InterFontFamily,
                        fontSize = 11.sp
                    ),
                    color = ForgeGuardPalette.TextPrimary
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
    val reducedMotion = rememberReducedMotion()
    var expanded by remember(item.id) { mutableStateOf(initiallyExpanded) }
    var checksExpanded by remember(item.id) { mutableStateOf(false) }

    val friendlyExplanation = humanizeRejectionReason(item.validation.reason)

    val cardSizeModifier = if (reducedMotion) {
        modifier.fillMaxWidth()
    } else {
        modifier
            .fillMaxWidth()
            .animateContentSize(
                animationSpec = spring(
                    dampingRatio = 0.85f,
                    stiffness = 360f
                )
            )
    }

    AnimatedContent(
        targetState = expanded,
        transitionSpec = {
            if (reducedMotion) {
                EnterTransition.None togetherWith ExitTransition.None
            } else {
                (fadeIn(tween(220, easing = FastOutSlowInEasing))) togetherWith
                    (fadeOut(tween(150, easing = FastOutSlowInEasing)))
            }
        },
        modifier = cardSizeModifier,
        label = "invalidCardExpandState"
    ) { isExpanded ->
        if (!isExpanded) {
            CollapsedReceiptRow(
                displayName = item.displayName,
                verdict = ReceiptVerdict.INVALID,
                onClick = { expanded = true }
            )
        } else {
            val cardGradient = Brush.verticalGradient(
                listOf(ForgeGuardPalette.WarningCardTop, ForgeGuardPalette.WarningCardBottom)
            )
            val heroInteraction = remember { MutableInteractionSource() }

            Surface(
                modifier = Modifier.fillMaxWidth(),
                color = Color.Transparent,
                border = BorderStroke(1.dp, ForgeGuardPalette.WarningBorder),
                shape = RoundedCornerShape(ForgeGuardTokens.CardRadius)
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(cardGradient)
                        .padding(horizontal = 16.dp, vertical = 20.dp),
                    verticalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    // Header row (clickable to collapse in multi-receipt batches)
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .heightIn(min = ForgeGuardTokens.MinTapTarget)
                            .clip(RoundedCornerShape(12.dp))
                            .clickable(
                                interactionSource = heroInteraction,
                                indication = null,
                                role = Role.Button,
                                onClickLabel = "Collapse rejection details",
                                onClick = { expanded = false }
                            ),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(48.dp)
                                .clip(CircleShape)
                                .background(ForgeGuardPalette.WarningAmber.copy(alpha = 0.14f)),
                            contentAlignment = Alignment.Center
                        ) {
                            Icon(
                                imageVector = ForgeGuardIcons.WarningTriangle,
                                contentDescription = "Not a GCash receipt",
                                tint = ForgeGuardPalette.WarningAmber,
                                modifier = Modifier.size(26.dp)
                            )
                        }

                        Column(
                            modifier = Modifier.weight(1f),
                            verticalArrangement = Arrangement.spacedBy(6.dp)
                        ) {
                            VerdictPill(verdict = ReceiptVerdict.INVALID)
                            Text(
                                text = item.displayName,
                                style = MaterialTheme.typography.titleSmall.copy(
                                    fontFamily = InterFontFamily,
                                    fontWeight = FontWeight.SemiBold,
                                    fontSize = 14.sp,
                                    lineHeight = 19.sp
                                ),
                                color = ForgeGuardPalette.TextPrimary,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                        }
                    }

                    Text(
                        text = friendlyExplanation,
                        style = MaterialTheme.typography.bodyMedium.copy(
                            fontFamily = InterFontFamily,
                            fontSize = 14.5.sp,
                            lineHeight = 21.sp
                        ),
                        color = ForgeGuardPalette.TextPrimary
                    )

                    // Dark Do/Don't inner box
                    Surface(
                        color = ForgeGuardPalette.WarningInnerBg,
                        border = BorderStroke(1.dp, ForgeGuardPalette.WarningBorder),
                        shape = RoundedCornerShape(ForgeGuardTokens.InnerRadius),
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        Column(
                            modifier = Modifier.padding(14.dp),
                            verticalArrangement = Arrangement.spacedBy(10.dp)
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
                        style = MaterialTheme.typography.labelSmall.copy(
                            fontFamily = InterFontFamily,
                            fontSize = 12.sp,
                            lineHeight = 17.sp
                        ),
                        color = ForgeGuardPalette.WarningTextSoft
                    )

                    if (item.validation.checks.isNotEmpty()) {
                        Surface(
                            modifier = Modifier.fillMaxWidth(),
                            color = ForgeGuardPalette.WarningInnerBg,
                            border = BorderStroke(1.dp, ForgeGuardPalette.WarningBorder),
                            shape = RoundedCornerShape(14.dp)
                        ) {
                            Column(modifier = Modifier.fillMaxWidth()) {
                                val checksChevronRotation by animateFloatAsState(
                                    targetValue = if (checksExpanded) 180f else 0f,
                                    animationSpec = if (reducedMotion) tween(0) else tween(200, easing = FastOutSlowInEasing),
                                    label = "checksChevron"
                                )
                                val checksInteraction = remember { MutableInteractionSource() }
                                Row(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .heightIn(min = ForgeGuardTokens.MinTapTarget)
                                        .clip(RoundedCornerShape(14.dp))
                                        .pressScale(checksInteraction)
                                        .clickable(
                                            interactionSource = checksInteraction,
                                            indication = null,
                                            role = Role.Button,
                                            onClick = { checksExpanded = !checksExpanded }
                                        )
                                        .padding(horizontal = 14.dp, vertical = 10.dp),
                                    verticalAlignment = Alignment.CenterVertically,
                                    horizontalArrangement = Arrangement.SpaceBetween
                                ) {
                                    Text(
                                        text = "Show technical checks",
                                        style = MaterialTheme.typography.titleSmall.copy(
                                            fontFamily = InterFontFamily,
                                            fontWeight = FontWeight.SemiBold,
                                            fontSize = 13.5.sp
                                        ),
                                        color = ForgeGuardPalette.WarningAmber
                                    )
                                    Icon(
                                        imageVector = ForgeGuardIcons.ChevronDown,
                                        contentDescription = if (checksExpanded) {
                                            "Hide technical checks"
                                        } else {
                                            "Show technical checks"
                                        },
                                        tint = ForgeGuardPalette.WarningAmber,
                                        modifier = Modifier
                                            .size(18.dp)
                                            .rotate(checksChevronRotation)
                                    )
                                }
                                AnimatedVisibility(
                                    visible = checksExpanded,
                                    enter = if (reducedMotion) EnterTransition.None else expandVertically(tween(220)) + fadeIn(tween(180)),
                                    exit = if (reducedMotion) ExitTransition.None else shrinkVertically(tween(160)) + fadeOut(tween(140))
                                ) {
                                    Column(
                                        modifier = Modifier
                                            .fillMaxWidth()
                                            .padding(start = 14.dp, end = 14.dp, bottom = 14.dp),
                                        verticalArrangement = Arrangement.spacedBy(6.dp)
                                    ) {
                                        HorizontalDivider(color = ForgeGuardPalette.WarningBorder)
                                        item.validation.checks.forEach { (key, value) ->
                                            DetailRow(
                                                label = key.replace('_', ' '),
                                                value = value,
                                                numericValue = true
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
        horizontalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        Icon(
            imageVector = if (allowed) ForgeGuardIcons.CheckCircle else ForgeGuardIcons.BlockCircle,
            contentDescription = if (allowed) "Accepted" else "Not accepted",
            tint = if (allowed) ForgeGuardPalette.SuccessGreen else ForgeGuardPalette.DangerRed,
            modifier = Modifier
                .padding(top = 1.dp)
                .size(18.dp)
        )
        Text(
            text = text,
            style = MaterialTheme.typography.bodySmall.copy(
                fontFamily = InterFontFamily,
                fontSize = 13.5.sp,
                lineHeight = 19.sp
            ),
            color = ForgeGuardPalette.TextPrimary
        )
    }
}

internal fun formatCleanPct(fraction: Float): String {
    val pct = fraction.coerceIn(0f, 1f) * 100f
    if (pct > 0f && pct < 0.1f) return "<0.1%"
    if (pct > 99.9f && pct < 100f) return "99.9%"
    val roundedTenth = round(pct * 10f) / 10f
    val roundedInt = round(roundedTenth)
    return if (abs(roundedTenth - roundedInt) < 0.05f) {
        String.format(Locale.US, "%.0f%%", roundedInt)
    } else {
        String.format(Locale.US, "%.1f%%", roundedTenth)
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
