package com.forgeguard.mobile.ui.theme

import android.provider.Settings
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.foundation.interaction.InteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.R

val InterFontFamily: FontFamily = FontFamily(
    Font(resId = R.font.inter_regular, weight = FontWeight.Normal),
    Font(resId = R.font.inter_medium, weight = FontWeight.Medium),
    Font(resId = R.font.inter_semibold, weight = FontWeight.SemiBold),
    Font(resId = R.font.inter_bold, weight = FontWeight.Bold)
)

val SpaceGroteskFontFamily: FontFamily = FontFamily(
    Font(resId = R.font.space_grotesk_medium, weight = FontWeight.Medium),
    Font(resId = R.font.space_grotesk_semibold, weight = FontWeight.SemiBold),
    Font(resId = R.font.space_grotesk_bold, weight = FontWeight.Bold)
)

object ForgeGuardPalette {
    val Background = Color(0xFF0A101F)
    val BackgroundGlowTop = Color(0xFF121B31)
    val RecessedWell = Color(0xFF0E1629)
    val ScannerChamber = Color(0xFF070C18)
    val Card = Color(0xFF121B31)
    val CardTop = Color(0xFF16213B)
    val CardBottom = Color(0xFF10182C)
    val CardElevated = Color(0xFF18233E)
    val CardSubtle = Color(0xFF0E1629)
    val NavBackground = Color(0xF210182C)
    val NavBorder = Color(0xFF243253)
    val NavActivePill = Color(0xFF162A5A)
    val NavActivePillBorder = Color(0x8C2F6BFF)
    val NavActiveContent = Color(0xFFF1F5FF)
    val NavInactiveContent = Color(0xFF8E9EBF)
    val CardBorder = Color(0xFF243253)
    val SpecularBorderTop = Color(0x26FFFFFF)
    val SpecularBorderMid = Color(0xFF243253)
    val SpecularBorderBottom = Color(0x88243253)
    val TicketNotchBg = Color(0xFF0A101F)
    val OutlineSubtle = Color(0xFF1A2540)
    val DashedBorder = Color(0xFF35487A)
    val IconTileBg = Color(0xFF121B31)
    val UploadIconBg = Color(0xFF162A5A)
    val UploadIconTint = Color(0xFFB5C4FF)
    val LogoIconTint = Color(0xFFB5C4FF)

    val TextPrimary = Color(0xFFF1F5FF)
    val TextMuted = Color(0xFF9DABC9)
    val TextSubtle = Color(0xFF8393B3)

    val PrimaryBlue = Color(0xFF2F6BFF)
    val PrimaryBlueTop = Color(0xFF437BFF)
    val PrimaryBlueBottom = Color(0xFF245AE5)
    val PrimaryBluePressed = Color(0xFF2559DB)
    val PrimaryBlueSoft = Color(0x262F6BFF)
    val PrimaryBlueBorder = Color(0x662F6BFF)

    val SuccessGreen = Color(0xFF3DDC97)
    val SuccessHighlight = Color(0xFF6EF0B5)
    val SuccessGlowWash = Color(0x303DDC97)
    val SuccessTextSoft = Color(0xFF3DDC97)
    val SuccessTextBright = Color(0xFF3DDC97)
    val SuccessOnPill = Color(0xFF002112)
    val SuccessCardTop = Color(0xFF0B2922)
    val SuccessCardBottom = Color(0xFF0B2922)
    val SuccessCardBg = Color(0xFF0B2922)
    val SuccessInnerBg = Color(0xFF121B31)
    val SuccessBorder = Color(0x733DDC97)
    val SuccessTrack = Color(0xFF071B17)

    val DangerRed = Color(0xFFFF6B7A)
    val DangerHighlight = Color(0xFFFF93A0)
    val DangerGlowWash = Color(0x34FF6B7A)
    val DangerTextSoft = Color(0xFFFF8C98)
    val DangerTextBright = Color(0xFFFF6B7A)
    val DangerOnPill = Color(0xFF40000C)
    val DangerCardTop = Color(0xFF2B1522)
    val DangerCardBottom = Color(0xFF2B1522)
    val DangerCardBg = Color(0xFF2B1522)
    val DangerInnerBg = Color(0xFF121B31)
    val DangerBorder = Color(0x73FF6B7A)
    val DangerTrack = Color(0xFF230C15)

    val WarningAmber = Color(0xFFFFB84D)
    val WarningHighlight = Color(0xFFFFCF80)
    val WarningGlowWash = Color(0x30FFB84D)
    val WarningTextSoft = Color(0xFFFAD8A0)
    val WarningOnPill = Color(0xFF291800)
    val WarningCardTop = Color(0xFF2B2214)
    val WarningCardBottom = Color(0xFF2B2214)
    val WarningCardBg = Color(0xFF2B2214)
    val WarningInnerBg = Color(0xFF121B31)
    val WarningBorder = Color(0x73FFB84D)
    val WarningTrack = Color(0xFF231807)
}

object ForgeGuardTokens {
    val BottomNavHeight = 64.dp
    val BottomNavTotalClearance = 88.dp
    val MinTapTarget = 48.dp
    val CardRadius = 22.dp
    val InfoCardRadius = 20.dp
    val RowCardRadius = 20.dp
    val InnerRadius = 16.dp
    val ButtonRadius = 16.dp
    val ScreenHorizontalPadding = 16.dp
}

private val ForgeGuardDarkColorScheme = darkColorScheme(
    primary = ForgeGuardPalette.PrimaryBlue,
    onPrimary = ForgeGuardPalette.TextPrimary,
    primaryContainer = ForgeGuardPalette.NavActivePill,
    onPrimaryContainer = ForgeGuardPalette.NavActiveContent,
    secondary = ForgeGuardPalette.SuccessGreen,
    onSecondary = ForgeGuardPalette.SuccessOnPill,
    secondaryContainer = ForgeGuardPalette.SuccessCardBg,
    onSecondaryContainer = ForgeGuardPalette.SuccessTextSoft,
    tertiary = ForgeGuardPalette.WarningAmber,
    onTertiary = ForgeGuardPalette.WarningOnPill,
    tertiaryContainer = ForgeGuardPalette.WarningCardBg,
    onTertiaryContainer = ForgeGuardPalette.WarningTextSoft,
    background = ForgeGuardPalette.Background,
    onBackground = ForgeGuardPalette.TextPrimary,
    surface = ForgeGuardPalette.Card,
    onSurface = ForgeGuardPalette.TextPrimary,
    surfaceVariant = ForgeGuardPalette.CardElevated,
    onSurfaceVariant = ForgeGuardPalette.TextMuted,
    outline = ForgeGuardPalette.CardBorder,
    outlineVariant = ForgeGuardPalette.NavBorder,
    error = ForgeGuardPalette.DangerRed,
    onError = ForgeGuardPalette.DangerOnPill,
    errorContainer = ForgeGuardPalette.DangerCardBg,
    onErrorContainer = ForgeGuardPalette.DangerTextSoft
)

val ForgeGuardTypography = Typography(
    displayLarge = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 48.sp,
        lineHeight = 52.sp,
        letterSpacing = (-1.0).sp
    ),
    displayMedium = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 40.sp,
        lineHeight = 44.sp,
        letterSpacing = (-0.8).sp
    ),
    displaySmall = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 34.sp,
        lineHeight = 40.sp,
        letterSpacing = (-0.6).sp
    ),
    headlineLarge = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 32.sp,
        lineHeight = 38.sp,
        letterSpacing = (-0.5).sp
    ),
    headlineMedium = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 28.sp,
        lineHeight = 34.sp,
        letterSpacing = (-0.4).sp
    ),
    headlineSmall = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 22.sp,
        lineHeight = 28.sp,
        letterSpacing = (-0.2).sp
    ),
    titleLarge = TextStyle(
        fontFamily = SpaceGroteskFontFamily,
        fontWeight = FontWeight.Bold,
        fontSize = 20.sp,
        lineHeight = 24.sp,
        letterSpacing = (-0.2).sp
    ),
    titleMedium = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.SemiBold,
        fontSize = 16.sp,
        lineHeight = 22.sp
    ),
    titleSmall = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.SemiBold,
        fontSize = 14.sp,
        lineHeight = 20.sp
    ),
    bodyLarge = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.Normal,
        fontSize = 15.sp,
        lineHeight = 22.sp
    ),
    bodyMedium = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.Normal,
        fontSize = 14.sp,
        lineHeight = 21.sp
    ),
    bodySmall = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.Normal,
        fontSize = 13.sp,
        lineHeight = 19.sp
    ),
    labelLarge = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.SemiBold,
        fontSize = 15.sp,
        lineHeight = 20.sp
    ),
    labelMedium = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.SemiBold,
        fontSize = 13.sp,
        lineHeight = 16.sp
    ),
    labelSmall = TextStyle(
        fontFamily = InterFontFamily,
        fontWeight = FontWeight.Medium,
        fontSize = 12.sp,
        lineHeight = 16.sp,
        letterSpacing = 0.2.sp
    )
)

val LocalReducedMotion = staticCompositionLocalOf<Boolean?> { null }

@Composable
fun rememberReducedMotion(): Boolean {
    val override = LocalReducedMotion.current
    if (override != null) return override
    val context = LocalContext.current
    return remember(context) {
        runCatching {
            Settings.Global.getFloat(
                context.contentResolver,
                Settings.Global.ANIMATOR_DURATION_SCALE,
                1f
            ) == 0f
        }.getOrDefault(false)
    }
}

@Composable
fun Modifier.pressScale(
    interactionSource: InteractionSource,
    enabled: Boolean = true,
    pressedScale: Float = 0.975f
): Modifier {
    if (!enabled || rememberReducedMotion()) return this
    val isPressed by interactionSource.collectIsPressedAsState()
    val scale by animateFloatAsState(
        targetValue = if (isPressed) pressedScale else 1f,
        animationSpec = spring(
            dampingRatio = Spring.DampingRatioMediumBouncy,
            stiffness = Spring.StiffnessMedium
        ),
        label = "pressScale"
    )
    return this.graphicsLayer {
        scaleX = scale
        scaleY = scale
    }
}

@Composable
fun ForgeGuardTheme(
    reducedMotionOverride: Boolean? = null,
    content: @Composable () -> Unit
) {
    CompositionLocalProvider(LocalReducedMotion provides reducedMotionOverride) {
        MaterialTheme(
            colorScheme = ForgeGuardDarkColorScheme,
            typography = ForgeGuardTypography,
            content = content
        )
    }
}
