package com.forgeguard.mobile

import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.lifecycle.viewmodel.compose.viewModel
import com.forgeguard.mobile.ui.ForgeGuardApp
import com.forgeguard.mobile.ui.theme.ForgeGuardTheme
import com.forgeguard.mobile.viewmodel.AnalyzeViewModel

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge(
            statusBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
            navigationBarStyle = SystemBarStyle.dark(Color.TRANSPARENT)
        )
        // Only a "tutorial seen" flag is stored. No receipts, results or history ever touch disk.
        val prefs = getSharedPreferences("forgeguard_prefs", MODE_PRIVATE)

        setContent {
            ForgeGuardTheme {
                val vm: AnalyzeViewModel = viewModel()
                val state by vm.uiState.collectAsState()
                val history by vm.history.collectAsState()
                var onboarded by remember { mutableStateOf(prefs.getBoolean(KEY_ONBOARDED, false)) }

                val picker = rememberLauncherForActivityResult(
                    contract = ActivityResultContracts.PickMultipleVisualMedia(maxItems = AnalyzeViewModel.MAX_BATCH_SIZE)
                ) { uris ->
                    if (uris.isNotEmpty()) vm.analyzeUris(uris)
                }

                ForgeGuardApp(
                    state = state,
                    history = history,
                    showOnboarding = !onboarded,
                    onOnboardingDone = {
                        prefs.edit().putBoolean(KEY_ONBOARDED, true).apply()
                        onboarded = true
                    },
                    onSelectReceipts = {
                        picker.launch(PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly))
                    },
                    onSelectSample = { vm.analyzeSample(it) },
                    onClearResults = { vm.clearResults() },
                    onClearHistory = { vm.clearHistory() }
                )
            }
        }
    }

    private companion object {
        const val KEY_ONBOARDED = "onboarded"
    }
}
