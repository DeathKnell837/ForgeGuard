package com.forgeguard.mobile.ui

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.outlined.HelpOutline
import androidx.compose.material.icons.automirrored.rounded.Help
import androidx.compose.material.icons.outlined.DocumentScanner
import androidx.compose.material.icons.rounded.DocumentScanner
import androidx.compose.material3.Icon
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.unit.dp
import com.forgeguard.mobile.model.AnalyzeUiState
import com.forgeguard.mobile.model.SamplePreset
import com.forgeguard.mobile.ui.screens.AnalyzeScreen
import com.forgeguard.mobile.ui.screens.GuideLegalScreen
import com.forgeguard.mobile.ui.theme.ForgeGuardPalette

enum class ForgeGuardDestination(
    val label: String,
    val selectedIcon: ImageVector,
    val unselectedIcon: ImageVector
) {
    ANALYZE(
        label = "Check Receipt",
        selectedIcon = Icons.Rounded.DocumentScanner,
        unselectedIcon = Icons.Outlined.DocumentScanner
    ),
    GUIDE_LEGAL(
        label = "Help & Privacy",
        selectedIcon = Icons.AutoMirrored.Rounded.Help,
        unselectedIcon = Icons.AutoMirrored.Outlined.HelpOutline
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

    Scaffold(
        containerColor = ForgeGuardPalette.MistBackground,
        bottomBar = {
            NavigationBar(
                containerColor = Color.White,
                tonalElevation = 3.dp
            ) {
                ForgeGuardDestination.entries.forEach { destination ->
                    val selected = destination == currentDestination
                    NavigationBarItem(
                        selected = selected,
                        onClick = { currentDestination = destination },
                        icon = {
                            Icon(
                                imageVector = if (selected) destination.selectedIcon else destination.unselectedIcon,
                                contentDescription = destination.label
                            )
                        },
                        label = {
                            Text(text = destination.label)
                        },
                        colors = NavigationBarItemDefaults.colors(
                            selectedIconColor = ForgeGuardPalette.Cobalt,
                            selectedTextColor = ForgeGuardPalette.DeepNavy,
                            indicatorColor = ForgeGuardPalette.CobaltSoft,
                            unselectedIconColor = ForgeGuardPalette.TextMuted,
                            unselectedTextColor = ForgeGuardPalette.TextMuted
                        )
                    )
                }
            }
        }
    ) { innerPadding ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .padding(innerPadding)
        ) {
            when (currentDestination) {
                ForgeGuardDestination.ANALYZE -> AnalyzeScreen(
                    state = state,
                    onSelectMultiple = onSelectMultiple,
                    onSelectSingle = onSelectSingle,
                    onSelectSample = onSelectSample,
                    onClearResults = onClearResults
                )
                ForgeGuardDestination.GUIDE_LEGAL -> GuideLegalScreen()
            }
        }
    }
}
