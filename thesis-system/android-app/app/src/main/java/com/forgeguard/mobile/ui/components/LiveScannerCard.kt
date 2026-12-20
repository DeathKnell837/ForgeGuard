package com.forgeguard.mobile.ui.components

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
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
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.model.LiveScanState
import com.forgeguard.mobile.model.ScanStageState
import com.forgeguard.mobile.model.ScanStageStatus
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import com.forgeguard.mobile.ui.theme.ForgeGuardTokens
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.SpaceGroteskFontFamily
import com.forgeguard.mobile.ui.theme.rememberReducedMotion

/**
 * Real-time live viewfinder scanner card.
 * Driven strictly by real pipeline stage updates (zero fake delays).
 */
@Composable
fun LiveViewfinderScanCard(
    scan: LiveScanState,
    modifier: Modifier = Modifier
) {
    val reducedMotion = rememberReducedMotion()

    val beamProgress: Float
    val reticleAlpha: Float
    val liveDotAlpha: Float

    if (reducedMotion) {
        beamProgress = 0.50f
        reticleAlpha = 0.92f
        liveDotAlpha = 1f
    } else {
        val infinite = rememberInfiniteTransition(label = "laserSweep")
        val animatedBeam by infinite.animateFloat(
            initialValue = 0.08f,
            targetValue = 0.92f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 1550, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "beamProgress"
        )
        val animatedReticle by infinite.animateFloat(
            initialValue = 0.65f,
            targetValue = 1.0f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 900, easing = LinearEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "reticleAlpha"
        )
        val animatedLiveDot by infinite.animateFloat(
            initialValue = 0.35f,
            targetValue = 1.0f,
            animationSpec = infiniteRepeatable(
                animation = tween(durationMillis = 820, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "liveDotAlpha"
        )
        beamProgress = animatedBeam
        reticleAlpha = animatedReticle
        liveDotAlpha = animatedLiveDot
    }

    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.Card,
        border = BorderStroke(1.dp, ForgeGuardPalette.NavActivePillBorder),
        shape = RoundedCornerShape(ForgeGuardTokens.CardRadius)
    ) {
        Column(
            modifier = Modifier.padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            // Header row with real progress counter and pulsing LIVE chip
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Column(
                    modifier = Modifier
                        .weight(1f)
                        .padding(end = 12.dp),
                    verticalArrangement = Arrangement.spacedBy(2.dp)
                ) {
                    Text(
                        text = if (scan.totalCount > 1) {
                            "Checking receipt ${scan.currentIndex} of ${scan.totalCount}"
                        } else {
                            "Scanning receipt..."
                        },
                        style = MaterialTheme.typography.titleMedium.copy(
                            fontFamily = SpaceGroteskFontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 18.sp,
                            lineHeight = 22.sp
                        ),
                        color = ForgeGuardPalette.TextPrimary,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                    Text(
                        text = scan.activeFileName,
                        style = MaterialTheme.typography.bodySmall.copy(
                            fontFamily = InterFontFamily,
                            fontSize = 13.sp
                        ),
                        color = ForgeGuardPalette.TextMuted,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                }

                Surface(
                    color = ForgeGuardPalette.NavActivePill,
                    border = BorderStroke(1.dp, ForgeGuardPalette.NavActivePillBorder),
                    shape = RoundedCornerShape(999.dp)
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 10.dp, vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        Box(
                            modifier = Modifier
                                .size(6.dp)
                                .alpha(liveDotAlpha)
                                .clip(CircleShape)
                                .background(ForgeGuardPalette.UploadIconTint)
                        )
                        Text(
                            text = "LIVE",
                            style = MaterialTheme.typography.labelSmall.copy(
                                fontFamily = InterFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 11.sp,
                                letterSpacing = 0.6.sp
                            ),
                            color = ForgeGuardPalette.UploadIconTint
                        )
                    }
                }
            }

            if (scan.totalCount > 1) {
                LinearProgressIndicator(
                    progress = {
                        (scan.currentIndex.toFloat() / scan.totalCount.toFloat()).coerceIn(0f, 1f)
                    },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(6.dp)
                        .clip(RoundedCornerShape(999.dp)),
                    color = ForgeGuardPalette.PrimaryBlue,
                    trackColor = ForgeGuardPalette.NavActivePill
                )
            }

            // Viewfinder + live 3-step checklist side by side
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                // Dark receipt viewfinder with blue corner reticles + luminous sweeping cyan/blue beam
                Box(
                    modifier = Modifier
                        .width(96.dp)
                        .height(148.dp)
                        .clip(RoundedCornerShape(14.dp))
                        .background(ForgeGuardPalette.Background)
                        .border(1.dp, ForgeGuardPalette.CardBorder, RoundedCornerShape(14.dp)),
                    contentAlignment = Alignment.Center
                ) {
                    val bmp = scan.activeBitmap
                    if (bmp != null && !bmp.isRecycled) {
                        Image(
                            bitmap = bmp.asImageBitmap(),
                            contentDescription = "Receipt being scanned",
                            contentScale = ContentScale.Crop,
                            modifier = Modifier.fillMaxSize()
                        )
                    } else {
                        // Clean stylized dark-mode receipt silhouette for Compose Preview
                        Canvas(
                            modifier = Modifier
                                .fillMaxSize()
                                .padding(14.dp)
                        ) {
                            drawRoundRect(
                                color = Color(0xFF182442),
                                cornerRadius = CornerRadius(12f, 12f),
                                size = size
                            )
                            drawRoundRect(
                                color = Color(0xFF2F6BFF),
                                size = Size(size.width, size.height * 0.20f),
                                cornerRadius = CornerRadius(12f, 12f)
                            )
                            for (i in 0..4) {
                                val y = size.height * (0.34f + i * 0.11f)
                                drawLine(
                                    color = Color(0xFF35487A),
                                    start = Offset(size.width * 0.16f, y),
                                    end = Offset(size.width * 0.84f, y),
                                    strokeWidth = 5f,
                                    cap = StrokeCap.Round
                                )
                            }
                        }
                    }

                    // Soft dark vignette for crisp beam contrast
                    Box(
                        modifier = Modifier
                            .fillMaxSize()
                            .background(Color(0x330A101F))
                    )

                    // Scan beam + trailing glow + cobalt corner reticle brackets
                    Canvas(modifier = Modifier.fillMaxSize()) {
                        val w = size.width
                        val h = size.height
                        val beamY = h * beamProgress
                        val trailH = h * 0.22f

                        if (!reducedMotion) {
                            drawRect(
                                brush = Brush.verticalGradient(
                                    colors = listOf(
                                        Color.Transparent,
                                        Color(0x3A2F6BFF),
                                        Color(0x8838BDF8)
                                    ),
                                    startY = (beamY - trailH).coerceAtLeast(0f),
                                    endY = beamY
                                ),
                                topLeft = Offset(0f, (beamY - trailH).coerceAtLeast(0f)),
                                size = Size(w, trailH.coerceAtMost(beamY))
                            )
                        } else {
                            // Subtle symmetric glow under reduced motion
                            drawRect(
                                brush = Brush.verticalGradient(
                                    colors = listOf(
                                        Color.Transparent,
                                        Color(0x4438BDF8),
                                        Color.Transparent
                                    ),
                                    startY = (beamY - 18f).coerceAtLeast(0f),
                                    endY = (beamY + 18f).coerceAtMost(h)
                                ),
                                topLeft = Offset(0f, (beamY - 18f).coerceAtLeast(0f)),
                                size = Size(w, 36f)
                            )
                        }

                        // Luminous scan beam core
                        drawLine(
                            color = Color(0xFF7DD3FC),
                            start = Offset(0f, beamY),
                            end = Offset(w, beamY),
                            strokeWidth = 4.5f
                        )
                        drawLine(
                            color = Color.White,
                            start = Offset(w * 0.06f, beamY),
                            end = Offset(w * 0.94f, beamY),
                            strokeWidth = 1.8f
                        )

                        // Corner reticle brackets
                        val pad = 10f
                        val len = 20f
                        val strokeW = 4f
                        val bracketColor = ForgeGuardPalette.LogoIconTint.copy(alpha = reticleAlpha)

                        // Top-left
                        drawLine(bracketColor, Offset(pad, pad), Offset(pad + len, pad), strokeW, StrokeCap.Round)
                        drawLine(bracketColor, Offset(pad, pad), Offset(pad, pad + len), strokeW, StrokeCap.Round)
                        // Top-right
                        drawLine(bracketColor, Offset(w - pad, pad), Offset(w - pad - len, pad), strokeW, StrokeCap.Round)
                        drawLine(bracketColor, Offset(w - pad, pad), Offset(w - pad, pad + len), strokeW, StrokeCap.Round)
                        // Bottom-left
                        drawLine(bracketColor, Offset(pad, h - pad), Offset(pad + len, h - pad), strokeW, StrokeCap.Round)
                        drawLine(bracketColor, Offset(pad, h - pad), Offset(pad, h - pad - len), strokeW, StrokeCap.Round)
                        // Bottom-right
                        drawLine(bracketColor, Offset(w - pad, h - pad), Offset(w - pad - len, h - pad), strokeW, StrokeCap.Round)
                        drawLine(bracketColor, Offset(w - pad, h - pad), Offset(w - pad, h - pad - len), strokeW, StrokeCap.Round)
                    }
                }

                // Live 3-stage pipeline checklist
                Column(
                    modifier = Modifier.weight(1f),
                    verticalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    scan.stages.forEach { stage ->
                        LiveStageRow(stage = stage, reducedMotion = reducedMotion)
                    }
                }
            }
        }
    }
}

@Composable
private fun LiveStageRow(
    stage: ScanStageState,
    reducedMotion: Boolean
) {
    val labelColor by animateColorAsState(
        targetValue = when (stage.status) {
            ScanStageStatus.DONE -> ForgeGuardPalette.SuccessTextBright
            ScanStageStatus.ACTIVE -> ForgeGuardPalette.TextPrimary
            ScanStageStatus.FAILED -> ForgeGuardPalette.DangerTextBright
            ScanStageStatus.PENDING -> ForgeGuardPalette.TextSubtle
        },
        animationSpec = if (reducedMotion) tween(0) else spring(stiffness = Spring.StiffnessMediumLow),
        label = "stageLabelColor"
    )

    val doneScale by animateFloatAsState(
        targetValue = if (stage.status == ScanStageStatus.DONE) 1f else 0.72f,
        animationSpec = if (reducedMotion) {
            tween(0)
        } else {
            spring(dampingRatio = 0.6f, stiffness = 420f)
        },
        label = "doneCheckScale"
    )

    Row(
        modifier = Modifier.fillMaxWidth(),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        when (stage.status) {
            ScanStageStatus.DONE -> {
                Box(
                    modifier = Modifier
                        .size(24.dp)
                        .scale(doneScale)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.SuccessGreen),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = ForgeGuardIcons.CheckSmall,
                        contentDescription = "Completed",
                        tint = ForgeGuardPalette.SuccessOnPill,
                        modifier = Modifier.size(14.dp)
                    )
                }
            }
            ScanStageStatus.FAILED -> {
                Icon(
                    imageVector = ForgeGuardIcons.BlockCircle,
                    contentDescription = "Stopped",
                    tint = ForgeGuardPalette.DangerRed,
                    modifier = Modifier.size(24.dp)
                )
            }
            ScanStageStatus.ACTIVE -> {
                if (reducedMotion) {
                    CircularProgressIndicator(
                        progress = { 0.65f },
                        modifier = Modifier.size(24.dp),
                        strokeWidth = 2.6.dp,
                        color = ForgeGuardPalette.UploadIconTint,
                        trackColor = ForgeGuardPalette.NavActivePill,
                        strokeCap = StrokeCap.Round
                    )
                } else {
                    CircularProgressIndicator(
                        modifier = Modifier.size(24.dp),
                        strokeWidth = 2.6.dp,
                        color = ForgeGuardPalette.UploadIconTint,
                        trackColor = ForgeGuardPalette.NavActivePill,
                        strokeCap = StrokeCap.Round
                    )
                }
            }
            ScanStageStatus.PENDING -> {
                Box(
                    modifier = Modifier
                        .size(24.dp)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.CardSubtle)
                        .border(1.dp, ForgeGuardPalette.CardBorder, CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Box(
                        modifier = Modifier
                            .size(6.dp)
                            .clip(CircleShape)
                            .background(ForgeGuardPalette.TextSubtle)
                    )
                }
            }
        }

        Column(
            modifier = Modifier.weight(1f),
            verticalArrangement = Arrangement.spacedBy(1.dp)
        ) {
            Text(
                text = stage.label,
                style = MaterialTheme.typography.bodySmall.copy(
                    fontFamily = InterFontFamily,
                    fontSize = 13.5.sp,
                    lineHeight = 18.sp,
                    fontWeight = if (stage.status == ScanStageStatus.ACTIVE || stage.status == ScanStageStatus.DONE) {
                        FontWeight.SemiBold
                    } else {
                        FontWeight.Normal
                    }
                ),
                color = labelColor,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis
            )
            stage.elapsedMs?.let { ms ->
                Text(
                    text = "$ms ms",
                    style = MaterialTheme.typography.labelSmall.copy(
                        fontFamily = SpaceGroteskFontFamily,
                        fontWeight = FontWeight.SemiBold,
                        fontSize = 12.sp
                    ),
                    color = ForgeGuardPalette.TextMuted
                )
            }
        }
    }
}
