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
    val BackgroundGlowTop = Color(0xFF152344)
    val Card = Color(0xFF121B31)
    val CardElevated = Color(0xFF16213B)
    val CardSubtle = Color(0xFF0F1830)
    val NavBackground = Color(0xFF0E1628)
    val NavBorder = Color(0xFF1F2B45)
    val NavActivePill = Color(0xFF1B2C55)
    val NavActivePillBorder = Color(0xFF2B447E)
    val NavActiveContent = Color(0xFFBFD2FF)
    val CardBorder = Color(0xFF243253)
    val DashedBorder = Color(0xFF35487A)
    val IconTileBg = Color(0xFF18233D)
    val UploadIconBg = Color(0xFF1B2C55)
    val UploadIconTint = Color(0xFF8DB0FF)
    val LogoIconTint = Color(0xFF7FA6FF)

    val TextPrimary = Color(0xFFF1F5FF)
    val TextMuted = Color(0xFF9DABC9)
    val TextSubtle = Color(0xFF7B8AA8)

    val PrimaryBlue = Color(0xFF2F6BFF)
    val PrimaryBluePressed = Color(0xFF2559DB)
    val PrimaryBlueSoft = Color(0x262F6BFF)
    val PrimaryBlueBorder = Color(0xFF3356A8)

    val SuccessGreen = Color(0xFF3DDC97)
    val SuccessTextSoft = Color(0xFF9BEFC8)
    val SuccessTextBright = Color(0xFF6FE3B0)
    val SuccessOnPill = Color(0xFF07281A)
    val SuccessCardTop = Color(0xFF132E23)
    val SuccessCardBottom = Color(0xFF0E221A)
    val SuccessCardBg = Color(0xFF11281F)
    val SuccessInnerBg = Color(0xFF0C1D16)
    val SuccessBorder = Color(0xFF1F5A42)
    val SuccessTrack = Color(0xFF1D4A37)

    val DangerRed = Color(0xFFFF6B7A)
    val DangerTextSoft = Color(0xFFF3B3BB)
    val DangerTextBright = Color(0xFFFF9AA5)
    val DangerOnPill = Color(0xFF2B0A10)
    val DangerCardTop = Color(0xFF301824)
    val DangerCardBottom = Color(0xFF24131D)
    val DangerCardBg = Color(0xFF2B1722)
    val DangerInnerBg = Color(0xFF1A0F17)
    val DangerBorder = Color(0xFF5A2634)
    val DangerTrack = Color(0xFF4A2430)

    val WarningAmber = Color(0xFFFFB84D)
    val WarningTextSoft = Color(0xFFFAD8A0)
    val WarningOnPill = Color(0xFF2A1905)
    val WarningCardTop = Color(0xFF2D2113)
    val WarningCardBottom = Color(0xFF21180E)
    val WarningCardBg = Color(0xFF261C11)
    val WarningInnerBg = Color(0xFF1A130B)
    val WarningBorder = Color(0xFF5A401E)
    val WarningTrack = Color(0xFF473319)
}

object ForgeGuardTokens {
    val BottomNavHeight = 72.dp
    val MinTapTarget = 48.dp
    val CardRadius = 22.dp
    val InfoCardRadius = 20.dp
    val RowCardRadius = 18.dp
    val InnerRadius = 16.dp
    val ButtonRadius = 16.dp
    val ScreenHorizontalPadding = 20.dp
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
