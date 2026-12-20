package com.forgeguard.mobile.ui.screens

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.systemBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Download
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.ui.design.Fg
import com.forgeguard.mobile.ui.design.FgType
import com.forgeguard.mobile.ui.design.GlowBackground
import com.forgeguard.mobile.ui.design.LogoMark
import com.forgeguard.mobile.ui.design.PrimaryButton
import com.forgeguard.mobile.ui.design.ReceiptArt
import com.forgeguard.mobile.ui.design.ToneChip
import com.forgeguard.mobile.ui.design.Tone
import com.forgeguard.mobile.ui.design.VerdictKind
import com.forgeguard.mobile.ui.design.VerdictRing
import com.forgeguard.mobile.ui.design.glass
import com.forgeguard.mobile.ui.design.rise
import com.forgeguard.mobile.ui.design.tap
import com.forgeguard.mobile.ui.theme.rememberReducedMotion
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

@Composable
fun SplashScreen(onFinished: () -> Unit, staticProgress: Float? = null) {
    val reduced = rememberReducedMotion()
    val progress = remember { Animatable(staticProgress ?: 0f) }
    val pop = remember { Animatable(if (reduced || staticProgress != null) 1f else 0f) }
    LaunchedEffect(Unit) {
        if (staticProgress != null) return@LaunchedEffect
        launch { if (!reduced) pop.animateTo(1f, spring(dampingRatio = 0.5f, stiffness = 260f)) }
        delay(250)
        progress.animateTo(1f, tween(if (reduced) 500 else 1800, easing = FastOutSlowInEasing))
        delay(150)
        onFinished()
    }
    GlowBackground(Tone.BLUE) {
        Column(
            Modifier
                .fillMaxSize()
                .systemBarsPadding()
                .padding(bottom = 64.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(Modifier.weight(1f))
            Box(contentAlignment = Alignment.Center) {
                Box(
                    Modifier
                        .requiredSize(230.dp)
                        .background(Brush.radialGradient(listOf(Color(0xFF3C78FF).copy(alpha = 0.45f), Color.Transparent)))
                )
                LogoMark(
                    128.dp,
                    Modifier.graphicsLayer {
                        scaleX = 0.6f + 0.4f * pop.value
                        scaleY = 0.6f + 0.4f * pop.value
                        alpha = pop.value.coerceIn(0f, 1f)
                    }
                )
            }
            Spacer(Modifier.height(36.dp))
            Text(
                buildAnnotatedString {
                    append("Forge")
                    withStyle(SpanStyle(color = Color(0xFF7FA6FF))) { append("Guard") }
                },
                style = FgType.Display.copy(fontSize = 36.sp, lineHeight = 42.sp),
                color = Fg.Text,
                modifier = Modifier.rise(350)
            )
            Text("GCash receipt checker", style = FgType.Body, color = Fg.Muted, modifier = Modifier.padding(top = 6.dp).rise(450))
            Spacer(Modifier.weight(1f))
            Box(
                Modifier
                    .width(200.dp)
                    .height(6.dp)
                    .clip(CircleShape)
                    .background(Color.White.copy(alpha = 0.10f))
            ) {
                Box(
                    Modifier
                        .fillMaxHeight()
                        .fillMaxWidth(progress.value)
                        .clip(CircleShape)
                        .background(Brush.horizontalGradient(listOf(Fg.BlueBright, Color(0xFF7FA6FF))))
                )
            }
            Text("Preparing offline checker", style = FgType.Small, color = Fg.Muted, modifier = Modifier.padding(top = 14.dp))
        }
    }
}

private data class Slide(val title: String, val body: String, val tone: Tone, val secondary: Color)

private val slides = listOf(
    Slide("Download the receipt", "Tap the Download icon in GCash to save the original image.", Tone.BLUE, Fg.Violet),
    Slide("Select your receipts", "Pick 1 to 10 saved images from your gallery.", Tone.VIOLET, Fg.Blue),
    Slide("Get a clear verdict", "Authentic or forged in seconds. Everything runs on your phone, offline.", Tone.GREEN, Fg.Blue)
)

@Composable
fun OnboardingScreen(onDone: () -> Unit, initialPage: Int = 0) {
    val pager = rememberPagerState(initialPage = initialPage) { slides.size }
    val scope = rememberCoroutineScope()
    val page = pager.currentPage
    val slide = slides[page]
    GlowBackground(slide.tone, secondary = slide.secondary) {
        Column(
            Modifier
                .fillMaxSize()
                .systemBarsPadding()
                .padding(horizontal = 20.dp)
                .padding(top = 12.dp, bottom = 24.dp)
        ) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.End) {
                Box(
                    Modifier
                        .heightIn(min = 48.dp)
                        .tap(onDone, CircleShape)
                        .padding(horizontal = 16.dp),
                    contentAlignment = Alignment.Center
                ) { Text("Skip", style = FgType.BodyStrong, color = Fg.Muted) }
            }
            HorizontalPager(state = pager, modifier = Modifier.weight(1f)) { index ->
                val s = slides[index]
                Column(Modifier.fillMaxSize()) {
                    Box(
                        Modifier
                            .padding(top = 8.dp)
                            .fillMaxWidth()
                            .weight(1f)
                            .heightIn(max = 400.dp)
                            .glass(RoundedCornerShape(32.dp)),
                        contentAlignment = Alignment.Center
                    ) {
                        when (index) {
                            0 -> DownloadArt()
                            1 -> GalleryArt()
                            else -> VerdictArt()
                        }
                    }
                    Text(
                        s.title,
                        style = FgType.Title,
                        color = Fg.Text,
                        modifier = Modifier.padding(top = 28.dp).semantics { heading() }
                    )
                    Text(s.body, style = FgType.BodyLg, color = Fg.Muted, minLines = 2, modifier = Modifier.padding(top = 10.dp))
                }
            }
            Row(
                Modifier
                    .fillMaxWidth()
                    .padding(top = 24.dp),
                horizontalArrangement = Arrangement.Center,
                verticalAlignment = Alignment.CenterVertically
            ) {
                slides.indices.forEach { i ->
                    val w by animateDpAsState(if (i == page) 24.dp else 8.dp, label = "dot")
                    val c by animateColorAsState(if (i == page) Fg.Bracket else Color.White.copy(alpha = 0.25f), label = "dotC")
                    Box(
                        Modifier
                            .padding(horizontal = 4.dp)
                            .size(width = w, height = 8.dp)
                            .clip(CircleShape)
                            .background(c)
                    )
                }
            }
            PrimaryButton(
                text = if (page == slides.lastIndex) "Get started" else "Next",
                onClick = {
                    if (page == slides.lastIndex) onDone() else scope.launch { pager.animateScrollToPage(page + 1) }
                },
                modifier = Modifier.padding(top = 20.dp)
            )
        }
    }
}

@Composable
private fun DownloadArt() {
    val reduced = rememberReducedMotion()
    var ping = 0f
    if (!reduced) {
        val t = rememberInfiniteTransition(label = "ping")
        val p by t.animateFloat(0f, 1f, infiniteRepeatable(tween(2000), RepeatMode.Restart), label = "p")
        ping = p
    }
    Box(Modifier.size(width = 240.dp, height = 300.dp)) {
        Box(Modifier.align(Alignment.Center).requiredSize(300.dp).background(Brush.radialGradient(listOf(Fg.Blue.copy(alpha = 0.3f), Color.Transparent))))
        ReceiptArt(Modifier.align(Alignment.TopStart).padding(start = 24.dp, top = 10.dp).size(width = 180.dp, height = 236.dp))
        Box(Modifier.align(Alignment.BottomEnd).padding(end = 8.dp, bottom = 4.dp).size(72.dp), contentAlignment = Alignment.Center) {
            Box(
                Modifier
                    .size(72.dp)
                    .graphicsLayer {
                        val s = if (reduced) 1.15f else 1f + 0.6f * ping
                        scaleX = s; scaleY = s
                        alpha = if (reduced) 0f else (1f - ping) * 0.8f
                    }
                    .border(2.dp, Color(0xFF7FA6FF), CircleShape)
            )
            Box(
                Modifier
                    .size(72.dp)
                    .clip(CircleShape)
                    .background(Fg.Blue),
                contentAlignment = Alignment.Center
            ) {
                Icon(Icons.Rounded.Download, contentDescription = null, tint = Color.White, modifier = Modifier.size(34.dp))
            }
        }
    }
}

@Composable
private fun GalleryArt() {
    val picked = setOf(1, 3, 7)
    Column(Modifier.padding(24.dp).fillMaxSize(), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        repeat(3) { r ->
            Row(Modifier.weight(1f), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                repeat(3) { c ->
                    val i = r * 3 + c
                    val sel = i in picked
                    Box(Modifier.weight(1f).fillMaxHeight()) {
                        Box(
                            Modifier
                                .fillMaxSize()
                                .clip(RoundedCornerShape(14.dp))
                                .background(if (sel) Fg.Blue.copy(alpha = 0.22f) else Color.White.copy(alpha = 0.07f))
                                .border(if (sel) 2.dp else 1.dp, if (sel) Fg.Bracket else Color.White.copy(alpha = 0.10f), RoundedCornerShape(14.dp))
                                .drawBehind {
                                    val px = size.width * 0.14f
                                    val bar = size.height * 0.07f
                                    drawRoundRect(Color.White.copy(alpha = 0.26f), Offset(px, size.height * 0.14f), Size(size.width * 0.5f, bar), CornerRadius(bar / 2))
                                    drawRoundRect(Color.White.copy(alpha = 0.14f), Offset(px, size.height * 0.30f), Size(size.width * 0.7f, bar * 0.8f), CornerRadius(bar / 2))
                                    drawRoundRect(Color.White.copy(alpha = 0.14f), Offset(px, size.height * 0.44f), Size(size.width * 0.45f, bar * 0.8f), CornerRadius(bar / 2))
                                    drawRoundRect(Color(0x997AA0FF), Offset(px, size.height * 0.70f), Size(size.width * 0.42f, bar * 1.6f), CornerRadius(bar / 2))
                                }
                        )
                        if (sel) {
                            Box(
                                Modifier
                                    .align(Alignment.TopEnd)
                                    .offset(x = 6.dp, y = (-6).dp)
                                    .size(26.dp)
                                    .clip(CircleShape)
                                    .background(Fg.Blue)
                                    .border(2.dp, Color(0xFF0B1226), CircleShape),
                                contentAlignment = Alignment.Center
                            ) { Icon(Icons.Rounded.Check, contentDescription = null, tint = Color.White, modifier = Modifier.size(15.dp)) }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun VerdictArt() {
    Column(Modifier.padding(horizontal = 22.dp), verticalArrangement = Arrangement.spacedBy(18.dp)) {
        MiniVerdictCard(VerdictKind.AUTHENTIC, "Looks authentic", "99.9% sure", Modifier.padding(end = 28.dp))
        MiniVerdictCard(VerdictKind.FORGED, "Likely forged", "99.8% sure", Modifier.padding(start = 28.dp))
    }
}

@Composable
fun MiniVerdictCard(kind: VerdictKind, title: String, chip: String, modifier: Modifier = Modifier) {
    val shape = RoundedCornerShape(24.dp)
    Row(
        modifier
            .fillMaxWidth()
            .clip(shape)
            .background(kind.tone.glow.copy(alpha = 0.16f))
            .border(1.dp, kind.tone.accent.copy(alpha = 0.35f), shape)
            .padding(18.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        VerdictRing(kind, size = 60.dp, glow = false)
        Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
            Text(title, style = FgType.Brand.copy(fontSize = 21.sp, lineHeight = 26.sp), color = Fg.Text)
            ToneChip(chip, kind.tone)
        }
    }
}
