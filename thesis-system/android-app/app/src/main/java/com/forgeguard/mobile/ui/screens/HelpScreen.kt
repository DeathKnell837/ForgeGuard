package com.forgeguard.mobile.ui.screens

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.AutoAwesome
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.Download
import androidx.compose.material.icons.rounded.Edit
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.ui.components.ForgeGuardIcons
import com.forgeguard.mobile.ui.design.Fg
import com.forgeguard.mobile.ui.design.FgType
import com.forgeguard.mobile.ui.design.GlowBackground
import com.forgeguard.mobile.ui.design.ReceiptArt
import com.forgeguard.mobile.ui.design.SectionLabel
import com.forgeguard.mobile.ui.design.Tone
import com.forgeguard.mobile.ui.design.ToneChip
import com.forgeguard.mobile.ui.design.VerdictDot
import com.forgeguard.mobile.ui.design.VerdictKind
import com.forgeguard.mobile.ui.design.VerdictRing
import com.forgeguard.mobile.ui.design.glass
import com.forgeguard.mobile.ui.design.rise
import com.forgeguard.mobile.ui.design.tap

private data class Faq(val q: String, val a: String)

private val faqs = listOf(
    Faq("Why not screenshots?", "Status bars, borders and resizing confuse the check. Use Download inside GCash."),
    Faq("Are receipts saved?", "No. Images stay in temporary memory until you clear them or close the app."),
    Faq("Do Messenger receipts work?", "Yes, if the sender downloaded it from GCash first. Tested at 96.36% accuracy."),
    Faq("Should I still check my balance?", "Yes. ForgeGuard helps you decide. Your GCash balance has the final word.")
)

private enum class InfoSheet { TERMS, PRIVACY, ABOUT }

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HelpScreen(
    onSample: (SamplePreset) -> Unit,
    onShowTutorial: () -> Unit,
    bottomPadding: Dp
) {
    var openFaq by rememberSaveable { mutableIntStateOf(0) }
    var sheet by rememberSaveable { mutableStateOf<InfoSheet?>(null) }
    GlowBackground(Tone.BLUE) {
        Column(
            Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .statusBarsPadding()
                .padding(horizontal = 20.dp)
                .padding(top = 16.dp, bottom = bottomPadding + 8.dp)
        ) {
            Text("Help", style = FgType.Display, color = Fg.Text, modifier = Modifier.rise().semantics { heading() })

            SectionLabel("How it works", Modifier.padding(top = 22.dp).rise(60))
            Row(
                Modifier
                    .padding(top = 10.dp)
                    .fillMaxWidth()
                    .rise(100),
                horizontalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                StepCard(1, "Download", Modifier.weight(1f)) { StepDownloadArt() }
                StepCard(2, "Select", Modifier.weight(1f)) { StepSelectArt() }
                StepCard(3, "Verdict", Modifier.weight(1f)) { VerdictRing(VerdictKind.AUTHENTIC, size = 56.dp, glow = false) }
            }

            SectionLabel("Use the right receipt", Modifier.padding(top = 24.dp).rise(140))
            Row(
                Modifier
                    .padding(top = 10.dp)
                    .fillMaxWidth()
                    .rise(180),
                horizontalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                CompareCard(good = true, Modifier.weight(1f))
                CompareCard(good = false, Modifier.weight(1f))
            }

            SectionLabel("Reading the result", Modifier.padding(top = 24.dp).rise(220))
            Column(
                Modifier
                    .padding(top = 10.dp)
                    .fillMaxWidth()
                    .rise(260)
                    .glass(RoundedCornerShape(22.dp), flat = true)
                    .padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                LegendRow({ VerdictDot(VerdictKind.AUTHENTIC) }, "Looks authentic", "Nothing edited")
                LegendRow({ VerdictDot(VerdictKind.FORGED) }, "Likely forged", "Edits or a fake template")
                LegendRow({ VerdictDot(VerdictKind.INVALID) }, "Not a GCash receipt", "Screenshot or another image")
                LegendRow({ ToneChip("99%", Tone.BLUE) }, "% sure", "How confident the check is")
            }

            SectionLabel("Try a demo receipt", Modifier.padding(top = 24.dp).rise(300))
            Row(
                Modifier
                    .padding(top = 10.dp)
                    .fillMaxWidth()
                    .rise(340),
                horizontalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                DemoTile("Authentic", Icons.Rounded.Check, Fg.Green, Modifier.weight(1f)) { onSample(SamplePreset.AUTHENTIC) }
                DemoTile("Edited", Icons.Rounded.Edit, Fg.Amber, Modifier.weight(1f)) { onSample(SamplePreset.EDITED) }
                DemoTile("Generated", Icons.Rounded.AutoAwesome, Fg.Red, Modifier.weight(1f)) { onSample(SamplePreset.GENERATED) }
            }

            SectionLabel("Questions", Modifier.padding(top = 24.dp).rise(380))
            Column(
                Modifier
                    .padding(top = 10.dp)
                    .fillMaxWidth()
                    .rise(420)
                    .glass(RoundedCornerShape(22.dp), flat = true)
            ) {
                faqs.forEachIndexed { i, f ->
                    if (i > 0) Box(Modifier.fillMaxWidth().height(1.dp).background(Color.White.copy(alpha = 0.08f)))
                    val open = openFaq == i
                    val rot by animateFloatAsState(if (open) 180f else 0f, label = "chev")
                    Row(
                        Modifier
                            .fillMaxWidth()
                            .heightIn(min = 56.dp)
                            .tap({ openFaq = if (open) -1 else i }, RoundedCornerShape(0.dp))
                            .padding(horizontal = 16.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Text(f.q, style = FgType.BodyStrong, color = Fg.Text, modifier = Modifier.weight(1f).padding(vertical = 12.dp))
                        Icon(
                            ForgeGuardIcons.ChevronDown,
                            contentDescription = if (open) "Collapse" else "Expand",
                            tint = Fg.Muted,
                            modifier = Modifier.size(20.dp).rotate(rot)
                        )
                    }
                    AnimatedVisibility(open, enter = expandVertically() + fadeIn(), exit = shrinkVertically() + fadeOut()) {
                        Text(f.a, style = FgType.Small.copy(lineHeight = FgType.Body.lineHeight), color = Fg.Soft, modifier = Modifier.padding(start = 16.dp, end = 16.dp, bottom = 16.dp))
                    }
                }
            }

            FooterLinks(
                modifier = Modifier.padding(top = 16.dp),
                onTerms = { sheet = InfoSheet.TERMS },
                onPrivacy = { sheet = InfoSheet.PRIVACY },
                onAbout = { sheet = InfoSheet.ABOUT },
                onTutorial = onShowTutorial
            )
        }
    }

    val current = sheet
    if (current != null) {
        ModalBottomSheet(
            onDismissRequest = { sheet = null },
            sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
            containerColor = Fg.SheetBg,
            contentColor = Fg.Text
        ) {
            Column(
                Modifier
                    .fillMaxWidth()
                    .navigationBarsPadding()
                    .padding(start = 24.dp, end = 24.dp, bottom = 32.dp)
            ) {
                when (current) {
                    InfoSheet.TERMS -> SheetBody(
                        "Terms",
                        "ForgeGuard is a counter decision aid. It does not replace checking your official GCash balance before releasing items."
                    )
                    InfoSheet.PRIVACY -> SheetBody(
                        "Privacy (RA 10173)",
                        "In line with the Philippine Data Privacy Act of 2012, receipt images stay in temporary memory on your phone. They are never collected, uploaded or stored, and they are cleared when you tap Clear or close the app."
                    )
                    InfoSheet.ABOUT -> {
                        Text("About the study", style = FgType.Title.copy(fontSize = FgType.Brand.fontSize), color = Fg.Text)
                        Row(Modifier.padding(top = 16.dp).fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            StatTile("94.58%", "Original", Modifier.weight(1f))
                            StatTile("96.36%", "Messenger", Modifier.weight(1f))
                            StatTile("100.0%", "Rank score", Modifier.weight(1f))
                        }
                        Text(
                            "NDMC BSCS thesis: Receipt or Deceit. Built by Rogie P. Bacanto and Daniela S. Ungab using the winning SOP 5 Basic CNN model, running fully on the phone.",
                            style = FgType.Body,
                            color = Fg.Soft,
                            modifier = Modifier.padding(top = 16.dp)
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun SheetBody(title: String, body: String) {
    Text(title, style = FgType.Title.copy(fontSize = FgType.Brand.fontSize), color = Fg.Text)
    Text(body, style = FgType.Body, color = Fg.Soft, modifier = Modifier.padding(top = 12.dp))
}

@Composable
private fun StatTile(value: String, label: String, modifier: Modifier = Modifier) {
    Column(
        modifier
            .glass(RoundedCornerShape(16.dp), flat = true)
            .padding(12.dp)
    ) {
        Text(value, style = FgType.Brand.copy(fontSize = FgType.Lead.fontSize), color = Fg.GreenText)
        Text(label, style = FgType.Tiny, color = Fg.Muted, modifier = Modifier.padding(top = 2.dp))
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun FooterLinks(modifier: Modifier, onTerms: () -> Unit, onPrivacy: () -> Unit, onAbout: () -> Unit, onTutorial: () -> Unit) {
    FlowRow(modifier.fillMaxWidth(), horizontalArrangement = Arrangement.Center) {
        listOf("Terms" to onTerms, "Privacy" to onPrivacy, "About the study" to onAbout, "Replay tutorial" to onTutorial).forEach { (label, action) ->
            Box(
                Modifier
                    .heightIn(min = 48.dp)
                    .tap(action, CircleShape)
                    .padding(horizontal = 12.dp),
                contentAlignment = Alignment.Center
            ) { Text(label, style = FgType.Small, color = Fg.Muted) }
        }
    }
}

@Composable
private fun StepCard(n: Int, label: String, modifier: Modifier, art: @Composable () -> Unit) {
    Column(
        modifier
            .glass(RoundedCornerShape(20.dp))
            .padding(vertical = 12.dp, horizontal = 8.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Box(Modifier.height(84.dp).fillMaxWidth(), contentAlignment = Alignment.Center) { art() }
        Row(Modifier.padding(top = 8.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            Box(
                Modifier
                    .size(20.dp)
                    .clip(CircleShape)
                    .background(Fg.Blue.copy(alpha = 0.30f)),
                contentAlignment = Alignment.Center
            ) { Text("$n", style = FgType.Tiny.copy(fontWeight = FgType.Label.fontWeight), color = Fg.NavActive) }
            Text(label, style = FgType.Label, color = Fg.Text, maxLines = 1)
        }
    }
}

@Composable
private fun StepDownloadArt() {
    Box(Modifier.size(width = 68.dp, height = 80.dp)) {
        ReceiptArt(Modifier.align(Alignment.TopStart).size(width = 54.dp, height = 70.dp))
        Box(
            Modifier
                .align(Alignment.BottomEnd)
                .size(28.dp)
                .clip(CircleShape)
                .background(Fg.Blue),
            contentAlignment = Alignment.Center
        ) { Icon(Icons.Rounded.Download, null, tint = Color.White, modifier = Modifier.size(16.dp)) }
    }
}

@Composable
private fun StepSelectArt() {
    Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
        repeat(2) { r ->
            Row(horizontalArrangement = Arrangement.spacedBy(5.dp)) {
                repeat(2) { c ->
                    val sel = r == 0 && c == 1
                    Box(
                        Modifier
                            .size(width = 30.dp, height = 36.dp)
                            .clip(RoundedCornerShape(8.dp))
                            .background(if (sel) Fg.Blue.copy(alpha = 0.25f) else Color.White.copy(alpha = 0.08f))
                            .border(if (sel) 2.dp else 1.dp, if (sel) Fg.Bracket else Color.White.copy(alpha = 0.12f), RoundedCornerShape(8.dp)),
                        contentAlignment = Alignment.Center
                    ) {
                        if (sel) Icon(Icons.Rounded.Check, null, tint = Color.White, modifier = Modifier.size(14.dp))
                    }
                }
            }
        }
    }
}

@Composable
private fun CompareCard(good: Boolean, modifier: Modifier) {
    val tone = if (good) Tone.GREEN else Tone.RED
    val shape = RoundedCornerShape(22.dp)
    Column(
        modifier
            .clip(shape)
            .background(tone.accent.copy(alpha = 0.06f))
            .border(1.dp, tone.accent.copy(alpha = 0.30f), shape)
            .padding(12.dp)
    ) {
        Box(Modifier.fillMaxWidth().height(156.dp), contentAlignment = Alignment.Center) {
            if (good) {
                ReceiptArt(Modifier.size(width = 104.dp, height = 136.dp))
            } else {
                PhoneFrameArt()
            }
            Box(
                Modifier
                    .align(Alignment.TopEnd)
                    .size(28.dp)
                    .clip(CircleShape)
                    .background(tone.accent),
                contentAlignment = Alignment.Center
            ) {
                Icon(if (good) Icons.Rounded.Check else Icons.Rounded.Close, null, tint = Color(0xFF07111F), modifier = Modifier.size(18.dp))
            }
        }
        Text(if (good) "Saved receipt" else "Screenshot", style = FgType.BodyStrong, color = tone.text, modifier = Modifier.padding(top = 10.dp))
        Text(if (good) "Clean original" else "Has phone bars", style = FgType.Tiny, color = Fg.Muted)
    }
}

@Composable
private fun PhoneFrameArt() {
    Column(
        Modifier
            .size(width = 98.dp, height = 150.dp)
            .clip(RoundedCornerShape(16.dp))
            .background(Color(0xFF0B1222))
            .border(1.5.dp, Color.White.copy(alpha = 0.22f), RoundedCornerShape(16.dp))
            .padding(horizontal = 7.dp, vertical = 6.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Row(Modifier.fillMaxWidth().height(10.dp), verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(width = 16.dp, height = 4.dp).clip(CircleShape).background(Fg.RedText.copy(alpha = 0.8f)))
            Spacer(Modifier.weight(1f))
            repeat(3) { Box(Modifier.padding(start = 2.dp).size(width = 6.dp, height = 4.dp).clip(CircleShape).background(Fg.RedText.copy(alpha = 0.8f))) }
        }
        ReceiptArt(Modifier.padding(top = 6.dp).size(width = 74.dp, height = 104.dp))
        Spacer(Modifier.weight(1f))
        Box(Modifier.size(width = 30.dp, height = 3.dp).clip(CircleShape).background(Fg.RedText.copy(alpha = 0.8f)))
    }
}

@Composable
private fun LegendRow(lead: @Composable () -> Unit, title: String, sub: String) {
    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
        Box(Modifier.size(width = 56.dp, height = 40.dp), contentAlignment = Alignment.CenterStart) { lead() }
        Column(Modifier.weight(1f)) {
            Text(title, style = FgType.BodyStrong, color = Fg.Text)
            Text(sub, style = FgType.Tiny, color = Fg.Muted)
        }
    }
}

@Composable
private fun DemoTile(label: String, icon: ImageVector, tint: Color, modifier: Modifier, onClick: () -> Unit) {
    val shape = RoundedCornerShape(18.dp)
    Column(
        modifier
            .heightIn(min = 72.dp)
            .tap(onClick, shape)
            .glass(shape, flat = true)
            .padding(vertical = 12.dp, horizontal = 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(6.dp, Alignment.CenterVertically)
    ) {
        Icon(icon, null, tint = tint, modifier = Modifier.size(22.dp))
        Text(label, style = FgType.Label, color = Fg.Text, maxLines = 1, textAlign = TextAlign.Center)
    }
}
