package com.forgeguard.mobile.ui.components

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Block
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material.icons.rounded.WarningAmber
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.R
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette

@Composable
fun ForgeGuardLogoMark(
    modifier: Modifier = Modifier,
    size: Dp = 52.dp
) {
    Surface(
        modifier = modifier.size(size),
        color = Color(0xFF0C172B),
        border = BorderStroke(1.5.dp, Color(0xFF33558C)),
        shape = RoundedCornerShape(14.dp),
        shadowElevation = 4.dp
    ) {
        Image(
            painter = painterResource(id = R.drawable.forgeguard_logo),
            contentDescription = "ForgeGuard Logo",
            contentScale = ContentScale.Crop,
            modifier = Modifier
                .size(size)
                .clip(RoundedCornerShape(14.dp))
        )
    }
}

@Composable
fun VerdictBadge(
    verdict: ReceiptVerdict,
    modifier: Modifier = Modifier
) {
    val (label, bg, border, fg, icon) = when (verdict) {
        ReceiptVerdict.AUTHENTIC -> BadgeVisual(
            label = "Authentic",
            bg = ForgeGuardPalette.AuthenticContainer,
            border = ForgeGuardPalette.AuthenticBorder,
            fg = ForgeGuardPalette.AuthenticEmerald,
            icon = Icons.Rounded.CheckCircle
        )
        ReceiptVerdict.FORGED -> BadgeVisual(
            label = "Likely Forged",
            bg = ForgeGuardPalette.ForgedContainer,
            border = ForgeGuardPalette.ForgedBorder,
            fg = ForgeGuardPalette.ForgedCrimson,
            icon = Icons.Rounded.WarningAmber
        )
        ReceiptVerdict.INVALID -> BadgeVisual(
            label = "Not GCash",
            bg = ForgeGuardPalette.InvalidContainer,
            border = ForgeGuardPalette.InvalidBorder,
            fg = ForgeGuardPalette.InvalidAmber,
            icon = Icons.Rounded.Block
        )
    }

    Surface(
        modifier = modifier,
        color = bg,
        border = BorderStroke(1.dp, border),
        shape = RoundedCornerShape(999.dp)
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 10.dp, vertical = 5.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(4.dp)
        ) {
            Icon(
                imageVector = icon,
                contentDescription = label,
                tint = fg,
                modifier = Modifier.size(14.dp)
            )
            Text(
                text = label,
                style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.Bold),
                color = fg,
                maxLines = 1
            )
        }
    }
}

private data class BadgeVisual(
    val label: String,
    val bg: Color,
    val border: Color,
    val fg: Color,
    val icon: ImageVector
)

@Composable
fun AnimatedConfidenceBar(
    confidence: Float,
    color: Color,
    trackColor: Color,
    modifier: Modifier = Modifier
) {
    val animatedFraction by animateFloatAsState(
        targetValue = confidence.coerceIn(0f, 1f),
        animationSpec = tween(durationMillis = 550),
        label = "confidenceBar"
    )
    Box(
        modifier = modifier
            .fillMaxWidth()
            .height(10.dp)
            .clip(RoundedCornerShape(999.dp))
            .background(trackColor)
    ) {
        Box(
            modifier = Modifier
                .fillMaxHeight()
                .fillMaxWidth(animatedFraction)
                .clip(RoundedCornerShape(999.dp))
                .background(color)
        )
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
        color = ForgeGuardPalette.SurfaceSubtle,
        border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
        shape = RoundedCornerShape(12.dp)
    ) {
        Column(
            modifier = Modifier.padding(horizontal = 10.dp, vertical = 9.dp),
            verticalArrangement = Arrangement.spacedBy(2.dp)
        ) {
            Text(
                text = label,
                style = MaterialTheme.typography.labelSmall,
                color = ForgeGuardPalette.TextMuted,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis
            )
            Text(
                text = value,
                style = MaterialTheme.typography.labelMedium.copy(fontWeight = FontWeight.Bold),
                color = accentColor,
                maxLines = 1,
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
            .background(ForgeGuardPalette.CobaltSoft),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = number,
            style = MaterialTheme.typography.labelMedium.copy(fontWeight = FontWeight.Bold),
            color = ForgeGuardPalette.Cobalt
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
        verticalArrangement = Arrangement.spacedBy(2.dp)
    ) {
        Text(
            text = title,
            style = MaterialTheme.typography.titleMedium,
            color = ForgeGuardPalette.TextPrimary
        )
        if (!subtitle.isNullOrBlank()) {
            Text(
                text = subtitle,
                style = MaterialTheme.typography.bodySmall,
                color = ForgeGuardPalette.TextSecondary
            )
        }
    }
}

@Composable
fun DarkChipPill(
    text: String,
    modifier: Modifier = Modifier
) {
    Surface(
        modifier = modifier,
        color = Color(0x28FFFFFF),
        border = BorderStroke(1.dp, Color(0x38FFFFFF)),
        shape = RoundedCornerShape(999.dp)
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 10.dp, vertical = 5.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(5.dp)
        ) {
            Icon(
                imageVector = Icons.Rounded.Lock,
                contentDescription = null,
                tint = Color(0xFF93C5FD),
                modifier = Modifier.size(12.dp)
            )
            Text(
                text = text,
                style = MaterialTheme.typography.labelSmall.copy(fontWeight = FontWeight.SemiBold),
                color = ForgeGuardPalette.TextOnDark,
                maxLines = 1
            )
        }
    }
}

@Composable
fun HorizontalSpacer(width: Dp) = Spacer(modifier = Modifier.width(width))
