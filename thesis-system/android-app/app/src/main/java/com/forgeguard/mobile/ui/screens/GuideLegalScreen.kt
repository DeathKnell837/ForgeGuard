package com.forgeguard.mobile.ui.screens

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.EnterTransition
import androidx.compose.animation.ExitTransition
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.ui.components.ForgeGuardIcons
import com.forgeguard.mobile.ui.components.ForgeGuardLogoTile
import com.forgeguard.mobile.ui.components.MetricChip
import com.forgeguard.mobile.ui.components.OfflineStatusChip
import com.forgeguard.mobile.ui.components.SectionHeader
import com.forgeguard.mobile.ui.components.StepBadge
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import com.forgeguard.mobile.ui.theme.ForgeGuardTokens
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.SpaceGroteskFontFamily
import com.forgeguard.mobile.ui.theme.rememberReducedMotion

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
fun GuideLegalScreen(
    modifier: Modifier = Modifier,
    contentBottomPadding: Dp = ForgeGuardTokens.BottomNavHeight
) {
    val reducedMotion = rememberReducedMotion()

    Box(
        modifier = modifier
            .fillMaxSize()
            .drawAtmosphericBackground()
    ) {
        LazyColumn(
            modifier = Modifier
                .fillMaxSize()
                .statusBarsPadding(),
            contentPadding = PaddingValues(
                start = ForgeGuardTokens.ScreenHorizontalPadding,
                end = ForgeGuardTokens.ScreenHorizontalPadding,
                top = 18.dp,
                bottom = contentBottomPadding + 20.dp
            ),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            item(key = "guide_header") {
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(bottom = 4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    ForgeGuardLogoTile(size = 44.dp)
                    Column(
                        modifier = Modifier.weight(1f),
                        verticalArrangement = Arrangement.spacedBy(1.dp)
                    ) {
                        Text(
                            text = "Help and privacy",
                            style = TextStyle(
                                fontFamily = SpaceGroteskFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 22.sp,
                                lineHeight = 26.sp,
                                letterSpacing = (-0.2).sp
                            ),
                            color = ForgeGuardPalette.TextPrimary,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
                        Text(
                            text = "Guide, FAQ and privacy",
                            style = TextStyle(
                                fontFamily = InterFontFamily,
                                fontWeight = FontWeight.Normal,
                                fontSize = 13.sp,
                                lineHeight = 16.sp
                            ),
                            color = ForgeGuardPalette.TextMuted,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis
                        )
                    }
                    OfflineStatusChip()
                }
            }

            item(key = "how_to_use") {
                InfoCard {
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
                        title = "Select it in Check receipt",
                        description = "Pick 1 to 10 receipts to see a clear Authentic or Likely Forged answer."
                    )

                    Surface(
                        modifier = Modifier.fillMaxWidth(),
                        color = ForgeGuardPalette.CardSubtle,
                        border = BorderStroke(1.dp, ForgeGuardPalette.NavBorder),
                        shape = RoundedCornerShape(14.dp)
                    ) {
                        Row(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(horizontal = 12.dp, vertical = 11.dp),
                            horizontalArrangement = Arrangement.spacedBy(12.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            RuleStripItem(
                                icon = ForgeGuardIcons.CheckCircle,
                                tint = ForgeGuardPalette.SuccessGreen,
                                label = "Downloaded GCash",
                                modifier = Modifier.weight(1f)
                            )
                            RuleStripItem(
                                icon = ForgeGuardIcons.BlockCircle,
                                tint = ForgeGuardPalette.DangerRed,
                                label = "No screenshots",
                                modifier = Modifier.weight(1f)
                            )
                        }
                    }
                }
            }

            item(key = "faq_section") {
                InfoCard(verticalSpacing = 6.dp) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp),
                        modifier = Modifier.padding(bottom = 4.dp)
                    ) {
                        Icon(
                            imageVector = ForgeGuardIcons.HelpCircle,
                            contentDescription = null,
                            tint = ForgeGuardPalette.UploadIconTint,
                            modifier = Modifier.size(20.dp)
                        )
                        Text(
                            text = "Common questions",
                            style = TextStyle(
                                fontFamily = SpaceGroteskFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 18.sp,
                                lineHeight = 23.sp
                            ),
                            color = ForgeGuardPalette.TextPrimary
                        )
                    }

                    faqItems.forEachIndexed { index, faq ->
                        var expanded by remember(index) { mutableStateOf(index == 0) }
                        val rotation by animateFloatAsState(
                            targetValue = if (expanded) 180f else 0f,
                            animationSpec = tween(
                                durationMillis = if (reducedMotion) 0 else 220,
                                easing = FastOutSlowInEasing
                            ),
                            label = "faqChevronRotation"
                        )

                        if (index > 0) {
                            HorizontalDivider(color = ForgeGuardPalette.NavBorder)
                        }

                        Column(modifier = Modifier.fillMaxWidth()) {
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .heightIn(min = ForgeGuardTokens.MinTapTarget)
                                    .clip(RoundedCornerShape(10.dp))
                                    .clickable { expanded = !expanded }
                                    .padding(vertical = 10.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(10.dp)
                            ) {
                                Text(
                                    text = faq.question,
                                    style = TextStyle(
                                        fontFamily = InterFontFamily,
                                        fontWeight = FontWeight.SemiBold,
                                        fontSize = 14.sp,
                                        lineHeight = 20.sp
                                    ),
                                    color = ForgeGuardPalette.TextPrimary,
                                    modifier = Modifier.weight(1f)
                                )
                                Icon(
                                    imageVector = ForgeGuardIcons.ChevronDown,
                                    contentDescription = if (expanded) "Collapse answer" else "Expand answer",
                                    tint = ForgeGuardPalette.TextMuted,
                                    modifier = Modifier
                                        .size(20.dp)
                                        .graphicsLayer { rotationZ = rotation }
                                )
                            }

                            AnimatedVisibility(
                                visible = expanded,
                                enter = if (reducedMotion) {
                                    EnterTransition.None
                                } else {
                                    expandVertically(tween(220, easing = FastOutSlowInEasing)) +
                                        fadeIn(tween(180))
                                },
                                exit = if (reducedMotion) {
                                    ExitTransition.None
                                } else {
                                    shrinkVertically(tween(200, easing = FastOutSlowInEasing)) +
                                        fadeOut(tween(150))
                                }
                            ) {
                                Text(
                                    text = faq.answer,
                                    style = TextStyle(
                                        fontFamily = InterFontFamily,
                                        fontWeight = FontWeight.Normal,
                                        fontSize = 13.sp,
                                        lineHeight = 20.sp
                                    ),
                                    color = ForgeGuardPalette.TextMuted,
                                    modifier = Modifier.padding(bottom = 12.dp)
                                )
                            }
                        }
                    }
                }
            }

            item(key = "research_summary") {
                InfoCard {
                    SectionHeader(
                        title = "About this study",
                        subtitle = "NDMC BSCS thesis: Receipt or Deceit (Basic CNN winner)"
                    )
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        MetricChip(
                            label = "Original",
                            value = "94.58%",
                            accentColor = ForgeGuardPalette.UploadIconTint,
                            modifier = Modifier.weight(1f)
                        )
                        MetricChip(
                            label = "Messenger",
                            value = "96.36%",
                            accentColor = ForgeGuardPalette.SuccessGreen,
                            modifier = Modifier.weight(1f)
                        )
                        MetricChip(
                            label = "Rank score",
                            value = "100.0%",
                            accentColor = ForgeGuardPalette.TextPrimary,
                            modifier = Modifier.weight(1f)
                        )
                    }
                    Text(
                        text = "Built by Rogie P. Bacanto and Daniela S. Ungab, Notre Dame of Midsayap College (NDMC). Uses the winning SOP 5 Basic CNN model with zero cloud servers.",
                        style = TextStyle(
                            fontFamily = InterFontFamily,
                            fontWeight = FontWeight.Normal,
                            fontSize = 13.sp,
                            lineHeight = 20.sp
                        ),
                        color = ForgeGuardPalette.TextMuted
                    )
                }
            }

            item(key = "terms") {
                InfoCard(verticalSpacing = 10.dp) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = ForgeGuardIcons.GavelScale,
                            contentDescription = null,
                            tint = ForgeGuardPalette.UploadIconTint,
                            modifier = Modifier.size(20.dp)
                        )
                        Text(
                            text = "Terms and conditions",
                            style = TextStyle(
                                fontFamily = SpaceGroteskFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 18.sp,
                                lineHeight = 23.sp
                            ),
                            color = ForgeGuardPalette.TextPrimary
                        )
                    }
                    Text(
                        text = "ForgeGuard is a helper screening tool created for academic research. It is not connected to GCash and does not verify account balances or transaction IDs.",
                        style = TextStyle(
                            fontFamily = InterFontFamily,
                            fontWeight = FontWeight.Normal,
                            fontSize = 13.sp,
                            lineHeight = 20.sp
                        ),
                        color = ForgeGuardPalette.TextMuted
                    )
                    Text(
                        text = "Results are estimates based on visual patterns and should never be used as sole legal proof. Always confirm payments inside your official GCash app.",
                        style = TextStyle(
                            fontFamily = InterFontFamily,
                            fontWeight = FontWeight.Normal,
                            fontSize = 13.sp,
                            lineHeight = 20.sp
                        ),
                        color = ForgeGuardPalette.TextMuted
                    )
                }
            }

            item(key = "privacy") {
                InfoCard(
                    borderColor = ForgeGuardPalette.NavActivePillBorder,
                    verticalSpacing = 10.dp
                ) {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Icon(
                            imageVector = ForgeGuardIcons.ShieldOutline,
                            contentDescription = null,
                            tint = ForgeGuardPalette.UploadIconTint,
                            modifier = Modifier.size(20.dp)
                        )
                        Text(
                            text = "Data privacy notice (RA 10173)",
                            style = TextStyle(
                                fontFamily = SpaceGroteskFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 18.sp,
                                lineHeight = 23.sp
                            ),
                            color = ForgeGuardPalette.TextPrimary
                        )
                    }
                    Text(
                        text = "Your privacy is protected under the Philippine Data Privacy Act of 2012:",
                        style = TextStyle(
                            fontFamily = InterFontFamily,
                            fontWeight = FontWeight.SemiBold,
                            fontSize = 13.sp,
                            lineHeight = 19.sp
                        ),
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
private fun InfoCard(
    modifier: Modifier = Modifier,
    borderColor: Color = ForgeGuardPalette.CardBorder,
    verticalSpacing: Dp = 12.dp,
    content: @Composable () -> Unit
) {
    Surface(
        modifier = modifier.fillMaxWidth(),
        color = ForgeGuardPalette.Card,
        border = BorderStroke(1.dp, borderColor),
        shape = RoundedCornerShape(ForgeGuardTokens.InfoCardRadius)
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(verticalSpacing)
        ) {
            content()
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
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 14.sp,
                    lineHeight = 20.sp
                ),
                color = ForgeGuardPalette.TextPrimary
            )
            Text(
                text = description,
                style = TextStyle(
                    fontFamily = InterFontFamily,
                    fontWeight = FontWeight.Normal,
                    fontSize = 13.sp,
                    lineHeight = 19.sp
                ),
                color = ForgeGuardPalette.TextMuted
            )
        }
    }
}

@Composable
private fun RuleStripItem(
    icon: ImageVector,
    tint: Color,
    label: String,
    modifier: Modifier = Modifier
) {
    Row(
        modifier = modifier,
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp)
    ) {
        Icon(
            imageVector = icon,
            contentDescription = null,
            tint = tint,
            modifier = Modifier.size(16.dp)
        )
        Text(
            text = label,
            style = TextStyle(
                fontFamily = InterFontFamily,
                fontWeight = FontWeight.SemiBold,
                fontSize = 12.sp,
                lineHeight = 16.sp
            ),
            color = ForgeGuardPalette.TextPrimary,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis
        )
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
            style = TextStyle(
                fontFamily = SpaceGroteskFontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 13.sp,
                lineHeight = 19.sp
            ),
            color = ForgeGuardPalette.UploadIconTint
        )
        Text(
            text = text,
            style = TextStyle(
                fontFamily = InterFontFamily,
                fontWeight = FontWeight.Normal,
                fontSize = 13.sp,
                lineHeight = 19.sp
            ),
            color = ForgeGuardPalette.TextMuted
        )
    }
}
