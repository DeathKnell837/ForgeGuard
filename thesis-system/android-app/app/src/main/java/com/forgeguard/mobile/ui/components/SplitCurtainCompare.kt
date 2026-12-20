package com.forgeguard.mobile.ui.components

import android.graphics.Bitmap
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectHorizontalDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CompareArrows
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.clipRect
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.CompareOverlayTarget
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import kotlin.math.roundToInt

/**
 * Interactive thumb-draggable before/after split-curtain comparison view.
 * Left side shows the Original receipt; right side reveals Highlights or Edit Scan.
 */
@Composable
fun SplitCurtainCompare(
    originalBitmap: Bitmap?,
    overlayBitmap: Bitmap?,
    overlayTarget: CompareOverlayTarget,
    isForged: Boolean,
    onToggleTarget: (CompareOverlayTarget) -> Unit,
    modifier: Modifier = Modifier
) {
    var splitFraction by remember { mutableFloatStateOf(0.50f) }

    Column(
        modifier = modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(8.dp)
    ) {
        // Interactive drag surface
        BoxWithConstraints(
            modifier = Modifier
                .fillMaxWidth()
                .height(260.dp)
                .clip(RoundedCornerShape(10.dp))
                .background(Color(0xFF0A1628))
                .pointerInput(Unit) {
                    detectTapGestures { offset ->
                        if (size.width > 0) {
                            splitFraction = (offset.x / size.width.toFloat()).coerceIn(0.06f, 0.94f)
                        }
                    }
                }
                .pointerInput(Unit) {
                    detectHorizontalDragGestures { change, _ ->
                        change.consume()
                        if (size.width > 0) {
                            splitFraction = (change.position.x / size.width.toFloat()).coerceIn(0.06f, 0.94f)
                        }
                    }
                }
        ) {
            val density = LocalDensity.current
            val widthPx = with(density) { maxWidth.toPx() }
            val dividerX = widthPx * splitFraction

            // Right/background layer: Highlights or Edit Scan
            if (overlayBitmap != null && !overlayBitmap.isRecycled) {
                Image(
                    bitmap = overlayBitmap.asImageBitmap(),
                    contentDescription = overlayTarget.label,
                    contentScale = ContentScale.Fit,
                    modifier = Modifier.fillMaxSize()
                )
            } else {
                PreviewLayerArtwork(
                    isOverlay = true,
                    isEditScan = overlayTarget == CompareOverlayTarget.EDIT_SCAN,
                    isForged = isForged,
                    modifier = Modifier.fillMaxSize()
                )
            }

            // Left/foreground layer clipped cleanly to splitFraction
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .drawWithContent {
                        clipRect(left = 0f, top = 0f, right = size.width * splitFraction, bottom = size.height) {
                            this@drawWithContent.drawContent()
                        }
                    }
            ) {
                if (originalBitmap != null && !originalBitmap.isRecycled) {
                    Image(
                        bitmap = originalBitmap.asImageBitmap(),
                        contentDescription = "Original receipt",
                        contentScale = ContentScale.Fit,
                        modifier = Modifier.fillMaxSize()
                    )
                } else {
                    PreviewLayerArtwork(
                        isOverlay = false,
                        isEditScan = false,
                        isForged = isForged,
                        modifier = Modifier.fillMaxSize()
                    )
                }
            }

            // Crisp white vertical divider line
            Box(
                modifier = Modifier
                    .offset { IntOffset((dividerX - with(density) { 1.25.dp.toPx() }).roundToInt(), 0) }
                    .width(2.5.dp)
                    .fillMaxHeight()
                    .background(Color.White)
            )

            // Circular cobalt drag handle centered vertically on divider
            Surface(
                modifier = Modifier
                    .offset {
                        IntOffset(
                            (dividerX - with(density) { 18.dp.toPx() }).roundToInt(),
                            (with(density) { 130.dp.toPx() } - with(density) { 18.dp.toPx() }).roundToInt()
                        )
                    }
                    .size(36.dp),
                shape = CircleShape,
                color = ForgeGuardPalette.Cobalt,
                border = BorderStroke(2.dp, Color.White),
                shadowElevation = 4.dp
            ) {
                Box(contentAlignment = Alignment.Center) {
                    Icon(
                        imageVector = Icons.Rounded.CompareArrows,
                        contentDescription = "Drag to compare",
                        tint = Color.White,
                        modifier = Modifier.size(18.dp)
                    )
                }
            }

            // Left corner pill: Original
            CornerPill(
                text = "Original",
                modifier = Modifier
                    .align(Alignment.TopStart)
                    .padding(8.dp)
            )

            // Right corner pill: Highlights / Edit Scan
            CornerPill(
                text = overlayTarget.label,
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(8.dp)
            )
        }

        // Toggle pill to switch right-side comparison layer
        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Surface(
                color = Color(0xFF172746),
                shape = RoundedCornerShape(999.dp),
                border = BorderStroke(1.dp, ForgeGuardPalette.DeepNavyStroke)
            ) {
                Row(
                    modifier = Modifier.padding(3.dp),
                    horizontalArrangement = Arrangement.spacedBy(3.dp)
                ) {
                    CompareOverlayTarget.entries.forEach { target ->
                        val selected = target == overlayTarget
                        Surface(
                            modifier = Modifier
                                .clip(RoundedCornerShape(999.dp))
                                .clickable { onToggleTarget(target) },
                            color = if (selected) ForgeGuardPalette.Cobalt else Color.Transparent,
                            shape = RoundedCornerShape(999.dp)
                        ) {
                            Text(
                                text = target.label,
                                style = MaterialTheme.typography.labelSmall.copy(
                                    fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium
                                ),
                                color = if (selected) Color.White else ForgeGuardPalette.TextOnDarkMuted,
                                modifier = Modifier.padding(horizontal = 12.dp, vertical = 5.dp)
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun CornerPill(
    text: String,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier,
        color = Color(0xBF0A1628),
        shape = RoundedCornerShape(6.dp)
    ) {
        Text(
            text = text,
            style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.SemiBold),
            color = Color.White,
            modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)
        )
    }
}

@Composable
private fun PreviewLayerArtwork(
    isOverlay: Boolean,
    isEditScan: Boolean,
    isForged: Boolean,
    modifier: Modifier = Modifier
) {
    val brush = when {
        !isOverlay -> Brush.verticalGradient(listOf(Color(0xFF1D4ED8), Color(0xFF1E3A8A)))
        isEditScan -> Brush.verticalGradient(listOf(Color(0xFF0F172A), Color(0xFF1E293B)))
        else -> Brush.verticalGradient(listOf(Color(0xFF1E293B), Color(0xFF7C2D12)))
    }
    Box(
        modifier = modifier.background(brush),
        contentAlignment = Alignment.Center
    ) {
        Canvas(modifier = Modifier.size(width = 124.dp, height = 186.dp)) {
            drawRoundRect(
                color = if (isEditScan) Color(0xFF0F172A) else Color.White,
                cornerRadius = CornerRadius(14f, 14f),
                size = size
            )
            drawRoundRect(
                color = Color(0xFF007DFE),
                size = Size(size.width, size.height * 0.21f),
                cornerRadius = CornerRadius(14f, 14f)
            )
            if (isForged && isOverlay) {
                drawCircle(
                    color = if (isEditScan) Color(0xCC38BDF8) else Color(0xCCEF4444),
                    radius = size.width * 0.26f,
                    center = Offset(size.width * 0.56f, size.height * 0.55f)
                )
            }
            for (row in 0..4) {
                val y = size.height * (0.34f + row * 0.11f)
                drawLine(
                    color = if (isEditScan) Color(0xFF475569) else Color(0xFFCBD5E1),
                    start = Offset(size.width * 0.16f, y),
                    end = Offset(size.width * 0.84f, y),
                    strokeWidth = 6f
                )
            }
        }
    }
}
