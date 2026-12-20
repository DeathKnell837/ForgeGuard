package com.forgeguard.mobile.ui.screens

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.EnterTransition
import androidx.compose.animation.ExitTransition
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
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
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.ripple
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.BatchSummary
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.ui.components.ForgeGuardIcons
import com.forgeguard.mobile.ui.components.ForgeGuardLogoTile
import com.forgeguard.mobile.ui.components.InlineNoticeBanner
import com.forgeguard.mobile.ui.components.LiveViewfinderScanCard
import com.forgeguard.mobile.ui.components.MetricChip
import com.forgeguard.mobile.ui.components.OfflineStatusChip
import com.forgeguard.mobile.ui.components.ReceiptForensicCard
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import com.forgeguard.mobile.ui.theme.ForgeGuardTokens
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.SpaceGroteskFontFamily
import com.forgeguard.mobile.ui.theme.pressScale
import com.forgeguard.mobile.ui.theme.rememberReducedMotion
import java.util.Locale

private enum class AnalyzeViewMode {
    HOME,
    SCANNING,
    RESULTS
}

@Composable
fun AnalyzeScreen(
    state: AnalyzeUiState,
    onSelectMultiple: () -> Unit,
    onSelectSingle: () -> Unit,
    onSelectSample: (SamplePreset) -> Unit,
    onClearResults: () -> Unit,
    modifier: Modifier = Modifier,
    contentBottomPadding: Dp = ForgeGuardTokens.BottomNavHeight
) {
    val haptics = LocalHapticFeedback.current
    val reducedMotion = rememberReducedMotion()
    val density = LocalDensity.current
    val verticalSlidePx = with(density) { 14.dp.roundToPx() }

    LaunchedEffect(state.lastResultEventId) {
        if (state.lastResultEventId > 0L && state.items.isNotEmpty()) {
            haptics.performHapticFeedback(HapticFeedbackType.LongPress)
        }
    }

    val viewMode = when {
        state.liveScan != null -> AnalyzeViewMode.SCANNING
        state.items.isNotEmpty() -> AnalyzeViewMode.RESULTS
        else -> AnalyzeViewMode.HOME
    }

    BackHandler(enabled = state.items.isNotEmpty() && state.liveScan == null) {
        onClearResults()
    }

    // Keep unused parameter referenced safely for API compatibility with MainActivity/Previews
    val _singlePickerFallback = onSelectSingle
    @Suppress("UNUSED_EXPRESSION")
    _singlePickerFallback

    Box(
        modifier = modifier
            .fillMaxSize()
            .drawAtmosphericBackground()
    ) {
        AnimatedContent(
            targetState = viewMode,
            transitionSpec = {
                if (reducedMotion) {
                    EnterTransition.None togetherWith ExitTransition.None
                } else {
                    (fadeIn(tween(240, easing = FastOutSlowInEasing)) +
                        slideInVertically(tween(280, easing = FastOutSlowInEasing)) { verticalSlidePx }) togetherWith
                        (fadeOut(tween(180, easing = FastOutSlowInEasing)) +
                            slideOutVertically(tween(200, easing = FastOutSlowInEasing)) { -verticalSlidePx / 2 })
                }
            },
            label = "analyzeViewMode"
        ) { mode ->
            when (mode) {
                AnalyzeViewMode.HOME -> HomeView(
                    state = state,
                    contentBottomPadding = contentBottomPadding,
                    onSelectMultiple = onSelectMultiple,
                    onSelectSample = onSelectSample
                )
                AnalyzeViewMode.SCANNING -> ScanningView(
                    state = state,
                    contentBottomPadding = contentBottomPadding
                )
                AnalyzeViewMode.RESULTS -> ResultsView(
                    state = state,
                    contentBottomPadding = contentBottomPadding,
                    onSelectMultiple = onSelectMultiple,
                    onClearResults = onClearResults
                )
            }
        }
    }
}

internal fun Modifier.drawAtmosphericBackground(): Modifier = drawBehind {
    drawRect(color = ForgeGuardPalette.Background)
    val glowRadius = size.width * 1.15f
    drawCircle(
        brush = Brush.radialGradient(
            colors = listOf(
                ForgeGuardPalette.BackgroundGlowTop.copy(alpha = 0.88f),
                ForgeGuardPalette.BackgroundGlowTop.copy(alpha = 0.28f),
                ForgeGuardPalette.Background.copy(alpha = 0f)
            ),
            center = Offset(size.width * 0.5f, size.width * 0.04f),
            radius = glowRadius
        ),
        radius = glowRadius,
        center = Offset(size.width * 0.5f, size.width * 0.04f)
    )
}

@Composable
private fun HomeView(
    state: AnalyzeUiState,
    contentBottomPadding: Dp,
    onSelectMultiple: () -> Unit,
    onSelectSample: (SamplePreset) -> Unit
) {
    val reducedMotion = rememberReducedMotion()

    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .statusBarsPadding(),
        contentPadding = PaddingValues(
            start = ForgeGuardTokens.ScreenHorizontalPadding,
            end = ForgeGuardTokens.ScreenHorizontalPadding,
            top = 18.dp,
            bottom = contentBottomPadding + 20.dp
        ),
        verticalArrangement = Arrangement.spacedBy(22.dp)
    ) {
        item(key = "home_header") {
            StaggeredEntrance(index = 0, reducedMotion = reducedMotion) {
                BrandTopHeader()
            }
        }

        item(key = "home_hero") {
            StaggeredEntrance(index = 1, reducedMotion = reducedMotion) {
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text(
                        text = "Is this receipt real?",
                        style = TextStyle(
                            fontFamily = SpaceGroteskFontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 32.sp,
                            lineHeight = 38.sp,
                            letterSpacing = (-0.5).sp
                        ),
                        color = ForgeGuardPalette.TextPrimary
                    )
                    Text(
                        text = "Add a GCash receipt and get a clear verdict in seconds, right on your phone.",
                        style = TextStyle(
                            fontFamily = InterFontFamily,
                            fontWeight = FontWeight.Normal,
                            fontSize = 15.sp,
                            lineHeight = 22.sp
                        ),
                        color = ForgeGuardPalette.TextMuted
                    )
                }
            }
        }

        item(key = "home_upload_card") {
            StaggeredEntrance(index = 2, reducedMotion = reducedMotion) {
                DashedUploadCard(
                    enabled = !state.isAnalyzing,
                    reducedMotion = reducedMotion,
                    onSelectMultiple = onSelectMultiple
                )
            }
        }

        if (!state.errorMessage.isNullOrBlank()) {
            item(key = "home_error") {
                InlineNoticeBanner(
                    title = "Could not read image",
                    message = state.errorMessage,
                    accent = ForgeGuardPalette.DangerRed,
                    bg = ForgeGuardPalette.DangerCardBg,
                    border = ForgeGuardPalette.DangerBorder,
                    icon = ForgeGuardIcons.WarningTriangle
                )
            }
        }

        item(key = "home_samples") {
            StaggeredEntrance(index = 3, reducedMotion = reducedMotion) {
                Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Text(
                        text = "TRY A SAMPLE",
                        style = TextStyle(
                            fontFamily = InterFontFamily,
                            fontWeight = FontWeight.SemiBold,
                            fontSize = 12.sp,
                            lineHeight = 16.sp,
                            letterSpacing = 0.8.sp
                        ),
                        color = ForgeGuardPalette.TextMuted
                    )
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(10.dp)
                    ) {
                        SampleTile(
                            label = SamplePreset.AUTHENTIC.label,
                            icon = ForgeGuardIcons.CheckCircle,
                            tint = ForgeGuardPalette.SuccessGreen,
                            iconBg = ForgeGuardPalette.SuccessCardBg,
                            enabled = !state.isAnalyzing,
                            onClick = { onSelectSample(SamplePreset.AUTHENTIC) },
                            modifier = Modifier.weight(1f)
                        )
                        SampleTile(
                            label = SamplePreset.EDITED.label,
                            icon = ForgeGuardIcons.EditPencil,
                            tint = ForgeGuardPalette.WarningAmber,
                            iconBg = ForgeGuardPalette.WarningCardBg,
                            enabled = !state.isAnalyzing,
                            onClick = { onSelectSample(SamplePreset.EDITED) },
                            modifier = Modifier.weight(1f)
                        )
                        SampleTile(
                            label = SamplePreset.GENERATED.label,
                            icon = ForgeGuardIcons.SparkleBurst,
                            tint = ForgeGuardPalette.DangerRed,
                            iconBg = ForgeGuardPalette.DangerCardBg,
                            enabled = !state.isAnalyzing,
                            onClick = { onSelectSample(SamplePreset.GENERATED) },
                            modifier = Modifier.weight(1f)
                        )
                    }
                }
            }
        }

        item(key = "home_privacy_note") {
            StaggeredEntrance(index = 4, reducedMotion = reducedMotion) {
                PrivacyNoteCard()
            }
        }
    }
}

@Composable
private fun ScanningView(
    state: AnalyzeUiState,
    contentBottomPadding: Dp
) {
    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .statusBarsPadding(),
        contentPadding = PaddingValues(
            start = ForgeGuardTokens.ScreenHorizontalPadding,
            end = ForgeGuardTokens.ScreenHorizontalPadding,
            top = 18.dp,
            bottom = contentBottomPadding + 20.dp
        ),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        item(key = "scan_header") {
            BrandTopHeader()
        }

        state.liveScan?.let { scan ->
            item(key = "live_scanner_card") {
                LiveViewfinderScanCard(scan = scan)
            }
        }

        if (state.items.isNotEmpty()) {
            item(key = "scan_completed_label") {
                Text(
                    text = "CHECKED SO FAR",
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.SemiBold,
                        fontSize = 12.sp,
                        lineHeight = 16.sp,
                        letterSpacing = 0.8.sp
                    ),
                    color = ForgeGuardPalette.TextMuted
                )
            }
            itemsIndexed(
                items = state.items,
                key = { _, item -> item.id }
            ) { _, item ->
                ReceiptForensicCard(
                    item = item,
                    initiallyExpanded = false
                )
            }
        }
    }
}

@Composable
private fun ResultsView(
    state: AnalyzeUiState,
    contentBottomPadding: Dp,
    onSelectMultiple: () -> Unit,
    onClearResults: () -> Unit
) {
    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .statusBarsPadding(),
        contentPadding = PaddingValues(
            start = ForgeGuardTokens.ScreenHorizontalPadding,
            end = ForgeGuardTokens.ScreenHorizontalPadding,
            top = 18.dp,
            bottom = contentBottomPadding + 20.dp
        ),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        item(key = "results_header") {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween
                ) {
                    Text(
                        text = "Results",
                        style = TextStyle(
                            fontFamily = SpaceGroteskFontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 28.sp,
                            lineHeight = 34.sp,
                            letterSpacing = (-0.4).sp
                        ),
                        color = ForgeGuardPalette.TextPrimary,
                        modifier = Modifier.weight(1f)
                    )
                    ClearResultsButton(onClick = onClearResults)
                }
                Text(
                    text = "Checked privately on your phone. Nothing is saved.",
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.Normal,
                        fontSize = 13.sp,
                        lineHeight = 18.sp
                    ),
                    color = ForgeGuardPalette.TextMuted
                )
            }
        }

        if (!state.capWarningMessage.isNullOrBlank()) {
            item(key = "results_cap_warning") {
                InlineNoticeBanner(
                    title = "Showing first 10 receipts",
                    message = state.capWarningMessage,
                    accent = ForgeGuardPalette.WarningAmber,
                    bg = ForgeGuardPalette.WarningCardBg,
                    border = ForgeGuardPalette.WarningBorder,
                    icon = ForgeGuardIcons.WarningTriangle
                )
            }
        }

        if (!state.errorMessage.isNullOrBlank()) {
            item(key = "results_error") {
                InlineNoticeBanner(
                    title = "Could not read image",
                    message = state.errorMessage,
                    accent = ForgeGuardPalette.DangerRed,
                    bg = ForgeGuardPalette.DangerCardBg,
                    border = ForgeGuardPalette.DangerBorder,
                    icon = ForgeGuardIcons.WarningTriangle
                )
            }
        }

        state.batchSummary?.let { summary ->
            if (state.items.size > 1) {
                item(key = "results_batch_summary") {
                    BatchSummaryCard(summary = summary)
                }
            }
        }

        itemsIndexed(
            items = state.items,
            key = { _, item -> item.id }
        ) { index, item ->
            ReceiptForensicCard(
                item = item,
                initiallyExpanded = index == 0
            )
        }

        item(key = "results_check_another") {
            Spacer(modifier = Modifier.height(2.dp))
            PrimaryActionButton(
                text = "Check another receipt",
                enabled = !state.isAnalyzing,
                minHeight = 54.dp,
                onClick = onSelectMultiple
            )
        }
    }
}

@Composable
private fun BrandTopHeader(modifier: Modifier = Modifier) {
    Row(
        modifier = modifier.fillMaxWidth(),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        ForgeGuardLogoTile(size = 44.dp)
        Column(
            modifier = Modifier.weight(1f),
            verticalArrangement = Arrangement.spacedBy(1.dp)
        ) {
            Text(
                text = "ForgeGuard",
                style = TextStyle(
                    fontFamily = SpaceGroteskFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 20.sp,
                    lineHeight = 24.sp
                ),
                color = ForgeGuardPalette.TextPrimary,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis
            )
            Text(
                text = "GCash receipt checker",
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.Normal,
                    fontSize = 12.sp,
                    lineHeight = 15.sp
                ),
                color = ForgeGuardPalette.TextMuted,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis
            )
        }
        OfflineStatusChip()
    }
}

@Composable
private fun DashedUploadCard(
    enabled: Boolean,
    reducedMotion: Boolean,
    onSelectMultiple: () -> Unit,
    modifier: Modifier = Modifier
) {
    val cardRadius = ForgeGuardTokens.CardRadius
    val cardShape = RoundedCornerShape(cardRadius)

    val haloScale: Float
    val haloAlpha: Float
    if (reducedMotion) {
        haloScale = 1.42f
        haloAlpha = 0.28f
    } else {
        val transition = rememberInfiniteTransition(label = "uploadHalo")
        val animatedScale by transition.animateFloat(
            initialValue = 1.18f,
            targetValue = 1.48f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 2200, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "uploadHaloScale"
        )
        val animatedAlpha by transition.animateFloat(
            initialValue = 0.36f,
            targetValue = 0.14f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 2200, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "uploadHaloAlpha"
        )
        haloScale = animatedScale
        haloAlpha = animatedAlpha
    }

    Box(
        modifier = modifier
            .fillMaxWidth()
            .clip(cardShape)
            .background(
                Brush.verticalGradient(
                    colors = listOf(
                        Color(0xFF15203A),
                        Color(0xFF10192E)
                    )
                )
            )
            .drawBehind {
                val strokeWidth = 1.5.dp.toPx()
                val inset = strokeWidth / 2f
                val cornerPx = cardRadius.toPx()
                drawRoundRect(
                    color = ForgeGuardPalette.DashedBorder,
                    topLeft = Offset(inset, inset),
                    size = Size(size.width - strokeWidth, size.height - strokeWidth),
                    cornerRadius = CornerRadius(cornerPx, cornerPx),
                    style = Stroke(
                        width = strokeWidth,
                        pathEffect = PathEffect.dashPathEffect(
                            floatArrayOf(7.dp.toPx(), 5.dp.toPx()),
                            0f
                        )
                    )
                )
            }
            .padding(horizontal = 20.dp, vertical = 26.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(18.dp)
        ) {
            Box(
                modifier = Modifier
                    .size(84.dp)
                    .drawBehind {
                        val glowRadius = (28.dp.toPx() * haloScale).coerceAtMost(size.minDimension / 2f)
                        drawCircle(
                            brush = Brush.radialGradient(
                                colors = listOf(
                                    ForgeGuardPalette.PrimaryBlue.copy(alpha = haloAlpha),
                                    ForgeGuardPalette.PrimaryBlue.copy(alpha = haloAlpha * 0.35f),
                                    Color.Transparent
                                ),
                                center = center,
                                radius = glowRadius
                            ),
                            radius = glowRadius,
                            center = center
                        )
                    },
                contentAlignment = Alignment.Center
            ) {
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.UploadIconBg)
                        .border(1.dp, ForgeGuardPalette.NavActivePillBorder, CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = ForgeGuardIcons.PhotoGallery,
                        contentDescription = null,
                        tint = ForgeGuardPalette.UploadIconTint,
                        modifier = Modifier.size(28.dp)
                    )
                }
            }

            Column(
                modifier = Modifier.fillMaxWidth(),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                PrimaryActionButton(
                    text = "Select receipts",
                    enabled = enabled,
                    minHeight = 52.dp,
                    onClick = onSelectMultiple
                )
                Text(
                    text = "1 to 10 photos at a time",
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.Normal,
                        fontSize = 13.sp,
                        lineHeight = 18.sp
                    ),
                    color = ForgeGuardPalette.TextMuted,
                    textAlign = TextAlign.Center
                )
            }
        }
    }
}

@Composable
private fun PrimaryActionButton(
    text: String,
    enabled: Boolean,
    minHeight: Dp,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val shape = RoundedCornerShape(ForgeGuardTokens.ButtonRadius)
    val bgColor = when {
        !enabled -> ForgeGuardPalette.CardBorder
        pressed -> ForgeGuardPalette.PrimaryBluePressed
        else -> ForgeGuardPalette.PrimaryBlue
    }
    val contentColor = if (enabled) Color.White else ForgeGuardPalette.TextMuted

    Box(
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = minHeight)
            .pressScale(interactionSource = interactionSource, enabled = enabled)
            .clip(shape)
            .background(bgColor)
            .drawBehind {
                if (enabled) {
                    drawLine(
                        color = Color.White.copy(alpha = 0.22f),
                        start = Offset(16.dp.toPx(), 1.dp.toPx()),
                        end = Offset(size.width - 16.dp.toPx(), 1.dp.toPx()),
                        strokeWidth = 1.dp.toPx()
                    )
                }
            }
            .semantics { role = Role.Button }
            .clickable(
                enabled = enabled,
                interactionSource = interactionSource,
                indication = ripple(bounded = true, color = Color(0x44FFFFFF)),
                onClick = onClick
            )
            .padding(horizontal = 20.dp, vertical = 14.dp),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = text,
            style = TextStyle(
                fontFamily = InterFontFamily,
                fontWeight = FontWeight.SemiBold,
                fontSize = 16.sp,
                lineHeight = 20.sp
            ),
            color = contentColor,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis
        )
    }
}

@Composable
private fun SampleTile(
    label: String,
    icon: ImageVector,
    tint: Color,
    iconBg: Color,
    enabled: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val interactionSource = remember { MutableInteractionSource() }
    val shape = RoundedCornerShape(ForgeGuardTokens.InnerRadius)

    Surface(
        modifier = modifier
            .heightIn(min = 84.dp)
            .pressScale(interactionSource = interactionSource, enabled = enabled),
        color = ForgeGuardPalette.Card,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = shape
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .heightIn(min = 84.dp)
                .clip(shape)
                .semantics { role = Role.Button }
                .clickable(
                    enabled = enabled,
                    interactionSource = interactionSource,
                    indication = ripple(bounded = true, color = tint.copy(alpha = 0.18f)),
                    onClick = onClick
                )
                .padding(horizontal = 6.dp, vertical = 12.dp),
            contentAlignment = Alignment.Center
        ) {
            Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                Box(
                    modifier = Modifier
                        .size(36.dp)
                        .clip(CircleShape)
                        .background(iconBg),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = icon,
                        contentDescription = null,
                        tint = if (enabled) tint else ForgeGuardPalette.TextSubtle,
                        modifier = Modifier.size(18.dp)
                    )
                }
                Text(
                    text = label,
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.SemiBold,
                        fontSize = 13.sp,
                        lineHeight = 16.sp
                    ),
                    color = if (enabled) ForgeGuardPalette.TextPrimary else ForgeGuardPalette.TextMuted,
                    maxLines = 1,
                    softWrap = false,
                    overflow = TextOverflow.Ellipsis,
                    textAlign = TextAlign.Center
                )
            }
        }
    }
}

@Composable
private fun PrivacyNoteCard(modifier: Modifier = Modifier) {
    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.CardSubtle,
        border = BorderStroke(1.dp, ForgeGuardPalette.NavBorder),
        shape = RoundedCornerShape(ForgeGuardTokens.InnerRadius)
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 16.dp, vertical = 14.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            Icon(
                imageVector = ForgeGuardIcons.ShieldOutline,
                contentDescription = null,
                tint = ForgeGuardPalette.UploadIconTint,
                modifier = Modifier.size(20.dp)
            )
            Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                Text(
                    text = "Receipts are checked on your phone and never saved or uploaded.",
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.Normal,
                        fontSize = 13.sp,
                        lineHeight = 19.sp
                    ),
                    color = ForgeGuardPalette.TextMuted
                )
                Text(
                    text = "Downloaded GCash receipts only (no screenshots).",
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.Medium,
                        fontSize = 12.sp,
                        lineHeight = 17.sp
                    ),
                    color = ForgeGuardPalette.TextSubtle
                )
            }
        }
    }
}

@Composable
private fun ClearResultsButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val interactionSource = remember { MutableInteractionSource() }
    val shape = RoundedCornerShape(14.dp)

    Row(
        modifier = modifier
            .heightIn(min = ForgeGuardTokens.MinTapTarget)
            .pressScale(interactionSource = interactionSource)
            .clip(shape)
            .background(ForgeGuardPalette.Card)
            .border(1.dp, ForgeGuardPalette.CardBorder, shape)
            .semantics { role = Role.Button }
            .clickable(
                interactionSource = interactionSource,
                indication = ripple(bounded = true, color = Color(0x33BFD2FF)),
                onClick = onClick
            )
            .padding(horizontal = 14.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        Icon(
            imageVector = ForgeGuardIcons.TrashCan,
            contentDescription = null,
            tint = ForgeGuardPalette.TextMuted,
            modifier = Modifier.size(18.dp)
        )
        Text(
            text = "Clear",
            style = TextStyle(
                fontFamily = InterFontFamily,
                fontWeight = FontWeight.SemiBold,
                fontSize = 13.sp,
                lineHeight = 16.sp
            ),
            color = ForgeGuardPalette.TextPrimary,
            maxLines = 1,
            softWrap = false
        )
    }
}

@Composable
fun BatchSummaryCard(
    summary: BatchSummary,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.Card,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = RoundedCornerShape(ForgeGuardTokens.InfoCardRadius)
    ) {
        Column(
            modifier = Modifier.padding(14.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    text = "Batch summary",
                    style = TextStyle(
                        fontFamily = SpaceGroteskFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 16.sp,
                        lineHeight = 20.sp
                    ),
                    color = ForgeGuardPalette.TextPrimary
                )
                Text(
                    text = String.format(Locale.US, "Avg %.1f ms", summary.avgLatencyMs),
                    style = TextStyle(
                        fontFamily = SpaceGroteskFontFamily,
                        fontWeight = FontWeight.Medium,
                        fontSize = 12.sp,
                        lineHeight = 16.sp
                    ),
                    color = ForgeGuardPalette.TextMuted,
                    maxLines = 1,
                    softWrap = false
                )
            }
            Column(
                modifier = Modifier.fillMaxWidth(),
                verticalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    MetricChip(
                        label = "Checked",
                        value = summary.totalCount.toString(),
                        accentColor = ForgeGuardPalette.TextPrimary,
                        modifier = Modifier.weight(1f)
                    )
                    MetricChip(
                        label = "Authentic",
                        value = summary.authenticCount.toString(),
                        accentColor = ForgeGuardPalette.SuccessGreen,
                        modifier = Modifier.weight(1f)
                    )
                }
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    MetricChip(
                        label = "Forged",
                        value = summary.forgedCount.toString(),
                        accentColor = ForgeGuardPalette.DangerRed,
                        modifier = Modifier.weight(1f)
                    )
                    MetricChip(
                        label = "Not GCash",
                        value = summary.invalidCount.toString(),
                        accentColor = ForgeGuardPalette.WarningAmber,
                        modifier = Modifier.weight(1f)
                    )
                }
            }
        }
    }
}

@Composable
private fun StaggeredEntrance(
    index: Int,
    reducedMotion: Boolean,
    content: @Composable () -> Unit
) {
    val alphaAnim = remember { Animatable(if (reducedMotion) 1f else 0f) }
    val offsetAnim = remember { Animatable(if (reducedMotion) 0f else 1f) }
    val maxOffsetPx = with(LocalDensity.current) { 14.dp.toPx() }

    LaunchedEffect(reducedMotion) {
        if (reducedMotion) {
            alphaAnim.snapTo(1f)
            offsetAnim.snapTo(0f)
        } else {
            val delay = (index * 55).coerceAtMost(260)
            alphaAnim.animateTo(
                targetValue = 1f,
                animationSpec = tween(
                    durationMillis = 340,
                    delayMillis = delay,
                    easing = FastOutSlowInEasing
                )
            )
        }
    }
    LaunchedEffect(reducedMotion) {
        if (!reducedMotion) {
            val delay = (index * 55).coerceAtMost(260)
            offsetAnim.animateTo(
                targetValue = 0f,
                animationSpec = tween(
                    durationMillis = 380,
                    delayMillis = delay,
                    easing = FastOutSlowInEasing
                )
            )
        }
    }

    Box(
        modifier = Modifier.graphicsLayer {
            alpha = alphaAnim.value
            translationY = offsetAnim.value * maxOffsetPx
        }
    ) {
        content()
    }
}
