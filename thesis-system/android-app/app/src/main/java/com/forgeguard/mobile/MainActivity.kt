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

        setContent {
            ForgeGuardTheme {
                val vm: AnalyzeViewModel = viewModel()
                val state by vm.uiState.collectAsState()

                val multiPickerLauncher = rememberLauncherForActivityResult(
                    contract = ActivityResultContracts.PickMultipleVisualMedia(
                        maxItems = AnalyzeViewModel.MAX_BATCH_SIZE
                    )
                ) { uris ->
                    if (uris.isNotEmpty()) {
                        vm.analyzeUris(uris)
                    }
                }

                val singlePickerLauncher = rememberLauncherForActivityResult(
                    contract = ActivityResultContracts.PickVisualMedia()
                ) { uri ->
                    if (uri != null) {
                        vm.analyzeUris(listOf(uri))
                    }
                }

                ForgeGuardApp(
                    state = state,
                    onSelectMultiple = {
                        multiPickerLauncher.launch(
                            PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly)
                        )
                    },
                    onSelectSingle = {
                        singlePickerLauncher.launch(
                            PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly)
                        )
                    },
                    onSelectSample = { preset ->
                        vm.analyzeSample(preset)
                    },
                    onClearResults = {
                        vm.clearResults()
                    }
                )
            }
        }
    }
}
