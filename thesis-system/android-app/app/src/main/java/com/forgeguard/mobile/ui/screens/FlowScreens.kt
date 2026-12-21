package com.forgeguard.mobile.ui.screens

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.systemBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.outlined.Image
import androidx.compose.material.icons.rounded.Check
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.PriorityHigh
import androidx.compose.material.icons.rounded.Schedule
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.AnalyzedReceiptItem
import com.forgeguard.mobile.model.CompareOverlayTarget
import com.forgeguard.mobile.model.HistoryEntry
import com.forgeguard.mobile.model.LiveScanState
import com.forgeguard.mobile.model.ScanStageStatus
import com.forgeguard.mobile.ui.components.ForgeGuardIcons
import com.forgeguard.mobile.ui.components.SplitCurtainCompare
import com.forgeguard.mobile.ui.design.BrandHeader
import com.forgeguard.mobile.ui.design.Fg
import com.forgeguard.mobile.ui.design.FgType
import com.forgeguard.mobile.ui.design.GlowBackground
import com.forgeguard.mobile.ui.design.IconCircleButton
import com.forgeguard.mobile.ui.design.PrimaryButton
import com.forgeguard.mobile.ui.design.ReceiptRow
import com.forgeguard.mobile.ui.design.ScanStage
import com.forgeguard.mobile.ui.design.SectionLabel
import com.forgeguard.mobile.ui.design.TipCard
import com.forgeguard.mobile.ui.design.Tone
import com.forgeguard.mobile.ui.design.ToneChip
import com.forgeguard.mobile.ui.design.VerdictKind
import com.forgeguard.mobile.ui.design.VerdictRing
import com.forgeguard.mobile.ui.design.formatSure
import com.forgeguard.mobile.ui.design.glass
import com.forgeguard.mobile.ui.design.rise
import com.forgeguard.mobile.ui.design.tap
import com.forgeguard.mobile.ui.design.toKind
import com.forgeguard.mobile.ui.theme.rememberReducedMotion
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

fun AnalyzedReceiptItem.kind(): VerdictKind = verdict.toKind()

fun AnalyzedReceiptItem.chipText(): String {
    val k = kind()
    val c = classification
    return if (k == VerdictKind.INVALID || c == null) "Not GCash" else "${k.word} ${formatSure(c.confidence)}"
}

fun AnalyzedReceiptItem.sureText(): String {
    val c = classification
    return if (kind() == VerdictKind.INVALID || c == null) "Use the saved receipt" else "${formatSure(c.confidence)} sure"
}

private val timeFormat = SimpleDateFormat("h:mm a", Locale.US)
fun formatTime(millis: Long): String = timeFormat.format(Date(millis))

// ---------------------------------------------------------------- Home

@Composable
fun HomeScreen(
    recent: List<HistoryEntry>,
    errorMessage: String?,
    onSelectReceipts: () -> Unit,
    onOpenHelp: () -> Unit,
    onSeeAll: () -> Unit,
    onOpenEntry: (HistoryEntry) -> Unit,
    bottomPadding: Dp
) {
    GlowBackground(Tone.BLUE) {
        Column(
            Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .statusBarsPadding()
                .padding(horizontal = 20.dp)
                .padding(top = 16.dp, bottom = bottomPadding + 8.dp)
        ) {
            BrandHeader(Modifier.rise())
            Text(
                "Check a receipt",
                style = FgType.Display,
                color = Fg.Text,
                modifier = Modifier.padding(top = 22.dp).rise(80).semantics { heading() }
            )
            if (errorMessage != null) {
                TipCard(errorMessage, Modifier.padding(top = 12.dp))
            }
            ScanStage(
                modifier = Modifier
                    .padding(top = 16.dp)
                    .fillMaxWidth()
                    .height(220.dp)
                    .rise(140),
                caption = "1 to 10 photos",
                onClick = onSelectReceipts
            )
            PrimaryButton(
                "Select receipts",
                onSelectReceipts,
                Modifier.padding(top = 14.dp).rise(200),
                icon = Icons.Outlined.Image
            )
            TipCard(
                "Use the receipt saved with Download, not a screenshot.",
                Modifier.padding(top = 12.dp).rise(260),
                onClick = onOpenHelp
            )
            if (recent.isNotEmpty()) {
                Row(
                    Modifier
                        .fillMaxWidth()
                        .padding(top = 12.dp)
                        .rise(320),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    SectionLabel("Recent", Modifier.weight(1f))
                    Box(
                        Modifier
                            .heightIn(min = 48.dp)
                            .tap(onSeeAll, CircleShape)
                            .padding(start = 16.dp, end = 4.dp),
                        contentAlignment = Alignment.Center
                    ) { Text("See all", style = FgType.Label, color = Fg.BlueText) }
                }
                Column(Modifier.rise(360), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    recent.take(2).forEach { entry ->
                        ReceiptRow(
                            name = entry.item.displayName,
                            kind = entry.item.kind(),
                            chip = entry.item.kind().word,
                            sub = formatTime(entry.checkedAtMillis),
                            onClick = { onOpenEntry(entry) }
                        )
                    }
                }
            }
        }
    }
}

// ---------------------------------------------------------------- Checking

@Composable
fun CheckingScreen(scan: LiveScanState?, progressCurrent: Int, progressTotal: Int) {
    val reduced = rememberReducedMotion()
    val total = (scan?.totalCount ?: progressTotal).coerceAtLeast(1)
    val current = (scan?.currentIndex ?: progressCurrent).coerceIn(1, total)
    val stagesDone = scan?.stages?.count { it.status == ScanStageStatus.DONE || it.status == ScanStageStatus.FAILED } ?: 0
    val stageCount = scan?.stages?.size?.coerceAtLeast(1) ?: 3
    val fraction = ((current - 1) + stagesDone / stageCount.toFloat()) / total
    val shown by animateFloatAsState(fraction.coerceIn(0.04f, 1f), tween(if (reduced) 0 else 400), label = "progress")
    val bitmap = remember(scan?.activeBitmap) {
        scan?.activeBitmap?.takeIf { !it.isRecycled }?.asImageBitmap()
    }
    GlowBackground(Tone.BLUE) {
        Column(
            Modifier
                .fillMaxSize()
                .systemBarsPadding()
                .padding(horizontal = 20.dp, vertical = 20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(Modifier.weight(1f))
            ScanStage(
                modifier = Modifier
                    .width(250.dp)
                    .height(300.dp),
                bitmap = bitmap,
                receiptWidth = 136.dp,
                fast = true
            )
            Text(
                "Checking",
                style = FgType.Display.copy(fontSize = FgType.Title.fontSize),
                color = Fg.Text,
                modifier = Modifier.padding(top = 30.dp).semantics { heading() }
            )
            Text(
                if (total > 1) "Receipt $current of $total" else (scan?.activeFileName ?: "Your receipt"),
                style = FgType.BodyLg,
                color = Fg.Soft,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(top = 8.dp)
            )
            Box(
                Modifier
                    .padding(top = 20.dp)
                    .width(250.dp)
                    .height(8.dp)
                    .clip(CircleShape)
                    .background(Color.White.copy(alpha = 0.10f))
            ) {
                Box(
                    Modifier
                        .fillMaxHeight()
                        .fillMaxWidth(shown)
                        .clip(CircleShape)
                        .background(Brush.horizontalGradient(listOf(Fg.BlueBright, Color(0xFF7FA6FF))))
                )
            }
            Column(
                Modifier
                    .padding(top = 18.dp)
                    .width(250.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                (scan?.stages ?: LiveScanState.defaultStages()).forEach { stage ->
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        Box(Modifier.size(20.dp), contentAlignment = Alignment.Center) {
                            when (stage.status) {
                                ScanStageStatus.DONE -> Icon(Icons.Rounded.Check, null, tint = Fg.Green, modifier = Modifier.size(18.dp))
                                ScanStageStatus.FAILED -> Icon(Icons.Rounded.PriorityHigh, null, tint = Fg.Amber, modifier = Modifier.size(18.dp))
                                ScanStageStatus.ACTIVE -> if (reduced) {
                                    Box(Modifier.size(10.dp).clip(CircleShape).background(Fg.BlueText))
                                } else {
                                    CircularProgressIndicator(Modifier.size(16.dp), color = Fg.BlueText, strokeWidth = 2.dp, trackColor = Color.White.copy(alpha = 0.12f))
                                }
                                ScanStageStatus.PENDING -> Box(Modifier.size(8.dp).clip(CircleShape).background(Color.White.copy(alpha = 0.22f)))
                            }
                        }
                        Text(
                            stage.label,
                            style = FgType.Small,
                            color = if (stage.status == ScanStageStatus.PENDING) Fg.Muted else Fg.Text
                        )
                    }
                }
            }
            Spacer(Modifier.weight(1f))
            TipCard("Downloaded receipts give the most reliable check.")
        }
    }
}

// ---------------------------------------------------------------- Results (batch)

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun ResultsScreen(
    items: List<AnalyzedReceiptItem>,
    onClose: () -> Unit,
    onOpen: (AnalyzedReceiptItem) -> Unit,
    onCheckMore: () -> Unit
) {
    val authentic = items.count { it.kind() == VerdictKind.AUTHENTIC }
    val forged = items.count { it.kind() == VerdictKind.FORGED }
    val invalid = items.count { it.kind() == VerdictKind.INVALID }
    GlowBackground(Tone.BLUE) {
        LazyColumn(
            Modifier.fillMaxSize(),
            contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 16.dp, bottom = 32.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            item {
                Column(Modifier.statusBarsPadding()) {
                    IconCircleButton(Icons.Rounded.Close, "Close results", onClose)
                    Text(
                        "Results",
                        style = FgType.Display,
                        color = Fg.Text,
                        modifier = Modifier.padding(top = 14.dp).semantics { heading() }
                    )
                    FlowRow(
                        Modifier.padding(top = 12.dp),
                        horizontalArrangement = Arrangement.spacedBy(8.dp),
                        verticalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        if (authentic > 0) ToneChip("$authentic authentic", Tone.GREEN, icon = Icons.Rounded.Check)
                        if (forged > 0) ToneChip("$forged forged", Tone.RED, icon = Icons.Rounded.Close)
                        if (invalid > 0) ToneChip("$invalid not GCash", Tone.AMBER, icon = Icons.Rounded.PriorityHigh)
                    }
                    Row(
                        Modifier
                            .padding(top = 14.dp, bottom = 10.dp)
                            .fillMaxWidth()
                            .height(10.dp),
                        horizontalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        listOf(authentic to Fg.Green, forged to Fg.Red, invalid to Fg.Amber).forEach { (n, c) ->
                            if (n > 0) Box(Modifier.weight(n.toFloat()).fillMaxHeight().clip(CircleShape).background(c))
                        }
                    }
                }
            }
            itemsIndexed(items, key = { _, it -> it.id }) { index, item ->
                ReceiptRow(
                    name = item.displayName,
                    kind = item.kind(),
                    chip = item.kind().word,
                    sub = item.sureText(),
                    onClick = { onOpen(item) },
                    modifier = Modifier.rise(120 + index * 60)
                )
            }
            item {
                PrimaryButton("Check more", onCheckMore, Modifier.padding(top = 16.dp).navigationBarsPadding(), icon = Icons.Outlined.Image)
            }
        }
    }
}

// ---------------------------------------------------------------- Result detail

private data class VerdictCopy(val title: String, val lead: String, val note: String)

private fun copyFor(kind: VerdictKind) = when (kind) {
    VerdictKind.AUTHENTIC -> VerdictCopy("Looks authentic", "Nothing edited.", "Still confirm the balance in GCash.")
    VerdictKind.FORGED -> VerdictCopy("Likely forged", "Hold the items.", "Confirm the balance in GCash first.")
    VerdictKind.INVALID -> VerdictCopy("Not a GCash receipt", "Use the saved receipt.", "In GCash, tap Download, then try again.")
}

@Composable
fun ResultDetailScreen(
    item: AnalyzedReceiptItem,
    onBack: () -> Unit,
    backIsClose: Boolean,
    onCheckAnother: () -> Unit
) {
    val kind = item.kind()
    val reason = item.classification?.reason
    val copy = copyFor(kind).let {
        // A forged verdict says which part looks edited, then what to do
        if (kind == VerdictKind.FORGED && reason != null) it.copy(lead = "$reason.", note = "Hold the items and check GCash.") else it
    }
    var showDetails by rememberSaveable(item.id) { mutableStateOf(false) }
    var target by remember { mutableStateOf(CompareOverlayTarget.HIGHLIGHTS) }
    GlowBackground(kind.tone, secondary = Fg.Blue) {
      BoxWithConstraints(Modifier.fillMaxSize()) {
        val minH = maxHeight
        Column(
            Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
        ) {
        Column(
            Modifier
                .fillMaxWidth()
                .heightIn(min = minH)
                .systemBarsPadding()
                .padding(horizontal = 20.dp)
                .padding(top = 16.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.SpaceBetween
        ) {
            IconCircleButton(
                if (backIsClose) Icons.Rounded.Close else Icons.AutoMirrored.Rounded.ArrowBack,
                if (backIsClose) "Close result" else "Back to results",
                onBack
            )
            Column(
                Modifier
                    .fillMaxWidth()
                    .padding(top = 8.dp, bottom = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                VerdictRing(kind)
                Text(
                    copy.title,
                    style = FgType.Verdict,
                    color = Fg.Text,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(top = 30.dp).rise(450).semantics { heading() }
                )
                Text(copy.lead, style = FgType.Lead, color = Fg.Text, textAlign = TextAlign.Center, modifier = Modifier.padding(top = 10.dp).rise(550))
                Text(copy.note, style = FgType.Body, color = Fg.Muted, textAlign = TextAlign.Center, modifier = Modifier.padding(top = 4.dp).rise(620))
                val c = item.classification
                if (c != null && kind != VerdictKind.INVALID) {
                    ToneChip("${formatSure(c.confidence)} sure", kind.tone, Modifier.padding(top = 20.dp).rise(700))
                }
            }

            Column(Modifier.fillMaxWidth()) {
            val shape = RoundedCornerShape(20.dp)
            Column(
                Modifier
                    .padding(top = 28.dp)
                    .fillMaxWidth()
                    .rise(800)
                    .glass(shape, flat = true)
            ) {
                Row(
                    Modifier
                        .fillMaxWidth()
                        .heightIn(min = 64.dp)
                        .tap({ showDetails = !showDetails }, shape)
                        .semantics { }
                        .padding(horizontal = 14.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    Box(
                        Modifier
                            .size(40.dp)
                            .clip(RoundedCornerShape(12.dp))
                            .background(Color.White.copy(alpha = 0.07f)),
                        contentAlignment = Alignment.Center
                    ) { Icon(ForgeGuardIcons.ReceiptScan, null, tint = Fg.Muted, modifier = Modifier.size(20.dp)) }
                    Text(item.displayName, style = FgType.BodyStrong, color = Fg.Text, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))
                    Text("Details", style = FgType.Small, color = Fg.Muted)
                    Icon(
                        ForgeGuardIcons.ChevronDown,
                        contentDescription = if (showDetails) "Hide details" else "Show details",
                        tint = Fg.Muted,
                        modifier = Modifier.size(18.dp).rotate(if (showDetails) 180f else 0f)
                    )
                }
                AnimatedVisibility(showDetails, enter = expandVertically() + fadeIn(), exit = shrinkVertically() + fadeOut()) {
                    DetailsBody(item, target) { target = it }
                }
            }
            PrimaryButton("Check another", onCheckAnother, Modifier.padding(top = 16.dp), icon = Icons.Outlined.Image)
            }
        }
        }
      }
    }
}

@Composable
private fun DetailsBody(item: AnalyzedReceiptItem, target: CompareOverlayTarget, onTarget: (CompareOverlayTarget) -> Unit) {
    Column(Modifier.padding(start = 14.dp, end = 14.dp, bottom = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        val c = item.classification
        val original = item.originalBitmap?.takeIf { !it.isRecycled }
        val overlay = (if (target == CompareOverlayTarget.HIGHLIGHTS) item.heatmapBitmap else item.elaBitmap)?.takeIf { !it.isRecycled }
        if (c != null && original != null) {
            Text("Drag to compare the original with the scan.", style = FgType.Small, color = Fg.Muted)
            SplitCurtainCompare(
                originalBitmap = original,
                overlayBitmap = overlay,
                overlayTarget = target,
                isForged = item.kind() == VerdictKind.FORGED,
                onToggleTarget = onTarget
            )
        } else if (c != null) {
            Text("Scan images are cleared after a new check.", style = FgType.Small, color = Fg.Muted)
        }
        if (item.kind() == VerdictKind.INVALID) {
            Text(item.validation.reason, style = FgType.Small, color = Fg.Soft)
        }
        if (c != null) {
            InfoLine("Model", "Basic CNN, on device")
            InfoLine("Check time", "${c.latencyMs.toInt()} ms")
        }
        InfoLine("Image size", "${item.width} × ${item.height}")
    }
}

@Composable
private fun InfoLine(label: String, value: String) {
    Row(Modifier.fillMaxWidth()) {
        Text(label, style = FgType.Small, color = Fg.Muted, modifier = Modifier.weight(1f))
        Text(value, style = FgType.Small, color = Fg.Text)
    }
}

// ---------------------------------------------------------------- History

private enum class HistoryFilter(val label: String) { ALL("All"), AUTHENTIC("Authentic"), FORGED("Forged") }

@Composable
fun HistoryScreen(
    entries: List<HistoryEntry>,
    onClear: () -> Unit,
    onOpen: (HistoryEntry) -> Unit,
    onCheck: () -> Unit,
    bottomPadding: Dp
) {
    var filter by rememberSaveable { mutableStateOf(HistoryFilter.ALL) }
    val shown = entries.filter {
        when (filter) {
            HistoryFilter.ALL -> true
            HistoryFilter.AUTHENTIC -> it.item.kind() == VerdictKind.AUTHENTIC
            HistoryFilter.FORGED -> it.item.kind() == VerdictKind.FORGED
        }
    }
    GlowBackground(Tone.VIOLET, secondary = Fg.Blue) {
        LazyColumn(
            Modifier.fillMaxSize(),
            contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 16.dp, bottom = bottomPadding + 8.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            item {
                Column(Modifier.statusBarsPadding()) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("History", style = FgType.Display, color = Fg.Text, modifier = Modifier.weight(1f).semantics { heading() })
                        if (entries.isNotEmpty()) {
                            Box(
                                Modifier
                                    .heightIn(min = 48.dp)
                                    .tap(onClear, CircleShape)
                                    .padding(horizontal = 14.dp),
                                contentAlignment = Alignment.Center
                            ) { Text("Clear", style = FgType.BodyStrong, color = Fg.RedText) }
                        }
                    }
                    Row(Modifier.padding(top = 4.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        Icon(ForgeGuardIcons.Lock, null, tint = Fg.Muted, modifier = Modifier.size(14.dp))
                        Text("Cleared when you close the app", style = FgType.Small, color = Fg.Muted)
                    }
                    if (entries.isNotEmpty()) {
                        Row(
                            Modifier
                                .padding(top = 16.dp, bottom = 8.dp)
                                .fillMaxWidth()
                                .glass(RoundedCornerShape(26.dp), flat = true)
                                .padding(4.dp),
                            horizontalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            HistoryFilter.entries.forEach { f ->
                                val sel = f == filter
                                Box(
                                    Modifier
                                        .weight(1f)
                                        .heightIn(min = 44.dp)
                                        .tap({ filter = f }, RoundedCornerShape(22.dp), Role.Tab)
                                        .background(if (sel) Fg.Blue.copy(alpha = 0.30f) else Color.Transparent),
                                    contentAlignment = Alignment.Center
                                ) { Text(f.label, style = FgType.Label.copy(fontSize = FgType.Body.fontSize), color = if (sel) Fg.NavActive else Fg.Muted) }
                            }
                        }
                    }
                }
            }
            if (entries.isEmpty()) {
                item { EmptyHistory(onCheck) }
            } else {
                itemsIndexed(shown, key = { _, e -> e.item.id }) { index, e ->
                    ReceiptRow(
                        name = e.item.displayName,
                        kind = e.item.kind(),
                        chip = e.item.kind().word,
                        sub = if (e.item.kind() == VerdictKind.INVALID) formatTime(e.checkedAtMillis) else "${formatTime(e.checkedAtMillis)}  \u00B7  ${e.item.sureText()}",
                        onClick = { onOpen(e) },
                        modifier = Modifier.rise(60 + index * 50)
                    )
                }
            }
        }
    }
}

@Composable
private fun EmptyHistory(onCheck: () -> Unit) {
    Column(
        Modifier
            .fillMaxWidth()
            .padding(top = 72.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Box(
            Modifier
                .size(96.dp)
                .glass(CircleShape),
            contentAlignment = Alignment.Center
        ) { Icon(Icons.Rounded.Schedule, null, tint = Fg.BlueText, modifier = Modifier.size(40.dp)) }
        Text("No checks yet", style = FgType.H2, color = Fg.Text, modifier = Modifier.padding(top = 20.dp))
        Text("Receipts you check show up here.", style = FgType.Body, color = Fg.Muted, modifier = Modifier.padding(top = 6.dp))
        PrimaryButton("Check a receipt", onCheck, Modifier.padding(top = 24.dp), icon = Icons.Outlined.Image)
    }
}
