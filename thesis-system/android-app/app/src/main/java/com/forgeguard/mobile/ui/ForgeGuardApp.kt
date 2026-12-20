package com.forgeguard.mobile.ui

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.EnterTransition
import androidx.compose.animation.ExitTransition
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.ripple
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.ui.components.ForgeGuardIcons
import com.forgeguard.mobile.ui.screens.AnalyzeScreen
import com.forgeguard.mobile.ui.screens.GuideLegalScreen
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette
import com.forgeguard.mobile.ui.theme.ForgeGuardTokens
import com.forgeguard.mobile.ui.theme.InterFontFamily
import com.forgeguard.mobile.ui.theme.pressScale
import com.forgeguard.mobile.ui.theme.rememberReducedMotion

enum class ForgeGuardDestination(
    val label: String,
    val selectedIcon: ImageVector,
    val unselectedIcon: ImageVector
) {
    ANALYZE(
        label = "Check receipt",
        selectedIcon = ForgeGuardIcons.ReceiptScan,
        unselectedIcon = ForgeGuardIcons.ReceiptScan
    ),
    GUIDE_LEGAL(
        label = "Help and privacy",
        selectedIcon = ForgeGuardIcons.HelpCircle,
        unselectedIcon = ForgeGuardIcons.HelpCircle
    )
}

@Composable
fun ForgeGuardApp(
    state: AnalyzeUiState,
    initialDestination: ForgeGuardDestination = ForgeGuardDestination.ANALYZE,
    onSelectMultiple: () -> Unit,
    onSelectSingle: () -> Unit,
    onSelectSample: (SamplePreset) -> Unit,
    onClearResults: () -> Unit
) {
    var currentDestination by rememberSaveable { mutableStateOf(initialDestination) }
    val reducedMotion = rememberReducedMotion()
    val density = LocalDensity.current
    val slideOffsetPx = with(density) { 12.dp.roundToPx() }

    BackHandler(enabled = currentDestination == ForgeGuardDestination.GUIDE_LEGAL) {
        currentDestination = ForgeGuardDestination.ANALYZE
    }

    Scaffold(
        containerColor = ForgeGuardPalette.Background,
        contentWindowInsets = WindowInsets(0, 0, 0, 0),
        bottomBar = {
            ForgeGuardBottomBar(
                currentDestination = currentDestination,
                onSelectDestination = { destination -> currentDestination = destination }
            )
        }
    ) { innerPadding ->
        val contentBottomPadding = innerPadding.calculateBottomPadding()

        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(ForgeGuardPalette.Background)
        ) {
            AnimatedContent(
                targetState = currentDestination,
                transitionSpec = {
                    if (reducedMotion) {
                        EnterTransition.None togetherWith ExitTransition.None
                    } else {
                        val forward = targetState.ordinal > initialState.ordinal
                        val enterSlide = if (forward) slideOffsetPx else -slideOffsetPx
                        val exitSlide = if (forward) -slideOffsetPx else slideOffsetPx
                        (fadeIn(tween(220, easing = FastOutSlowInEasing)) +
                            slideInHorizontally(tween(260, easing = FastOutSlowInEasing)) { enterSlide }) togetherWith
                            (fadeOut(tween(180, easing = FastOutSlowInEasing)) +
                                slideOutHorizontally(tween(220, easing = FastOutSlowInEasing)) { exitSlide })
                    }
                },
                label = "destinationTransition"
            ) { destination ->
                when (destination) {
                    ForgeGuardDestination.ANALYZE -> AnalyzeScreen(
                        state = state,
                        onSelectMultiple = onSelectMultiple,
                        onSelectSingle = onSelectSingle,
                        onSelectSample = onSelectSample,
                        onClearResults = onClearResults,
                        contentBottomPadding = contentBottomPadding
                    )
                    ForgeGuardDestination.GUIDE_LEGAL -> GuideLegalScreen(
                        contentBottomPadding = contentBottomPadding
                    )
                }
            }
        }
    }
}

@Composable
private fun ForgeGuardBottomBar(
    currentDestination: ForgeGuardDestination,
    onSelectDestination: (ForgeGuardDestination) -> Unit,
    modifier: Modifier = Modifier
) {
    val reducedMotion = rememberReducedMotion()
    val haptics = LocalHapticFeedback.current
    val destinations = ForgeGuardDestination.entries
    val selectedIndex = destinations.indexOf(currentDestination).coerceAtLeast(0)
    val pillShape = RoundedCornerShape(16.dp)

    Column(
        modifier = modifier
            .fillMaxWidth()
            .background(ForgeGuardPalette.NavBackground)
            .navigationBarsPadding()
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(1.dp)
                .background(ForgeGuardPalette.NavBorder)
        )

        BoxWithConstraints(
            modifier = Modifier
                .fillMaxWidth()
                .height(ForgeGuardTokens.BottomNavHeight)
                .padding(horizontal = 16.dp, vertical = 8.dp)
        ) {
            val tabGap = 8.dp
            val tabWidth = (maxWidth - tabGap * (destinations.size - 1)) / destinations.size
            val targetOffsetX = (tabWidth + tabGap) * selectedIndex
            val indicatorOffsetX by animateDpAsState(
                targetValue = targetOffsetX,
                animationSpec = if (reducedMotion) {
                    spring(stiffness = Spring.StiffnessHigh)
                } else {
                    spring(dampingRatio = 0.82f, stiffness = 420f)
                },
                label = "bottomNavIndicatorOffset"
            )

            Box(
                modifier = Modifier
                    .offset(x = if (reducedMotion) targetOffsetX else indicatorOffsetX)
                    .width(tabWidth)
                    .fillMaxHeight()
                    .clip(pillShape)
                    .background(ForgeGuardPalette.NavActivePill)
                    .border(1.dp, ForgeGuardPalette.NavActivePillBorder, pillShape)
            )

            Row(
                modifier = Modifier.fillMaxSize(),
                horizontalArrangement = Arrangement.spacedBy(tabGap),
                verticalAlignment = Alignment.CenterVertically
            ) {
                destinations.forEach { destination ->
                    val isSelected = destination == currentDestination
                    val interactionSource = remember { MutableInteractionSource() }
                    val contentColor by animateColorAsState(
                        targetValue = if (isSelected) {
                            ForgeGuardPalette.NavActiveContent
                        } else {
                            ForgeGuardPalette.TextMuted
                        },
                        animationSpec = tween(durationMillis = if (reducedMotion) 0 else 180),
                        label = "bottomNavContentColor"
                    )

                    Box(
                        modifier = Modifier
                            .weight(1f)
                            .fillMaxHeight()
                            .heightIn(min = 52.dp)
                            .pressScale(
                                interactionSource = interactionSource,
                                pressedScale = 0.96f
                            )
                            .clip(pillShape)
                            .semantics {
                                role = Role.Tab
                                selected = isSelected
                            }
                            .clickable(
                                interactionSource = interactionSource,
                                indication = ripple(
                                    bounded = true,
                                    color = Color(0x33BFD2FF)
                                ),
                                onClick = {
                                    if (!isSelected) {
                                        haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                                        onSelectDestination(destination)
                                    }
                                }
                            ),
                        contentAlignment = Alignment.Center
                    ) {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            Icon(
                                imageVector = if (isSelected) destination.selectedIcon else destination.unselectedIcon,
                                contentDescription = null,
                                tint = contentColor,
                                modifier = Modifier.size(22.dp)
                            )
                            Text(
                                text = destination.label,
                                style = TextStyle(
                                    fontFamily = InterFontFamily,
                                    fontWeight = FontWeight.SemiBold,
                                    fontSize = 13.sp,
                                    lineHeight = 16.sp
                                ),
                                color = contentColor,
                                maxLines = 1,
                                softWrap = false,
                                overflow = TextOverflow.Ellipsis
                            )
                        }
                    }
                }
            }
        }
    }
}
