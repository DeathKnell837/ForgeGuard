package com.forgeguard.mobile.ui.components

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import com.forgeguard.mobile.ui.theme.ForgeGuardTokens
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.SpaceGroteskFontFamily
import com.forgeguard.mobile.ui.theme.rememberReducedMotion

@Composable
fun ForgeGuardLogoTile(
    modifier: Modifier = Modifier,
    size: Dp = 44.dp
) {
    val cornerRadius = (size * 0.318f).coerceAtLeast(10.dp)
    val iconSize = (size * 0.59f).coerceAtLeast(18.dp)
    val shape = RoundedCornerShape(cornerRadius)

    Box(
        modifier = modifier
            .size(size)
            .clip(shape)
            .background(
                Brush.verticalGradient(
                    colors = listOf(
                        Color(0xFF213054),
                        ForgeGuardPalette.IconTileBg
                    )
                )
            )
            .border(1.dp, ForgeGuardPalette.CardBorder, shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            imageVector = ForgeGuardIcons.ShieldCheck,
            contentDescription = "ForgeGuard logo",
            tint = ForgeGuardPalette.LogoIconTint,
            modifier = Modifier.size(iconSize)
        )
    }
}

@Composable
fun OfflineStatusChip(
    modifier: Modifier = Modifier,
    label: String = "Offline"
) {
    val reducedMotion = rememberReducedMotion()
    val dotAlpha: Float
    val haloScale: Float
    val haloAlpha: Float

    if (reducedMotion) {
        dotAlpha = 1f
        haloScale = 1f
        haloAlpha = 0f
    } else {
        val transition = rememberInfiniteTransition(label = "offlinePulse")
        val animatedAlpha by transition.animateFloat(
            initialValue = 1f,
            targetValue = 0.52f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 1500, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "offlineDotAlpha"
        )
        val animatedHaloScale by transition.animateFloat(
            initialValue = 1f,
            targetValue = 1.9f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 1500, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Restart
            ),
            label = "offlineHaloScale"
        )
        val animatedHaloAlpha by transition.animateFloat(
            initialValue = 0.45f,
            targetValue = 0f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 1500, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Restart
            ),
            label = "offlineHaloAlpha"
        )
        dotAlpha = animatedAlpha
        haloScale = animatedHaloScale
        haloAlpha = animatedHaloAlpha
    }

    Surface(
        modifier = modifier.height(30.dp),
        color = ForgeGuardPalette.SuccessCardBg,
        border = BorderStroke(1.dp, ForgeGuardPalette.SuccessBorder),
        shape = CircleShape
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 9.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            Box(
                modifier = Modifier.size(10.dp),
                contentAlignment = Alignment.Center
            ) {
                if (haloAlpha > 0f) {
                    Box(
                        modifier = Modifier
                            .size(6.dp)
                            .scale(haloScale)
                            .alpha(haloAlpha)
                            .clip(CircleShape)
                            .background(ForgeGuardPalette.SuccessGreen)
                    )
                }
                Box(
                    modifier = Modifier
                        .size(6.dp)
                        .alpha(dotAlpha)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.SuccessGreen)
                )
            }
            Icon(
                imageVector = ForgeGuardIcons.Lock,
                contentDescription = null,
                tint = ForgeGuardPalette.SuccessGreen,
                modifier = Modifier.size(13.dp)
            )
            Text(
                text = label,
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 11.sp,
                    lineHeight = 14.sp
                ),
                color = ForgeGuardPalette.SuccessGreen,
                maxLines = 1,
                softWrap = false
            )
        }
    }
}

@Composable
fun VerdictPill(
    verdict: ReceiptVerdict,
    modifier: Modifier = Modifier
) {
    val visual = when (verdict) {
        ReceiptVerdict.FORGED -> VerdictPillVisual(
            label = "LIKELY FORGED",
            bg = ForgeGuardPalette.DangerRed,
            fg = ForgeGuardPalette.DangerOnPill,
            icon = ForgeGuardIcons.WarningTriangle
        )
        ReceiptVerdict.AUTHENTIC -> VerdictPillVisual(
            label = "LOOKS AUTHENTIC",
            bg = ForgeGuardPalette.SuccessGreen,
            fg = ForgeGuardPalette.SuccessOnPill,
            icon = ForgeGuardIcons.CheckSmall
        )
        ReceiptVerdict.INVALID -> VerdictPillVisual(
            label = "NOT GCASH",
            bg = ForgeGuardPalette.WarningAmber,
            fg = ForgeGuardPalette.WarningOnPill,
            icon = ForgeGuardIcons.WarningTriangle
        )
    }

    Surface(
        modifier = modifier.height(28.dp),
        color = visual.bg,
        shape = RoundedCornerShape(14.dp)
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 10.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            Icon(
                imageVector = visual.icon,
                contentDescription = null,
                tint = visual.fg,
                modifier = Modifier.size(13.dp)
            )
            Text(
                text = visual.label,
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 11.sp,
                    lineHeight = 14.sp,
                    letterSpacing = 0.3.sp
                ),
                color = visual.fg,
                maxLines = 1,
                softWrap = false,
                overflow = TextOverflow.Ellipsis
            )
        }
    }
}

private data class VerdictPillVisual(
    val label: String,
    val bg: Color,
    val fg: Color,
    val icon: ImageVector
)

@Composable
fun AnimatedProbabilityBar(
    label: String,
    fraction: Float,
    valueText: String,
    valueColor: Color,
    fillColor: Color,
    trackColor: Color,
    delayMs: Int = 0,
    modifier: Modifier = Modifier
) {
    val target = fraction.coerceIn(0f, 1f)
    val reducedMotion = rememberReducedMotion()
    val animated = remember { Animatable(if (reducedMotion) target else 0f) }

    LaunchedEffect(target, reducedMotion, delayMs) {
        if (reducedMotion) {
            animated.snapTo(target)
        } else {
            animated.animateTo(
                targetValue = target,
                animationSpec = tween(
                    durationMillis = 620,
                    delayMillis = delayMs,
                    easing = FastOutSlowInEasing
                )
            )
        }
    }

    Column(
        modifier = modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Text(
                text = label,
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 13.sp,
                    lineHeight = 18.sp
                ),
                color = ForgeGuardPalette.TextPrimary,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.weight(1f, fill = false)
            )
            Text(
                text = valueText,
                style = TextStyle(
                    fontFamily = SpaceGroteskFontFamily,
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 13.sp,
                    lineHeight = 18.sp
                ),
                color = valueColor,
                maxLines = 1,
                softWrap = false,
                modifier = Modifier.padding(start = 8.dp)
            )
        }

        Canvas(
            modifier = Modifier
                .fillMaxWidth()
                .height(8.dp)
        ) {
            val radius = size.height / 2f
            val corner = CornerRadius(radius, radius)
            drawRoundRect(
                color = trackColor,
                topLeft = Offset.Zero,
                size = size,
                cornerRadius = corner
            )
            val currentFraction = animated.value.coerceIn(0f, 1f)
            if (target > 0f && currentFraction > 0f) {
                val fillWidthPx = (size.width * currentFraction)
                    .coerceAtLeast(size.height)
                    .coerceAtMost(size.width)
                drawRoundRect(
                    color = fillColor,
                    topLeft = Offset.Zero,
                    size = Size(fillWidthPx, size.height),
                    cornerRadius = corner
                )
            }
        }
    }
}

@Composable
fun MetricChip(
    label: String,
    value: String,
    accentColor: Color = ForgeGuardPalette.TextPrimary,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier,
        color = ForgeGuardPalette.CardSubtle,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = RoundedCornerShape(14.dp)
    ) {
        Column(
            modifier = Modifier.padding(horizontal = 10.dp, vertical = 7.dp),
            verticalArrangement = Arrangement.spacedBy(2.dp)
        ) {
            Text(
                text = label,
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.Medium,
                    fontSize = 11.sp,
                    lineHeight = 14.sp
                ),
                color = ForgeGuardPalette.TextMuted,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis
            )
            Text(
                text = value,
                style = TextStyle(
                    fontFamily = SpaceGroteskFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 16.sp,
                    lineHeight = 20.sp
                ),
                color = accentColor,
                maxLines = 1,
                softWrap = false,
                overflow = TextOverflow.Ellipsis
            )
        }
    }
}

@Composable
fun StepBadge(
    number: String,
    modifier: Modifier = Modifier
) {
    Box(
        modifier = modifier
            .size(30.dp)
            .clip(CircleShape)
            .background(ForgeGuardPalette.UploadIconBg)
            .border(1.dp, ForgeGuardPalette.NavActivePillBorder, CircleShape),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = number,
            style = TextStyle(
                fontFamily = SpaceGroteskFontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 13.sp,
                lineHeight = 16.sp
            ),
            color = ForgeGuardPalette.UploadIconTint,
            maxLines = 1,
            softWrap = false
        )
    }
}

@Composable
fun SectionHeader(
    title: String,
    subtitle: String? = null,
    modifier: Modifier = Modifier
) {
    Column(
        modifier = modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(3.dp)
    ) {
        Text(
            text = title,
            style = TextStyle(
                fontFamily = SpaceGroteskFontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 18.sp,
                lineHeight = 23.sp
            ),
            color = ForgeGuardPalette.TextPrimary
        )
        if (!subtitle.isNullOrBlank()) {
            Text(
                text = subtitle,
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
}

@Composable
fun InlineNoticeBanner(
    title: String,
    message: String,
    accent: Color,
    bg: Color,
    border: Color,
    icon: ImageVector,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier.fillMaxWidth(),
        color = bg,
        border = BorderStroke(1.dp, border),
        shape = RoundedCornerShape(ForgeGuardTokens.InnerRadius)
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
            Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
                Text(
                    text = title,
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.SemiBold,
                        fontSize = 14.sp,
                        lineHeight = 18.sp
                    ),
                    color = accent
                )
                Text(
                    text = message,
                    style = TextStyle(
                        fontFamily = InterFontFamily,
                        fontWeight = FontWeight.Normal,
                        fontSize = 13.sp,
                        lineHeight = 19.sp
                    ),
                    color = ForgeGuardPalette.TextPrimary
                )
            }
        }
    }
}
