package com.forgeguard.mobile.ui.components

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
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
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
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
import androidx.compose.ui.draw.clip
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
import com.forgeguard.mobile.model.LiveScanState
import com.forgeguard.mobile.model.ScanStageState
import com.forgeguard.mobile.model.ScanStageStatus
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette

/**
 * Stripe Identity / Onfido-style real-time live viewfinder scanner.
 * Driven strictly by real pipeline stage updates (zero fake delays).
 */
@Composable
fun LiveViewfinderScanCard(
    scan: LiveScanState,
    modifier: Modifier = Modifier
) {
    val infinite = rememberInfiniteTransition(label = "laserSweep")
    val beamProgress by infinite.animateFloat(
        initialValue = 0.08f,
        targetValue = 0.92f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 1550, easing = FastOutSlowInEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "beamProgress"
    )
    val reticleAlpha by infinite.animateFloat(
        initialValue = 0.65f,
        targetValue = 1.0f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 900, easing = LinearEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "reticleAlpha"
    )

    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.SurfaceCard,
        border = BorderStroke(1.dp, ForgeGuardPalette.CobaltBorder),
        shape = RoundedCornerShape(20.dp),
        shadowElevation = 4.dp
    ) {
        Column(
            modifier = Modifier.padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            // Header row with real progress counter
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Column(
                    modifier = Modifier.weight(1f),
                    verticalArrangement = Arrangement.spacedBy(2.dp)
                ) {
                    Text(
                        text = if (scan.totalCount > 1) {
                            "Checking receipt ${scan.currentIndex} of ${scan.totalCount}"
                        } else {
                            "Scanning receipt..."
                        },
                        style = MaterialTheme.typography.titleMedium.copy(fontWeight = FontWeight.Bold),
                        color = ForgeGuardPalette.DeepNavy
                    )
                    Text(
                        text = scan.activeFileName,
                        style = MaterialTheme.typography.bodySmall,
                        color = ForgeGuardPalette.TextSecondary,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                }

                Surface(
                    color = ForgeGuardPalette.CobaltSoft,
                    shape = RoundedCornerShape(999.dp)
                ) {
                    Text(
                        text = "LIVE",
                        style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.Bold),
                        color = ForgeGuardPalette.Cobalt,
                        modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp)
                    )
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
                    color = ForgeGuardPalette.Cobalt,
                    trackColor = ForgeGuardPalette.CobaltSoft
                )
            }

            // Viewfinder + live 3-step checklist side by side
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(14.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                // Viewfinder thumbnail with cobalt corner reticles + ice-cyan laser sweep
                Box(
                    modifier = Modifier
                        .width(108.dp)
                        .height(166.dp)
                        .clip(RoundedCornerShape(14.dp))
                        .background(ForgeGuardPalette.NavyTop),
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
                        // Clean stylized receipt silhouette for Compose @Preview
                        Canvas(
                            modifier = Modifier
                                .fillMaxSize()
                                .padding(12.dp)
                        ) {
                            drawRoundRect(
                                color = Color.White,
                                cornerRadius = CornerRadius(12f, 12f),
                                size = size
                            )
                            drawRoundRect(
                                color = Color(0xFF007DFE),
                                size = Size(size.width, size.height * 0.20f),
                                cornerRadius = CornerRadius(12f, 12f)
                            )
                            for (i in 0..4) {
                                val y = size.height * (0.33f + i * 0.11f)
                                drawLine(
                                    color = Color(0xFFCBD5E1),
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
                            .background(Color(0x2A0A1628))
                    )

                    // Laser beam + trailing glow + corner reticle brackets
                    Canvas(modifier = Modifier.fillMaxSize()) {
                        val w = size.width
                        val h = size.height
                        val beamY = h * beamProgress
                        val trailH = h * 0.22f

                        // Trailing translucent ice-cyan glow
                        drawRect(
                            brush = Brush.verticalGradient(
                                colors = listOf(
                                    Color.Transparent,
                                    Color(0x4038BDF8),
                                    Color(0x8838BDF8)
                                ),
                                startY = (beamY - trailH).coerceAtLeast(0f),
                                endY = beamY
                            ),
                            topLeft = Offset(0f, (beamY - trailH).coerceAtLeast(0f)),
                            size = Size(w, trailH.coerceAtMost(beamY))
                        )

                        // Luminous laser core
                        drawLine(
                            color = Color(0xFF7DD3FC),
                            start = Offset(0f, beamY),
                            end = Offset(w, beamY),
                            strokeWidth = 4.5f
                        )
                        drawLine(
                            color = Color.White,
                            start = Offset(w * 0.05f, beamY),
                            end = Offset(w * 0.95f, beamY),
                            strokeWidth = 1.8f
                        )

                        // Corner reticle brackets
                        val pad = 10f
                        val len = 22f
                        val strokeW = 4f
                        val bracketColor = Color(0xFF60A5FA).copy(alpha = reticleAlpha)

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
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    scan.stages.forEach { stage ->
                        LiveStageRow(stage = stage)
                    }
                }
            }
        }
    }
}

@Composable
private fun LiveStageRow(stage: ScanStageState) {
    val labelColor by animateColorAsState(
        targetValue = when (stage.status) {
            ScanStageStatus.DONE -> ForgeGuardPalette.AuthenticEmerald
            ScanStageStatus.ACTIVE -> ForgeGuardPalette.DeepNavy
            ScanStageStatus.FAILED -> ForgeGuardPalette.ForgedCrimson
            ScanStageStatus.PENDING -> ForgeGuardPalette.TextMuted
        },
        animationSpec = spring(),
        label = "stageLabelColor"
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
                        .size(22.dp)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.AuthenticEmerald),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Check,
                        contentDescription = "Completed",
                        tint = Color.White,
                        modifier = Modifier.size(14.dp)
                    )
                }
            }
            ScanStageStatus.FAILED -> {
                Box(
                    modifier = Modifier
                        .size(22.dp)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.ForgedCrimson),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Rounded.Close,
                        contentDescription = "Stopped",
                        tint = Color.White,
                        modifier = Modifier.size(14.dp)
                    )
                }
            }
            ScanStageStatus.ACTIVE -> {
                CircularProgressIndicator(
                    modifier = Modifier.size(22.dp),
                    strokeWidth = 2.4.dp,
                    color = ForgeGuardPalette.Cobalt,
                    trackColor = ForgeGuardPalette.CobaltSoft
                )
            }
            ScanStageStatus.PENDING -> {
                Box(
                    modifier = Modifier
                        .size(22.dp)
                        .clip(CircleShape)
                        .background(ForgeGuardPalette.MistBackground),
                    contentAlignment = Alignment.Center
                ) {
                    Box(
                        modifier = Modifier
                            .size(8.dp)
                            .clip(CircleShape)
                            .background(ForgeGuardPalette.CardBorder)
                    )
                }
            }
        }

        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = stage.label,
                style = MaterialTheme.typography.bodySmall.copy(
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
                    style = MaterialTheme.typography.labelSmall,
                    color = ForgeGuardPalette.TextMuted
                )
            }
        }
    }
}
