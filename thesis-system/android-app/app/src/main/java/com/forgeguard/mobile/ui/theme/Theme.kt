package com.forgeguard.mobile.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

object ForgeGuardPalette {
    // Executive Navy Header Gradient
    val NavyTop = Color(0xFF0A1628)
    val NavyBottom = Color(0xFF132A52)
    val DeepNavy = Color(0xFF0A1628)
    val DeepNavyElevated = Color(0xFF162C54)
    val DeepNavyStroke = Color(0xFF284372)

    // Primary Action Cobalt
    val Cobalt = Color(0xFF1D4ED8)
    val CobaltDark = Color(0xFF1E40AF)
    val CobaltSoft = Color(0xFFEFF6FF)
    val CobaltBorder = Color(0xFFBFDBFE)

    // Refined Studio Mist Surfaces
    val MistBackground = Color(0xFFF4F6FB)
    val SurfaceCard = Color(0xFFFFFFFF)
    val SurfaceSubtle = Color(0xFFF7F9FC)
    val CardBorder = Color(0xFFE2E8F0)
    val Hairline = Color(0x140F172A)

    // High-contrast Typography Ink
    val TextPrimary = Color(0xFF0F172A)
    val TextSecondary = Color(0xFF475569)
    val TextMuted = Color(0xFF64748B)
    val TextOnDark = Color(0xFFF8FAFC)
    val TextOnDarkMuted = Color(0xFFCBD5E1)

    // Semantic Verdicts
    val AuthenticEmerald = Color(0xFF047857)
    val AuthenticContainer = Color(0xFFECFDF5)
    val AuthenticBorder = Color(0xFFA7F3D0)

    val ForgedCrimson = Color(0xFFBE123C)
    val ForgedContainer = Color(0xFFFFF1F2)
    val ForgedBorder = Color(0xFFFECDD3)

    val InvalidAmber = Color(0xFFB45309)
    val InvalidContainer = Color(0xFFFFFBEB)
    val InvalidBorder = Color(0xFFFDE68A)
}

private val ForgeGuardColorScheme = lightColorScheme(
    primary = ForgeGuardPalette.Cobalt,
    onPrimary = Color.White,
    primaryContainer = ForgeGuardPalette.CobaltSoft,
    onPrimaryContainer = ForgeGuardPalette.DeepNavy,
    secondary = ForgeGuardPalette.DeepNavy,
    onSecondary = Color.White,
    background = ForgeGuardPalette.MistBackground,
    onBackground = ForgeGuardPalette.TextPrimary,
    surface = ForgeGuardPalette.SurfaceCard,
    onSurface = ForgeGuardPalette.TextPrimary,
    surfaceVariant = ForgeGuardPalette.SurfaceSubtle,
    onSurfaceVariant = ForgeGuardPalette.TextSecondary,
    outline = ForgeGuardPalette.CardBorder,
    error = ForgeGuardPalette.ForgedCrimson,
    errorContainer = ForgeGuardPalette.ForgedContainer,
    onErrorContainer = ForgeGuardPalette.ForgedCrimson
)

val ForgeGuardTypography = Typography(
    headlineLarge = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.Bold,
        fontSize = 26.sp,
        lineHeight = 32.sp,
        letterSpacing = (-0.5).sp
    ),
    headlineSmall = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.Bold,
        fontSize = 22.sp,
        lineHeight = 28.sp,
        letterSpacing = (-0.3).sp
    ),
    titleLarge = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.Bold,
        fontSize = 18.sp,
        lineHeight = 24.sp,
        letterSpacing = (-0.2).sp
    ),
    titleMedium = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.SemiBold,
        fontSize = 16.sp,
        lineHeight = 22.sp
    ),
    titleSmall = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.SemiBold,
        fontSize = 14.sp,
        lineHeight = 19.sp
    ),
    bodyMedium = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.Normal,
        fontSize = 14.sp,
        lineHeight = 21.sp
    ),
    bodySmall = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.Normal,
        fontSize = 13.sp,
        lineHeight = 19.sp
    ),
    labelLarge = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.SemiBold,
        fontSize = 14.sp,
        lineHeight = 18.sp
    ),
    labelMedium = TextStyle(
        fontFamily = FontFamily.Monospace,
        fontWeight = FontWeight.SemiBold,
        fontSize = 12.sp,
        lineHeight = 16.sp
    ),
    labelSmall = TextStyle(
        fontFamily = FontFamily.SansSerif,
        fontWeight = FontWeight.Medium,
        fontSize = 11.sp,
        lineHeight = 15.sp,
        letterSpacing = 0.2.sp
    )
)

@Composable
fun ForgeGuardTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = ForgeGuardColorScheme,
        typography = ForgeGuardTypography,
        content = content
    )
}
