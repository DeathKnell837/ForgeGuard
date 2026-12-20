package com.forgeguard.mobile.ui.screens

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.HelpOutline
import androidx.compose.material.icons.rounded.ExpandLess
import androidx.compose.material.icons.rounded.ExpandMore
import androidx.compose.material.icons.rounded.Gavel
import androidx.compose.material.icons.rounded.PrivacyTip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.ui.components.DarkChipPill
import com.forgeguard.mobile.ui.components.ForgeGuardLogoMark
import com.forgeguard.mobile.ui.components.MetricChip
import com.forgeguard.mobile.ui.components.SectionHeader
import com.forgeguard.mobile.ui.components.StepBadge
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette

private data class FaqItem(val question: String, val answer: String)

private val faqItems = listOf(
    FaqItem(
        question = "Why are phone screenshots not accepted?",
        answer = "Screenshots add phone status bars, screen borders, and resizing changes that look very different from an official saved receipt. Always tap the Download button inside GCash for the most reliable check."
    ),
    FaqItem(
        question = "Can I trust a green result without checking my GCash balance?",
        answer = "No. Always verify that the money actually arrived in your GCash app or official SMS confirmation before releasing goods or completing a service."
    ),
    FaqItem(
        question = "What do Edit Scan and Highlights mean?",
        answer = "Edit Scan looks for tiny differences in image quality where text or numbers may have been pasted or altered. Highlights colors those unusual areas in red and yellow so they are easier to spot."
    ),
    FaqItem(
        question = "Does this app work if the receipt was sent on Messenger?",
        answer = "Yes. The checker was specifically tested on receipts resized and compressed by Facebook Messenger and achieved 96.36% accuracy across five test rounds."
    ),
    FaqItem(
        question = "Are my receipts uploaded to the internet or saved?",
        answer = "No. ForgeGuard runs 100% offline with zero internet access and zero database. Your receipt stays in temporary phone memory only while you look at the result."
    ),
    FaqItem(
        question = "Why is only one AI model included in this app?",
        answer = "Our thesis tested three models (Basic CNN, MobileNetV2, and ResNet50). Basic CNN scored highest overall (100.0% composite score) for accuracy, speed, and memory, so only the winning model is packed inside this app."
    )
)

@Composable
fun GuideLegalScreen(modifier: Modifier = Modifier) {
    LazyColumn(
        modifier = modifier
            .fillMaxSize()
            .background(ForgeGuardPalette.MistBackground),
        contentPadding = PaddingValues(bottom = 28.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        // Executive Navy Gradient Header
        item(key = "overview_hero") {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(
                        Brush.verticalGradient(
                            colors = listOf(
                                ForgeGuardPalette.NavyTop,
                                ForgeGuardPalette.NavyBottom
                            )
                        )
                    )
                    .padding(horizontal = 20.dp, vertical = 24.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    ForgeGuardLogoMark(size = 48.dp)
                    Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
                        Text(
                            text = "Help & Privacy",
                            style = MaterialTheme.typography.headlineSmall,
                            color = ForgeGuardPalette.TextOnDark
                        )
                        Text(
                            text = "Simple guide, FAQ & privacy promise",
                            style = MaterialTheme.typography.bodySmall,
                            color = ForgeGuardPalette.TextOnDarkMuted
                        )
                    }
                }
                Text(
                    text = "ForgeGuard helps merchants quickly spot possible edits or fake templates in downloaded GCash receipts -- completely offline on your phone.",
                    style = MaterialTheme.typography.bodyMedium,
                    color = ForgeGuardPalette.TextOnDarkMuted
                )
                DarkChipPill(text = "Works Offline  |  Zero Image Storage")
            }
        }

        // Step-by-step plain-English guide
        item(key = "how_to_use") {
            Surface(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp),
                color = ForgeGuardPalette.SurfaceCard,
                border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                shape = RoundedCornerShape(20.dp)
            ) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    SectionHeader(
                        title = "How to download a receipt from GCash",
                        subtitle = "Three quick steps before checking"
                    )
                    HowToStep(
                        number = "1",
                        title = "Finish the payment in GCash",
                        description = "Open the official confirmation receipt inside the GCash app."
                    )
                    HowToStep(
                        number = "2",
                        title = "Tap the Download button",
                        description = "Save the clean vertical receipt image straight to your gallery."
                    )
                    HowToStep(
                        number = "3",
                        title = "Select it in Check Receipt",
                        description = "Pick 1 to 10 receipts to see a clear Authentic or Likely Forged answer."
                    )
                }
            }
        }

        // Plain-English FAQ Accordion
        item(key = "faq_section") {
            Surface(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp),
                color = ForgeGuardPalette.SurfaceCard,
                border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                shape = RoundedCornerShape(20.dp)
            ) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = Icons.AutoMirrored.Rounded.HelpOutline,
                            contentDescription = null,
                            tint = ForgeGuardPalette.Cobalt,
                            modifier = Modifier.size(20.dp)
                        )
                        Text(
                            text = "Common Questions",
                            style = MaterialTheme.typography.titleMedium,
                            color = ForgeGuardPalette.TextPrimary
                        )
                    }

                    faqItems.forEachIndexed { index, faq ->
                        var expanded by remember(index) { mutableStateOf(index == 0) }
                        if (index > 0) {
                            HorizontalDivider(color = ForgeGuardPalette.CardBorder)
                        }
                        Column(modifier = Modifier.fillMaxWidth()) {
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .heightIn(min = 48.dp)
                                    .clickable { expanded = !expanded }
                                    .padding(vertical = 8.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(8.dp)
                            ) {
                                Text(
                                    text = faq.question,
                                    style = MaterialTheme.typography.titleSmall,
                                    color = ForgeGuardPalette.TextPrimary,
                                    modifier = Modifier.weight(1f)
                                )
                                Icon(
                                    imageVector = if (expanded) Icons.Rounded.ExpandLess else Icons.Rounded.ExpandMore,
                                    contentDescription = if (expanded) "Collapse answer" else "Expand answer",
                                    tint = ForgeGuardPalette.TextMuted,
                                    modifier = Modifier.size(20.dp)
                                )
                            }
                            AnimatedVisibility(
                                visible = expanded,
                                enter = expandVertically() + fadeIn(),
                                exit = shrinkVertically() + fadeOut()
                            ) {
                                Text(
                                    text = faq.answer,
                                    style = MaterialTheme.typography.bodySmall,
                                    color = ForgeGuardPalette.TextSecondary,
                                    modifier = Modifier.padding(bottom = 10.dp)
                                )
                            }
                        }
                    }
                }
            }
        }

        // Concise Research Benchmark Summary (winning SOP 5 Basic CNN)
        item(key = "research_summary") {
            Surface(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp),
                color = ForgeGuardPalette.SurfaceCard,
                border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                shape = RoundedCornerShape(20.dp)
            ) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    SectionHeader(
                        title = "About This Study",
                        subtitle = "NDMC BSCS Thesis: Receipt or Deceit (Basic CNN Winner)"
                    )
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        MetricChip(
                            label = "Original",
                            value = "94.58%",
                            accentColor = ForgeGuardPalette.Cobalt,
                            modifier = Modifier.weight(1f)
                        )
                        MetricChip(
                            label = "Messenger",
                            value = "96.36%",
                            accentColor = ForgeGuardPalette.AuthenticEmerald,
                            modifier = Modifier.weight(1f)
                        )
                        MetricChip(
                            label = "Rank Score",
                            value = "100.0%",
                            accentColor = ForgeGuardPalette.DeepNavy,
                            modifier = Modifier.weight(1f)
                        )
                    }
                    Text(
                        text = "Built by Rogie P. Bacanto and Daniela S. Ungab, Notre Dame of Midsayap College (NDMC). Uses the winning SOP 5 Basic CNN model with zero cloud servers.",
                        style = MaterialTheme.typography.bodySmall,
                        color = ForgeGuardPalette.TextSecondary
                    )
                }
            }
        }

        // Terms & Conditions / User Agreement
        item(key = "terms") {
            Surface(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp),
                color = ForgeGuardPalette.SurfaceCard,
                border = BorderStroke(1.dp, ForgeGuardPalette.CardBorder),
                shape = RoundedCornerShape(20.dp)
            ) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Gavel,
                            contentDescription = null,
                            tint = ForgeGuardPalette.DeepNavy,
                            modifier = Modifier.size(20.dp)
                        )
                        Text(
                            text = "Terms & Conditions",
                            style = MaterialTheme.typography.titleMedium,
                            color = ForgeGuardPalette.TextPrimary
                        )
                    }
                    Text(
                        text = "ForgeGuard is a helper screening tool created for academic research. It is not connected to GCash and does not verify account balances or transaction IDs.",
                        style = MaterialTheme.typography.bodySmall,
                        color = ForgeGuardPalette.TextSecondary
                    )
                    Text(
                        text = "Results are estimates based on visual patterns and should never be used as sole legal proof. Always confirm payments inside your official GCash app.",
                        style = MaterialTheme.typography.bodySmall,
                        color = ForgeGuardPalette.TextSecondary
                    )
                }
            }
        }

        // RA 10173 Data Privacy Notice
        item(key = "privacy") {
            Surface(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 16.dp),
                color = ForgeGuardPalette.SurfaceCard,
                border = BorderStroke(1.dp, ForgeGuardPalette.CobaltBorder),
                shape = RoundedCornerShape(20.dp)
            ) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.PrivacyTip,
                            contentDescription = null,
                            tint = ForgeGuardPalette.Cobalt,
                            modifier = Modifier.size(20.dp)
                        )
                        Text(
                            text = "Data Privacy Notice (RA 10173)",
                            style = MaterialTheme.typography.titleMedium,
                            color = ForgeGuardPalette.DeepNavy
                        )
                    }
                    Text(
                        text = "Your privacy is protected under the Philippine Data Privacy Act of 2012:",
                        style = MaterialTheme.typography.bodySmall.copy(fontWeight = FontWeight.SemiBold),
                        color = ForgeGuardPalette.TextPrimary
                    )
                    PrivacyBullet("No storage in this app: Images stay in temporary memory while you check them and are cleared when you close the app. Zero database, zero internet.")
                    PrivacyBullet("Research dataset retention: Separate study receipts contributed outside this app are kept securely for up to one (1) year after thesis acceptance, then permanently deleted.")
                    PrivacyBullet("Right to withdraw: Contributors may request access, correction, or removal of their research samples anytime via NDMC CITE.")
                }
            }
        }
    }
}

@Composable
private fun HowToStep(
    number: String,
    title: String,
    description: String
) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        verticalAlignment = Alignment.Top,
        horizontalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        StepBadge(number = number)
        Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
            Text(
                text = title,
                style = MaterialTheme.typography.titleSmall,
                color = ForgeGuardPalette.TextPrimary
            )
            Text(
                text = description,
                style = MaterialTheme.typography.bodySmall,
                color = ForgeGuardPalette.TextSecondary
            )
        }
    }
}

@Composable
private fun PrivacyBullet(text: String) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        verticalAlignment = Alignment.Top,
        horizontalArrangement = Arrangement.spacedBy(8.dp)
    ) {
        Text(
            text = "-",
            style = MaterialTheme.typography.bodySmall.copy(fontWeight = FontWeight.Bold),
            color = ForgeGuardPalette.Cobalt
        )
        Text(
            text = text,
            style = MaterialTheme.typography.bodySmall,
            color = ForgeGuardPalette.TextSecondary
        )
    }
}
