package com.forgeguard.mobile.ui.design

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.keyframes
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.Lightbulb
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.PriorityHigh
import androidx.compose.material.icons.rounded.Schedule
import androidx.compose.material3.Icon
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
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.scale
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.model.ReceiptVerdict
import com.forgeguard.mobile.ui.components.ForgeGuardIcons
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.SpaceGroteskFontFamily
import com.forgeguard.mobile.ui.theme.pressScale
import com.forgeguard.mobile.ui.theme.rememberReducedMotion
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

/** ForgeGuard redesign tokens: one navy canvas, soft glows, glass surfaces. */
object Fg {
    val Bg = Color(0xFF070C18)
    val Text = Color(0xFFF1F5FF)
    val Muted = Color(0xFF9DABC9)
    val Soft = Color(0xFFC5D0E8)
    val Blue = Color(0xFF2B64F2)
    val BlueBright = Color(0xFF4F8BFF)
    val BlueDeep = Color(0xFF1B3FB8)
    val BlueText = Color(0xFF8DB0FF)
    val Bracket = Color(0xFF5C8DFF)
    val NavActive = Color(0xFFDCE7FF)
    val NavSurface = Color(0xF0121B32)
    val Green = Color(0xFF3DDC97)
    val GreenText = Color(0xFF5BE3A8)
    val Red = Color(0xFFFF5C6C)
    val RedText = Color(0xFFFF8E9A)
    val Amber = Color(0xFFFFB84D)
    val AmberText = Color(0xFFFFCF80)
    val Violet = Color(0xFF7C5CFF)
    val GlassTop = Color(0x12FFFFFF)
    val GlassBottom = Color(0x07FFFFFF)
    val Glass = Color(0x0FFFFFFF)
    val Border = Color(0x17FFFFFF)
    val SheetBg = Color(0xFF111A30)
}

enum class Tone(val accent: Color, val text: Color, val glow: Color) {
    BLUE(Color(0xFF2B64F2), Color(0xFF8DB0FF), Color(0xFF2854EB)),
    GREEN(Color(0xFF3DDC97), Color(0xFF5BE3A8), Color(0xFF1CB078)),
    RED(Color(0xFFFF5C6C), Color(0xFFFF8E9A), Color(0xFFE03454)),
    AMBER(Color(0xFFFFB84D), Color(0xFFFFCF80), Color(0xFFD9962B)),
    VIOLET(Color(0xFF7C5CFF), Color(0xFFB9A8FF), Color(0xFF5A46EB))
}

object FgType {
    val Display = TextStyle(fontFamily = SpaceGroteskFontFamily, fontWeight = FontWeight.Bold, fontSize = 34.sp, lineHeight = 40.sp, letterSpacing = (-0.6).sp)
    val Verdict = TextStyle(fontFamily = SpaceGroteskFontFamily, fontWeight = FontWeight.Bold, fontSize = 38.sp, lineHeight = 44.sp, letterSpacing = (-0.8).sp)
    val Title = TextStyle(fontFamily = SpaceGroteskFontFamily, fontWeight = FontWeight.Bold, fontSize = 30.sp, lineHeight = 36.sp, letterSpacing = (-0.5).sp)
    val Brand = TextStyle(fontFamily = SpaceGroteskFontFamily, fontWeight = FontWeight.Bold, fontSize = 20.sp, lineHeight = 24.sp, letterSpacing = (-0.3).sp)
    val H2 = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.SemiBold, fontSize = 17.sp, lineHeight = 22.sp)
    val Lead = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.SemiBold, fontSize = 19.sp, lineHeight = 26.sp)
    val BodyLg = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.Normal, fontSize = 16.sp, lineHeight = 24.sp)
    val Body = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.Normal, fontSize = 15.sp, lineHeight = 22.sp)
    val BodyStrong = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.SemiBold, fontSize = 15.sp, lineHeight = 20.sp)
    val Label = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.SemiBold, fontSize = 13.sp, lineHeight = 16.sp)
    val Small = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.Normal, fontSize = 13.sp, lineHeight = 18.sp)
    val Tiny = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.Normal, fontSize = 12.sp, lineHeight = 16.sp)
    val Button = TextStyle(fontFamily = InterFontFamily, fontWeight = FontWeight.SemiBold, fontSize = 17.sp, lineHeight = 22.sp)
}

enum class VerdictKind(val tone: Tone, val icon: ImageVector, val word: String) {
    AUTHENTIC(Tone.GREEN, Icons.Rounded.Check, "Authentic"),
    FORGED(Tone.RED, Icons.Rounded.Close, "Forged"),
    INVALID(Tone.AMBER, Icons.Rounded.PriorityHigh, "Not GCash")
}

fun ReceiptVerdict.toKind(): VerdictKind = when (this) {
    ReceiptVerdict.AUTHENTIC -> VerdictKind.AUTHENTIC
    ReceiptVerdict.FORGED -> VerdictKind.FORGED
    ReceiptVerdict.INVALID -> VerdictKind.INVALID
}

fun formatSure(confidence: Float): String {
    val pct = (confidence * 100f).coerceIn(0f, 99.9f)
    return if (pct >= 99.5f || pct < 10f) String.format("%.1f%%", pct) else String.format("%.0f%%", pct)
}

private val RiseEasing = CubicBezierEasing(0.2f, 0.8f, 0.2f, 1f)

/** Fade-up entrance. Static when reduced motion is on. */
@Composable
fun Modifier.rise(delayMs: Int = 0): Modifier {
    if (rememberReducedMotion()) return this
    val progress = remember { Animatable(0f) }
    val shift = with(LocalDensity.current) { 16.dp.toPx() }
    LaunchedEffect(Unit) {
        delay(delayMs.toLong())
        progress.animateTo(1f, tween(650, easing = RiseEasing))
    }
    return this.graphicsLayer {
        alpha = progress.value
        translationY = (1f - progress.value) * shift
    }
}

@Composable
fun Modifier.tap(
    onClick: () -> Unit,
    shape: Shape = RoundedCornerShape(18.dp),
    role: Role = Role.Button
): Modifier {
    val source = remember { MutableInteractionSource() }
    return this
        .pressScale(source, pressedScale = 0.97f)
        .clip(shape)
        .clickable(
            interactionSource = source,
            indication = ripple(color = Color(0x33B5C4FF)),
            role = role,
            onClick = onClick
        )
}

fun Modifier.glass(shape: Shape = RoundedCornerShape(24.dp), flat: Boolean = false): Modifier =
    this
        .clip(shape)
        .background(
            if (flat) Brush.verticalGradient(listOf(Fg.Glass, Fg.Glass))
            else Brush.verticalGradient(listOf(Fg.GlassTop, Fg.GlassBottom))
        )
        .border(1.dp, Fg.Border, shape)

/** One continuous navy canvas with soft glows that blend into each other and drift slowly. */
@Composable
fun GlowBackground(
    tone: Tone = Tone.BLUE,
    secondary: Color = Fg.Violet,
    modifier: Modifier = Modifier,
    content: @Composable BoxScope.() -> Unit
) {
    val reduced = rememberReducedMotion()
    var a = 0.5f
    var b = 0.5f
    if (!reduced) {
        val t = rememberInfiniteTransition(label = "glow")
        val p1 by t.animateFloat(0f, 1f, infiniteRepeatable(tween(12000, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "p1")
        val p2 by t.animateFloat(0f, 1f, infiniteRepeatable(tween(16000, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "p2")
        a = p1
        b = p2
    }
    Box(
        modifier = modifier
            .fillMaxSize()
            .background(Fg.Bg)
            .drawBehind {
                val w = size.width
                val h = size.height
                val topCenter = Offset(w / 2f, -h * 0.05f)
                val topR = h * 0.44f
                scale(scaleX = 1.5f, scaleY = 1f, pivot = Offset(w / 2f, 0f)) {
                    drawCircle(
                        brush = Brush.radialGradient(listOf(tone.glow.copy(alpha = 0.46f), Color.Transparent), topCenter, topR),
                        radius = topR,
                        center = topCenter
                    )
                }
                val br = Offset(w, h)
                drawCircle(Brush.radialGradient(listOf(secondary.copy(alpha = 0.20f), Color.Transparent), br, w * 0.95f), w * 0.95f, br)
                val c1 = Offset(w * 0.02f + a * w * 0.14f, h * 0.44f + a * h * 0.04f)
                drawCircle(Brush.radialGradient(listOf(tone.accent.copy(alpha = 0.17f), Color.Transparent), c1, w * 0.6f), w * 0.6f, c1)
                val c2 = Offset(w * 0.98f - b * w * 0.14f, h * 0.70f - b * h * 0.04f)
                drawCircle(Brush.radialGradient(listOf(secondary.copy(alpha = 0.13f), Color.Transparent), c2, w * 0.5f), w * 0.5f, c2)
            },
        content = content
    )
}

@Composable
fun ShieldGlyph(modifier: Modifier = Modifier, fill: Color = Color(0xFFF4F8FF), check: Color = Color(0xFF0FA968)) {
    Canvas(modifier) {
        val s = size.minDimension / 64f
        val ox = (size.width - 64f * s) / 2f
        val oy = (size.height - 64f * s) / 2f
        fun x(v: Float) = ox + v * s
        fun y(v: Float) = oy + v * s
        val shield = Path().apply {
            moveTo(x(32f), y(4f)); lineTo(x(54f), y(11f)); lineTo(x(54f), y(32f))
            cubicTo(x(54f), y(45f), x(44f), y(54f), x(32f), y(60f))
            cubicTo(x(20f), y(54f), x(10f), y(45f), x(10f), y(32f))
            lineTo(x(10f), y(11f)); close()
        }
        drawPath(shield, fill)
        val tick = Path().apply { moveTo(x(21f), y(32f)); lineTo(x(29f), y(40f)); lineTo(x(44f), y(23f)) }
        drawPath(tick, check, style = Stroke(width = 6f * s, cap = StrokeCap.Round, join = StrokeJoin.Round))
    }
}

/** The app mark: blue squircle, white shield, green check. */
@Composable
fun LogoMark(size: Dp, modifier: Modifier = Modifier) {
    val shape = RoundedCornerShape(size * 0.3f)
    Box(
        modifier = modifier
            .size(size)
            .shadow(size * 0.18f, shape, ambientColor = Fg.Blue, spotColor = Fg.Blue)
            .clip(shape)
            .background(Brush.linearGradient(listOf(Fg.BlueBright, Fg.Blue, Fg.BlueDeep)))
            .drawBehind {
                drawCircle(
                    Brush.radialGradient(listOf(Color.White.copy(alpha = 0.30f), Color.Transparent), Offset(size.toPx() * 0.3f, 0f), size.toPx() * 0.8f),
                    size.toPx() * 0.8f,
                    Offset(size.toPx() * 0.3f, 0f)
                )
            },
        contentAlignment = Alignment.Center
    ) {
        ShieldGlyph(Modifier.size(size * 0.6f))
    }
}

@Composable
fun BrandHeader(modifier: Modifier = Modifier) {
    Row(modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
        LogoMark(40.dp)
        Text("ForgeGuard", style = FgType.Brand, color = Fg.Text, modifier = Modifier.weight(1f))
        ToneChip("Offline", Tone.GREEN, icon = ForgeGuardIcons.Lock)
    }
}

@Composable
fun ToneChip(text: String, tone: Tone, modifier: Modifier = Modifier, icon: ImageVector? = null) {
    Row(
        modifier = modifier
            .heightIn(min = 30.dp)
            .clip(CircleShape)
            .background(tone.accent.copy(alpha = 0.14f))
            .border(1.dp, tone.accent.copy(alpha = 0.35f), CircleShape)
            .padding(horizontal = 12.dp, vertical = 5.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        if (icon != null) Icon(icon, contentDescription = null, tint = tone.text, modifier = Modifier.size(14.dp))
        Text(text, style = FgType.Label.copy(fontWeight = FontWeight.Bold), color = tone.text, maxLines = 1)
    }
}

@Composable
fun PrimaryButton(text: String, onClick: () -> Unit, modifier: Modifier = Modifier, icon: ImageVector? = null) {
    val shape = RoundedCornerShape(18.dp)
    val reduced = rememberReducedMotion()
    var shineX = -1f
    if (!reduced) {
        val t = rememberInfiniteTransition(label = "shine")
        val v by t.animateFloat(
            initialValue = -0.6f,
            targetValue = 1.4f,
            animationSpec = infiniteRepeatable(keyframes {
                durationMillis = 5200
                -0.6f at 0
                -0.6f at 2800
                1.4f at 5200
            }),
            label = "shineX"
        )
        shineX = v
    }
    Box(
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = 58.dp)
            .shadow(18.dp, shape, ambientColor = Fg.Blue, spotColor = Fg.Blue)
            .tap(onClick, shape)
            .background(Brush.verticalGradient(listOf(Color(0xFF3A72FF), Fg.Blue)))
            .drawWithContent {
                drawContent()
                if (shineX > -0.6f) {
                    val x = shineX * size.width
                    drawRect(
                        Brush.horizontalGradient(listOf(Color.Transparent, Color.White.copy(alpha = 0.26f), Color.Transparent), startX = x - 70f, endX = x + 70f)
                    )
                }
            }
            .padding(horizontal = 20.dp, vertical = 14.dp),
        contentAlignment = Alignment.Center
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            if (icon != null) Icon(icon, contentDescription = null, tint = Color.White, modifier = Modifier.size(22.dp))
            Text(text, style = FgType.Button, color = Color.White, maxLines = 1)
        }
    }
}

@Composable
fun IconCircleButton(icon: ImageVector, contentDescription: String, onClick: () -> Unit, modifier: Modifier = Modifier) {
    Box(
        modifier = modifier
            .size(48.dp)
            .tap(onClick, CircleShape)
            .background(Color.White.copy(alpha = 0.07f))
            .border(1.dp, Color.White.copy(alpha = 0.10f), CircleShape)
            .semantics { },
        contentAlignment = Alignment.Center
    ) {
        Icon(icon, contentDescription = contentDescription, tint = Fg.Text, modifier = Modifier.size(22.dp))
    }
}

@Composable
fun TipCard(text: String, modifier: Modifier = Modifier, onClick: (() -> Unit)? = null) {
    val shape = RoundedCornerShape(18.dp)
    Row(
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = 56.dp)
            .then(if (onClick != null) Modifier.tap(onClick, shape) else Modifier.clip(shape))
            .background(Fg.Amber.copy(alpha = 0.08f))
            .border(1.dp, Fg.Amber.copy(alpha = 0.25f), shape)
            .padding(horizontal = 14.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Icon(Icons.Outlined.Lightbulb, contentDescription = null, tint = Fg.Amber, modifier = Modifier.size(20.dp))
        Text(text, style = FgType.Small, color = Fg.Text, modifier = Modifier.weight(1f))
        if (onClick != null) Icon(ForgeGuardIcons.ChevronRight, contentDescription = null, tint = Fg.Muted, modifier = Modifier.size(18.dp))
    }
}

@Composable
fun SectionLabel(text: String, modifier: Modifier = Modifier) {
    Text(text, style = FgType.Label, color = Fg.Muted, modifier = modifier)
}

/** A drawn receipt (no real data), used in illustrations. */
@Composable
fun ReceiptArt(modifier: Modifier = Modifier) {
    Canvas(modifier) {
        val w = size.width
        val h = size.height
        val r = w * 0.11f
        drawRoundRect(Color.White.copy(alpha = 0.10f), cornerRadius = CornerRadius(r))
        drawRoundRect(Color.White.copy(alpha = 0.18f), cornerRadius = CornerRadius(r), style = Stroke(1.dp.toPx()))
        val px = w * 0.115f
        val bar = h * 0.036f
        val br = CornerRadius(bar / 2f)
        var y = h * 0.10f
        drawRoundRect(Fg.Blue, Offset(px, y), Size(w * 0.15f, w * 0.15f), CornerRadius(w * 0.05f))
        drawRoundRect(Color.White.copy(alpha = 0.28f), Offset(px + w * 0.21f, y + w * 0.055f), Size(w * 0.56f, bar), br)
        y += w * 0.15f + h * 0.07f
        drawRoundRect(Color.White.copy(alpha = 0.18f), Offset(px, y), Size(w * 0.69f, bar), br)
        y += bar + h * 0.06f
        drawRoundRect(Color.White.copy(alpha = 0.18f), Offset(px, y), Size(w * 0.53f, bar), br)
        y += bar + h * 0.08f
        drawLine(
            Color.White.copy(alpha = 0.22f), Offset(px, y), Offset(w - px, y), 1.5.dp.toPx(),
            pathEffect = PathEffect.dashPathEffect(floatArrayOf(8f, 6f))
        )
        y += h * 0.08f
        drawRoundRect(Color(0xBF7AA0FF), Offset(px, y), Size(w * 0.48f, h * 0.08f), CornerRadius(h * 0.025f))
        y += h * 0.15f
        drawRoundRect(Color.White.copy(alpha = 0.14f), Offset(px, y), Size(w * 0.62f, bar), br)
    }
}

private fun androidx.compose.ui.graphics.drawscope.DrawScope.cornerBrackets(len: Float, stroke: Float, color: Color) {
    val w = size.width
    val h = size.height
    val r = len * 0.45f
    val st = Stroke(width = stroke, cap = StrokeCap.Round, join = StrokeJoin.Round)
    fun corner(p: Path) = drawPath(p, color, style = st)
    corner(Path().apply { moveTo(0f, len); lineTo(0f, r); quadraticTo(0f, 0f, r, 0f); lineTo(len, 0f) })
    corner(Path().apply { moveTo(w - len, 0f); lineTo(w - r, 0f); quadraticTo(w, 0f, w, r); lineTo(w, len) })
    corner(Path().apply { moveTo(0f, h - len); lineTo(0f, h - r); quadraticTo(0f, h, r, h); lineTo(len, h) })
    corner(Path().apply { moveTo(w - len, h); lineTo(w - r, h); quadraticTo(w, h, w, h - r); lineTo(w, h - len) })
}

/** Glass stage with corner brackets, a floating receipt (or the real image) and a sweeping scan line. */
@Composable
fun ScanStage(
    modifier: Modifier = Modifier,
    bitmap: ImageBitmap? = null,
    caption: String? = null,
    receiptWidth: Dp = 124.dp,
    fast: Boolean = false,
    onClick: (() -> Unit)? = null
) {
    val reduced = rememberReducedMotion()
    var scan = 0.5f
    var float = 0f
    if (!reduced) {
        val t = rememberInfiniteTransition(label = "stage")
        val s by t.animateFloat(0f, 1f, infiniteRepeatable(tween(if (fast) 1100 else 1700, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "scan")
        val f by t.animateFloat(0f, 1f, infiniteRepeatable(tween(2250, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "float")
        scan = s
        float = f
    }
    val shape = RoundedCornerShape(28.dp)
    BoxWithConstraints(
        modifier = modifier
            .then(if (onClick != null) Modifier.tap(onClick, shape) else Modifier)
            .glass(shape)
    ) {
        Box(
            Modifier
                .align(Alignment.Center)
                .requiredSize(maxHeight * 1.0f)
                .background(Brush.radialGradient(listOf(Fg.Blue.copy(alpha = 0.32f), Color.Transparent)))
        )
        if (bitmap != null) {
            Image(
                bitmap = bitmap,
                contentDescription = "Receipt being checked",
                contentScale = ContentScale.Fit,
                modifier = Modifier
                    .align(Alignment.Center)
                    .padding(horizontal = 36.dp, vertical = 30.dp)
                    .fillMaxSize()
                    .clip(RoundedCornerShape(10.dp))
            )
        } else {
            ReceiptArt(
                Modifier
                    .align(Alignment.Center)
                    .offset(y = (-6f * float).dp - if (caption != null) 8.dp else 0.dp)
                    .size(receiptWidth, receiptWidth * 1.3f)
            )
        }
        Canvas(Modifier.fillMaxSize().padding(24.dp)) {
            cornerBrackets(28.dp.toPx(), 3.dp.toPx(), Fg.Bracket)
        }
        Canvas(Modifier.fillMaxSize().padding(horizontal = 24.dp, vertical = 24.dp)) {
            val y = size.height * (0.06f + 0.88f * scan)
            val glowH = 16.dp.toPx()
            drawRect(
                Brush.verticalGradient(listOf(Color.Transparent, Fg.Green.copy(alpha = 0.30f), Color.Transparent), startY = y - glowH, endY = y + glowH),
                topLeft = Offset(0f, y - glowH), size = Size(size.width, glowH * 2)
            )
            drawRoundRect(
                Brush.horizontalGradient(listOf(Fg.Green.copy(alpha = 0f), Fg.Green, Fg.Green, Fg.Green.copy(alpha = 0f))),
                topLeft = Offset(0f, y - 1.5.dp.toPx()), size = Size(size.width, 3.dp.toPx()), cornerRadius = CornerRadius(2f)
            )
        }
        if (caption != null) {
            Text(caption, style = FgType.Tiny, color = Fg.Muted, modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = 10.dp))
        }
    }
}

/** Big verdict ring: draws itself, then the icon pops in, with a soft pulsing glow behind. */
@Composable
fun VerdictRing(kind: VerdictKind, modifier: Modifier = Modifier, size: Dp = 148.dp, glow: Boolean = true) {
    val tone = kind.tone
    val reduced = rememberReducedMotion()
    val sweep = remember(kind) { Animatable(if (reduced) 1f else 0f) }
    val pop = remember(kind) { Animatable(if (reduced) 1f else 0f) }
    LaunchedEffect(kind, reduced) {
        if (!reduced) {
            delay(250)
            launch { sweep.animateTo(1f, tween(1000, easing = CubicBezierEasing(0.3f, 0.7f, 0.2f, 1f))) }
            delay(550)
            pop.animateTo(1f, spring(dampingRatio = 0.45f, stiffness = 380f))
        }
    }
    var pulse = 0.85f
    if (glow && !reduced) {
        val t = rememberInfiniteTransition(label = "ringGlow")
        val p by t.animateFloat(0.7f, 1f, infiniteRepeatable(tween(1800, easing = FastOutSlowInEasing), RepeatMode.Reverse), label = "pulse")
        pulse = p
    }
    Box(modifier.size(size), contentAlignment = Alignment.Center) {
        if (glow) {
            Canvas(
                Modifier
                    .requiredSize(size * 1.6f)
                    .graphicsLayer {
                        alpha = pulse
                        scaleX = 0.94f + 0.1f * pulse
                        scaleY = 0.94f + 0.1f * pulse
                    }
            ) {
                drawCircle(Brush.radialGradient(listOf(tone.accent.copy(alpha = 0.40f), Color.Transparent)))
            }
        }
        Canvas(Modifier.size(size)) {
            val stroke = (size.toPx() * 0.054f).coerceAtLeast(4.dp.toPx())
            val r = this.size.minDimension / 2f - stroke / 2f
            drawCircle(tone.accent.copy(alpha = 0.12f), radius = r)
            drawCircle(tone.accent.copy(alpha = 0.22f), radius = r, style = Stroke(stroke))
            drawArc(
                color = tone.accent,
                startAngle = -90f,
                sweepAngle = 360f * sweep.value,
                useCenter = false,
                topLeft = Offset(stroke / 2f, stroke / 2f),
                size = Size(this.size.width - stroke, this.size.height - stroke),
                style = Stroke(stroke, cap = StrokeCap.Round)
            )
        }
        Icon(
            kind.icon,
            contentDescription = null,
            tint = tone.accent,
            modifier = Modifier
                .size(size * 0.44f)
                .graphicsLayer {
                    val p = pop.value
                    scaleX = 0.4f + 0.6f * p
                    scaleY = 0.4f + 0.6f * p
                    alpha = p.coerceIn(0f, 1f)
                }
        )
    }
}

@Composable
fun VerdictDot(kind: VerdictKind, size: Dp = 40.dp) {
    Box(
        Modifier
            .size(size)
            .clip(CircleShape)
            .background(kind.tone.accent.copy(alpha = 0.14f)),
        contentAlignment = Alignment.Center
    ) {
        Icon(kind.icon, contentDescription = null, tint = kind.tone.accent, modifier = Modifier.size(size * 0.5f))
    }
}

/** One receipt row used by Results, History and Home's recent list. */
@Composable
fun ReceiptRow(
    name: String,
    kind: VerdictKind,
    chip: String,
    modifier: Modifier = Modifier,
    sub: String? = null,
    onClick: (() -> Unit)? = null
) {
    val shape = RoundedCornerShape(20.dp)
    Row(
        modifier = modifier
            .fillMaxWidth()
            .heightIn(min = 64.dp)
            .then(if (onClick != null) Modifier.tap(onClick, shape) else Modifier)
            .glass(shape, flat = true)
            .padding(horizontal = 14.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        VerdictDot(kind)
        Column(Modifier.weight(1f)) {
            Text(name, style = FgType.BodyStrong, color = Fg.Text, maxLines = 1, overflow = TextOverflow.Ellipsis)
            if (sub != null) Text(sub, style = FgType.Tiny, color = Fg.Muted, maxLines = 1)
        }
        ToneChip(chip, kind.tone)
        if (onClick != null) Icon(ForgeGuardIcons.ChevronRight, contentDescription = null, tint = Fg.Muted, modifier = Modifier.size(18.dp))
    }
}

enum class FgTab(val label: String, val icon: ImageVector) {
    CHECK("Check", ForgeGuardIcons.ReceiptScan),
    HISTORY("History", Icons.Rounded.Schedule),
    HELP("Help", ForgeGuardIcons.HelpCircle)
}

/** Floating glass pill navigation with a sliding active indicator. */
@Composable
fun FloatingNav(selected: FgTab, onSelect: (FgTab) -> Unit, modifier: Modifier = Modifier) {
    val reduced = rememberReducedMotion()
    val shape = RoundedCornerShape(32.dp)
    Box(
        modifier
            .fillMaxWidth()
            .background(Brush.verticalGradient(listOf(Color.Transparent, Fg.Bg.copy(alpha = 0.85f))))
            .navigationBarsPadding()
            .padding(horizontal = 16.dp, vertical = 14.dp)
    ) {
        BoxWithConstraints(
            Modifier
                .fillMaxWidth()
                .height(64.dp)
                .shadow(16.dp, shape, ambientColor = Color.Black, spotColor = Color.Black)
                .clip(shape)
                .background(Fg.NavSurface)
                .border(1.dp, Fg.Border, shape)
                .padding(6.dp)
        ) {
            val tabs = FgTab.entries
            val gap = 6.dp
            val tabW = (maxWidth - gap * (tabs.size - 1)) / tabs.size
            val target = (tabW + gap) * tabs.indexOf(selected)
            val x by animateDpAsState(target, if (reduced) spring(stiffness = 10000f) else spring(dampingRatio = 0.82f, stiffness = 420f), label = "navX")
            Box(
                Modifier
                    .offset(x = x)
                    .width(tabW)
                    .fillMaxHeight()
                    .clip(CircleShape)
                    .background(Fg.Blue.copy(alpha = 0.28f))
                    .border(1.dp, Fg.Blue.copy(alpha = 0.45f), CircleShape)
            )
            Row(Modifier.fillMaxSize(), horizontalArrangement = Arrangement.spacedBy(gap)) {
                tabs.forEach { tab ->
                    val isSel = tab == selected
                    val c = if (isSel) Fg.NavActive else Fg.Muted
                    Box(
                        Modifier
                            .weight(1f)
                            .fillMaxHeight()
                            .tap({ if (!isSel) onSelect(tab) }, CircleShape, Role.Tab)
                            .semantics { this.selected = isSel; this.role = Role.Tab },
                        contentAlignment = Alignment.Center
                    ) {
                        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(7.dp)) {
                            Icon(tab.icon, contentDescription = null, tint = c, modifier = Modifier.size(20.dp))
                            Text(tab.label, style = FgType.Label.copy(fontSize = 14.sp), color = c, maxLines = 1, softWrap = false)
                        }
                    }
                }
            }
        }
    }
}
