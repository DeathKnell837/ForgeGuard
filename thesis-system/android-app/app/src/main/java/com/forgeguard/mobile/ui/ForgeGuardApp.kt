package com.forgeguard.mobile.ui

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.EnterTransition
import androidx.compose.animation.ExitTransition
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.asPaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.HistoryEntry
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.ui.design.Fg
import com.forgeguard.mobile.ui.design.FgTab
import com.forgeguard.mobile.ui.design.FloatingNav
import com.forgeguard.mobile.ui.screens.CheckingScreen
import com.forgeguard.mobile.ui.screens.HelpScreen
import com.forgeguard.mobile.ui.screens.HistoryScreen
import com.forgeguard.mobile.ui.screens.HomeScreen
import com.forgeguard.mobile.ui.screens.OnboardingScreen
import com.forgeguard.mobile.ui.screens.ResultDetailScreen
import com.forgeguard.mobile.ui.screens.ResultsScreen
import com.forgeguard.mobile.ui.screens.SplashScreen
import com.forgeguard.mobile.ui.theme.rememberReducedMotion

sealed interface AppScreen {
    data object Splash : AppScreen
    data object Onboarding : AppScreen
    data object Main : AppScreen
    data object Checking : AppScreen
    data object Results : AppScreen
    data class Detail(val id: String, val fromBatch: Boolean) : AppScreen
    data class Saved(val id: String, val backTab: FgTab) : AppScreen
}

@Composable
fun ForgeGuardApp(
    state: AnalyzeUiState,
    history: List<HistoryEntry>,
    showOnboarding: Boolean,
    onOnboardingDone: () -> Unit,
    onSelectReceipts: () -> Unit,
    onSelectSample: (SamplePreset) -> Unit,
    onClearResults: () -> Unit,
    onClearHistory: () -> Unit,
    startScreen: AppScreen = AppScreen.Splash,
    startTab: FgTab = FgTab.CHECK
) {
    var screen by remember { mutableStateOf(startScreen) }
    var tab by remember { mutableStateOf(startTab) }
    val reduced = rememberReducedMotion()

    LaunchedEffect(state.isAnalyzing) {
        if (state.isAnalyzing) {
            screen = AppScreen.Checking
        } else if (screen == AppScreen.Checking) {
            screen = when {
                state.items.isEmpty() -> AppScreen.Main
                state.items.size == 1 -> AppScreen.Detail(state.items.first().id, fromBatch = false)
                else -> AppScreen.Results
            }
        }
    }

    val backEnabled = when (screen) {
        AppScreen.Splash, AppScreen.Onboarding, AppScreen.Checking -> false
        AppScreen.Main -> tab != FgTab.CHECK
        else -> true
    }
    BackHandler(enabled = backEnabled) {
        when (val s = screen) {
            is AppScreen.Detail -> screen = if (s.fromBatch) AppScreen.Results else AppScreen.Main
            is AppScreen.Saved -> { tab = s.backTab; screen = AppScreen.Main }
            AppScreen.Results -> screen = AppScreen.Main
            AppScreen.Main -> tab = FgTab.CHECK
            else -> Unit
        }
    }

    val bottomPadding = 92.dp + WindowInsets.navigationBars.asPaddingValues().calculateBottomPadding()

    Box(Modifier.fillMaxSize().background(Fg.Bg)) {
        AnimatedContent(
            targetState = screen,
            transitionSpec = {
                if (reduced) EnterTransition.None togetherWith ExitTransition.None
                else (fadeIn(tween(320, easing = FastOutSlowInEasing)) + scaleIn(tween(320), initialScale = 0.98f)) togetherWith
                    fadeOut(tween(200))
            },
            label = "screen"
        ) { s ->
            when (s) {
                AppScreen.Splash -> SplashScreen(onFinished = {
                    screen = if (showOnboarding) AppScreen.Onboarding else AppScreen.Main
                })
                AppScreen.Onboarding -> OnboardingScreen(onDone = {
                    onOnboardingDone()
                    tab = FgTab.CHECK
                    screen = AppScreen.Main
                })
                AppScreen.Checking -> CheckingScreen(state.liveScan, state.progressCurrent, state.progressTotal)
                AppScreen.Results -> ResultsScreen(
                    items = state.items,
                    onClose = { onClearResults(); screen = AppScreen.Main },
                    onOpen = { screen = AppScreen.Detail(it.id, fromBatch = true) },
                    onCheckMore = onSelectReceipts
                )
                is AppScreen.Detail -> {
                    val item = state.items.firstOrNull { it.id == s.id }
                    if (item == null) {
                        LaunchedEffect(Unit) { screen = AppScreen.Main }
                    } else {
                        ResultDetailScreen(
                            item = item,
                            backIsClose = !s.fromBatch,
                            onBack = { screen = if (s.fromBatch) AppScreen.Results else AppScreen.Main },
                            onCheckAnother = onSelectReceipts
                        )
                    }
                }
                is AppScreen.Saved -> {
                    val item = state.items.firstOrNull { it.id == s.id }
                        ?: history.firstOrNull { it.item.id == s.id }?.item
                    if (item == null) {
                        LaunchedEffect(Unit) { screen = AppScreen.Main }
                    } else {
                        ResultDetailScreen(
                            item = item,
                            backIsClose = false,
                            onBack = { tab = s.backTab; screen = AppScreen.Main },
                            onCheckAnother = onSelectReceipts
                        )
                    }
                }
                AppScreen.Main -> Box(Modifier.fillMaxSize()) {
                    AnimatedContent(
                        targetState = tab,
                        transitionSpec = {
                            if (reduced) EnterTransition.None togetherWith ExitTransition.None
                            else fadeIn(tween(260)) togetherWith fadeOut(tween(160))
                        },
                        label = "tab"
                    ) { t ->
                        when (t) {
                            FgTab.CHECK -> HomeScreen(
                                recent = history,
                                errorMessage = state.errorMessage,
                                onSelectReceipts = onSelectReceipts,
                                onOpenHelp = { tab = FgTab.HELP },
                                onSeeAll = { tab = FgTab.HISTORY },
                                onOpenEntry = { screen = AppScreen.Saved(it.item.id, FgTab.CHECK) },
                                bottomPadding = bottomPadding
                            )
                            FgTab.HISTORY -> HistoryScreen(
                                entries = history,
                                onClear = onClearHistory,
                                onOpen = { screen = AppScreen.Saved(it.item.id, FgTab.HISTORY) },
                                onCheck = onSelectReceipts,
                                bottomPadding = bottomPadding
                            )
                            FgTab.HELP -> HelpScreen(
                                onSample = onSelectSample,
                                onShowTutorial = { screen = AppScreen.Onboarding },
                                bottomPadding = bottomPadding
                            )
                        }
                    }
                    FloatingNav(tab, { tab = it }, Modifier.align(Alignment.BottomCenter))
                }
            }
        }
    }
}
