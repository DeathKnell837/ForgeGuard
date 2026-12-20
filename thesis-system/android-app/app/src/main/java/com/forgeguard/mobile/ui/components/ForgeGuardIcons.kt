package com.forgeguard.mobile.ui.components

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathFillType
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.PathBuilder
import androidx.compose.ui.graphics.vector.path
import androidx.compose.ui.unit.dp

object ForgeGuardIcons {

    private inline fun strokeIcon(
        name: String,
        strokeWidth: Float = 2.0f,
        block: ImageVector.Builder.(Float) -> Unit
    ): ImageVector {
        return ImageVector.Builder(
            name = name,
            defaultWidth = 24.dp,
            defaultHeight = 24.dp,
            viewportWidth = 24f,
            viewportHeight = 24f
        ).apply {
            block(strokeWidth)
        }.build()
    }

    private fun ImageVector.Builder.lucidePath(
        strokeWidth: Float = 2.0f,
        pathData: PathBuilder.() -> Unit
    ) {
        path(
            fill = null,
            stroke = SolidColor(Color.Black),
            strokeLineWidth = strokeWidth,
            strokeLineCap = StrokeCap.Round,
            strokeLineJoin = StrokeJoin.Round,
            pathFillType = PathFillType.NonZero,
            pathBuilder = pathData
        )
    }

    private var _shieldCheck: ImageVector? = null
    val ShieldCheck: ImageVector
        get() = _shieldCheck ?: strokeIcon("ShieldCheck", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(20f, 13f)
                curveTo(20f, 18f, 16.5f, 20.5f, 12.34f, 21.95f)
                curveTo(12.12f, 22.02f, 11.88f, 22.02f, 11.67f, 21.95f)
                curveTo(7.5f, 20.5f, 4f, 18f, 4f, 13f)
                verticalLineTo(6f)
                curveTo(4f, 5.45f, 4.45f, 5f, 5f, 5f)
                curveTo(7f, 5f, 9.5f, 3.8f, 11.24f, 2.28f)
                curveTo(11.67f, 1.9f, 12.33f, 1.9f, 12.76f, 2.28f)
                curveTo(14.51f, 3.81f, 17f, 5f, 19f, 5f)
                curveTo(19.55f, 5f, 20f, 5.45f, 20f, 6f)
                close()
            }
            lucidePath(sw) {
                moveTo(9f, 12f)
                lineTo(11f, 14f)
                lineTo(15f, 10f)
            }
        }.also { _shieldCheck = it }

    private var _shieldOutline: ImageVector? = null
    val ShieldOutline: ImageVector
        get() = _shieldOutline ?: strokeIcon("ShieldOutline", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(20f, 13f)
                curveTo(20f, 18f, 16.5f, 20.5f, 12.34f, 21.95f)
                curveTo(12.12f, 22.02f, 11.88f, 22.02f, 11.67f, 21.95f)
                curveTo(7.5f, 20.5f, 4f, 18f, 4f, 13f)
                verticalLineTo(6f)
                curveTo(4f, 5.45f, 4.45f, 5f, 5f, 5f)
                curveTo(7f, 5f, 9.5f, 3.8f, 11.24f, 2.28f)
                curveTo(11.67f, 1.9f, 12.33f, 1.9f, 12.76f, 2.28f)
                curveTo(14.51f, 3.81f, 17f, 5f, 19f, 5f)
                curveTo(19.55f, 5f, 20f, 5.45f, 20f, 6f)
                close()
            }
        }.also { _shieldOutline = it }

    private var _lock: ImageVector? = null
    val Lock: ImageVector
        get() = _lock ?: strokeIcon("Lock", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(5f, 11f)
                horizontalLineTo(19f)
                curveTo(20.1f, 11f, 21f, 11.9f, 21f, 13f)
                verticalLineTo(20f)
                curveTo(21f, 21.1f, 20.1f, 22f, 19f, 22f)
                horizontalLineTo(5f)
                curveTo(3.9f, 22f, 3f, 21.1f, 3f, 20f)
                verticalLineTo(13f)
                curveTo(3f, 11.9f, 3.9f, 11f, 5f, 11f)
                close()
            }
            lucidePath(sw) {
                moveTo(7f, 11f)
                verticalLineTo(7f)
                curveTo(7f, 4.24f, 9.24f, 2f, 12f, 2f)
                curveTo(14.76f, 2f, 17f, 4.24f, 17f, 7f)
                verticalLineTo(11f)
            }
        }.also { _lock = it }

    private var _photoGallery: ImageVector? = null
    val PhotoGallery: ImageVector
        get() = _photoGallery ?: strokeIcon("PhotoGallery", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(5f, 3f)
                horizontalLineTo(19f)
                curveTo(20.1f, 3f, 21f, 3.9f, 21f, 5f)
                verticalLineTo(19f)
                curveTo(21f, 20.1f, 20.1f, 21f, 19f, 21f)
                horizontalLineTo(5f)
                curveTo(3.9f, 21f, 3f, 20.1f, 3f, 19f)
                verticalLineTo(5f)
                curveTo(3f, 3.9f, 3.9f, 3f, 5f, 3f)
                close()
            }
            lucidePath(sw) {
                moveTo(9f, 10.5f)
                curveTo(9.83f, 10.5f, 10.5f, 9.83f, 10.5f, 9f)
                curveTo(10.5f, 8.17f, 9.83f, 7.5f, 9f, 7.5f)
                curveTo(8.17f, 7.5f, 7.5f, 8.17f, 7.5f, 9f)
                curveTo(7.5f, 9.83f, 8.17f, 10.5f, 9f, 10.5f)
                close()
            }
            lucidePath(sw) {
                moveTo(21f, 15f)
                lineTo(17.91f, 11.91f)
                curveTo(17.13f, 11.13f, 15.87f, 11.13f, 15.09f, 11.91f)
                lineTo(6f, 21f)
            }
        }.also { _photoGallery = it }

    private var _checkCircle: ImageVector? = null
    val CheckCircle: ImageVector
        get() = _checkCircle ?: strokeIcon("CheckCircle", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 22f)
                curveTo(17.52f, 22f, 22f, 17.52f, 22f, 12f)
                curveTo(22f, 6.48f, 17.52f, 2f, 12f, 2f)
                curveTo(6.48f, 2f, 2f, 6.48f, 2f, 12f)
                curveTo(2f, 17.52f, 6.48f, 22f, 12f, 22f)
                close()
            }
            lucidePath(sw) {
                moveTo(9f, 12f)
                lineTo(11f, 14f)
                lineTo(15f, 10f)
            }
        }.also { _checkCircle = it }

    private var _editPencil: ImageVector? = null
    val EditPencil: ImageVector
        get() = _editPencil ?: strokeIcon("EditPencil", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(17f, 3f)
                curveTo(17.53f, 2.47f, 18.25f, 2.17f, 19f, 2.17f)
                curveTo(20.56f, 2.17f, 21.83f, 3.44f, 21.83f, 5f)
                curveTo(21.83f, 5.75f, 21.53f, 6.47f, 21f, 7f)
                lineTo(7.5f, 20.5f)
                lineTo(2f, 22f)
                lineTo(3.5f, 16.5f)
                close()
            }
            lucidePath(sw) {
                moveTo(15f, 5f)
                lineTo(19f, 9f)
            }
        }.also { _editPencil = it }

    private var _sparkleBurst: ImageVector? = null
    val SparkleBurst: ImageVector
        get() = _sparkleBurst ?: strokeIcon("SparkleBurst", 1.95f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 3f)
                lineTo(13.9f, 8.6f)
                lineTo(19.5f, 10.5f)
                lineTo(13.9f, 12.4f)
                lineTo(12f, 18f)
                lineTo(10.1f, 12.4f)
                lineTo(4.5f, 10.5f)
                lineTo(10.1f, 8.6f)
                close()
            }
            lucidePath(sw) {
                moveTo(19f, 16f)
                lineTo(19.7f, 18.3f)
                lineTo(22f, 19f)
                lineTo(19.7f, 19.7f)
                lineTo(19f, 22f)
                lineTo(18.3f, 19.7f)
                lineTo(16f, 19f)
                lineTo(18.3f, 18.3f)
                close()
            }
        }.also { _sparkleBurst = it }

    private var _checkSmall: ImageVector? = null
    val CheckSmall: ImageVector
        get() = _checkSmall ?: strokeIcon("CheckSmall", 2.2f) { sw ->
            lucidePath(sw) {
                moveTo(5f, 12.5f)
                lineTo(9.5f, 17f)
                lineTo(19f, 7.5f)
            }
        }.also { _checkSmall = it }

    private var _warningTriangle: ImageVector? = null
    val WarningTriangle: ImageVector
        get() = _warningTriangle ?: strokeIcon("WarningTriangle", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(21.73f, 18f)
                lineTo(13.73f, 4f)
                curveTo(12.96f, 2.66f, 11.04f, 2.66f, 10.27f, 4f)
                lineTo(2.27f, 18f)
                curveTo(1.5f, 19.33f, 2.46f, 21f, 4f, 21f)
                horizontalLineTo(20f)
                curveTo(21.54f, 21f, 22.5f, 19.33f, 21.73f, 18f)
                close()
            }
            lucidePath(sw) {
                moveTo(12f, 9f)
                verticalLineTo(13f)
            }
            lucidePath(sw) {
                moveTo(12f, 17f)
                horizontalLineTo(12.01f)
            }
        }.also { _warningTriangle = it }

    private var _infoCircle: ImageVector? = null
    val InfoCircle: ImageVector
        get() = _infoCircle ?: strokeIcon("InfoCircle", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 22f)
                curveTo(17.52f, 22f, 22f, 17.52f, 22f, 12f)
                curveTo(22f, 6.48f, 17.52f, 2f, 12f, 2f)
                curveTo(6.48f, 2f, 2f, 6.48f, 2f, 12f)
                curveTo(2f, 17.52f, 6.48f, 22f, 12f, 22f)
                close()
            }
            lucidePath(sw) {
                moveTo(12f, 16f)
                verticalLineTo(12f)
            }
            lucidePath(sw) {
                moveTo(12f, 8f)
                horizontalLineTo(12.01f)
            }
        }.also { _infoCircle = it }

    private var _trashCan: ImageVector? = null
    val TrashCan: ImageVector
        get() = _trashCan ?: strokeIcon("TrashCan", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(3f, 6f)
                horizontalLineTo(21f)
            }
            lucidePath(sw) {
                moveTo(19f, 6f)
                verticalLineTo(20f)
                curveTo(19f, 21f, 18f, 22f, 17f, 22f)
                horizontalLineTo(7f)
                curveTo(6f, 22f, 5f, 21f, 5f, 20f)
                verticalLineTo(6f)
            }
            lucidePath(sw) {
                moveTo(8f, 6f)
                verticalLineTo(4f)
                curveTo(8f, 3f, 9f, 2f, 10f, 2f)
                horizontalLineTo(14f)
                curveTo(15f, 2f, 16f, 3f, 16f, 4f)
                verticalLineTo(6f)
            }
            lucidePath(sw) {
                moveTo(10f, 11f)
                verticalLineTo(17f)
            }
            lucidePath(sw) {
                moveTo(14f, 11f)
                verticalLineTo(17f)
            }
        }.also { _trashCan = it }

    private var _receiptScan: ImageVector? = null
    val ReceiptScan: ImageVector
        get() = _receiptScan ?: strokeIcon("ReceiptScan", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(3f, 7f)
                verticalLineTo(5f)
                curveTo(3f, 3.9f, 3.9f, 3f, 5f, 3f)
                horizontalLineTo(7f)
            }
            lucidePath(sw) {
                moveTo(17f, 3f)
                horizontalLineTo(19f)
                curveTo(20.1f, 3f, 21f, 3.9f, 21f, 5f)
                verticalLineTo(7f)
            }
            lucidePath(sw) {
                moveTo(21f, 17f)
                verticalLineTo(19f)
                curveTo(21f, 20.1f, 20.1f, 21f, 19f, 21f)
                horizontalLineTo(17f)
            }
            lucidePath(sw) {
                moveTo(7f, 21f)
                horizontalLineTo(5f)
                curveTo(3.9f, 21f, 3f, 20.1f, 3f, 19f)
                verticalLineTo(17f)
            }
            lucidePath(sw) {
                moveTo(7f, 12f)
                horizontalLineTo(17f)
            }
        }.also { _receiptScan = it }

    private var _helpCircle: ImageVector? = null
    val HelpCircle: ImageVector
        get() = _helpCircle ?: strokeIcon("HelpCircle", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 22f)
                curveTo(17.52f, 22f, 22f, 17.52f, 22f, 12f)
                curveTo(22f, 6.48f, 17.52f, 2f, 12f, 2f)
                curveTo(6.48f, 2f, 2f, 6.48f, 2f, 12f)
                curveTo(2f, 17.52f, 6.48f, 22f, 12f, 22f)
                close()
            }
            lucidePath(sw) {
                moveTo(9.09f, 9f)
                curveTo(9.33f, 8.33f, 9.79f, 7.77f, 10.4f, 7.41f)
                curveTo(11.01f, 7.05f, 11.73f, 6.92f, 12.42f, 7.04f)
                curveTo(13.12f, 7.16f, 13.75f, 7.52f, 14.21f, 8.06f)
                curveTo(14.66f, 8.6f, 14.91f, 9.29f, 14.91f, 10f)
                curveTo(14.91f, 12f, 12f, 12.75f, 12f, 14f)
            }
            lucidePath(sw) {
                moveTo(12f, 17f)
                horizontalLineTo(12.01f)
            }
        }.also { _helpCircle = it }

    private var _chevronRight: ImageVector? = null
    val ChevronRight: ImageVector
        get() = _chevronRight ?: strokeIcon("ChevronRight", 2.1f) { sw ->
            lucidePath(sw) {
                moveTo(9f, 18f)
                lineTo(15f, 12f)
                lineTo(9f, 6f)
            }
        }.also { _chevronRight = it }

    private var _chevronDown: ImageVector? = null
    val ChevronDown: ImageVector
        get() = _chevronDown ?: strokeIcon("ChevronDown", 2.1f) { sw ->
            lucidePath(sw) {
                moveTo(6f, 9f)
                lineTo(12f, 15f)
                lineTo(18f, 9f)
            }
        }.also { _chevronDown = it }

    private var _compareSlider: ImageVector? = null
    val CompareSlider: ImageVector
        get() = _compareSlider ?: strokeIcon("CompareSlider", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 3f)
                verticalLineTo(21f)
            }
            lucidePath(sw) {
                moveTo(8f, 8f)
                lineTo(4f, 12f)
                lineTo(8f, 16f)
            }
            lucidePath(sw) {
                moveTo(16f, 8f)
                lineTo(20f, 12f)
                lineTo(16f, 16f)
            }
        }.also { _compareSlider = it }

    private var _blockCircle: ImageVector? = null
    val BlockCircle: ImageVector
        get() = _blockCircle ?: strokeIcon("BlockCircle", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 22f)
                curveTo(17.52f, 22f, 22f, 17.52f, 22f, 12f)
                curveTo(22f, 6.48f, 17.52f, 2f, 12f, 2f)
                curveTo(6.48f, 2f, 2f, 6.48f, 2f, 12f)
                curveTo(2f, 17.52f, 6.48f, 22f, 12f, 22f)
                close()
            }
            lucidePath(sw) {
                moveTo(4.93f, 4.93f)
                lineTo(19.07f, 19.07f)
            }
        }.also { _blockCircle = it }

    private var _gavelScale: ImageVector? = null
    val GavelScale: ImageVector
        get() = _gavelScale ?: strokeIcon("GavelScale", 1.95f) { sw ->
            lucidePath(sw) {
                moveTo(12f, 3f)
                verticalLineTo(20f)
            }
            lucidePath(sw) {
                moveTo(7f, 20f)
                horizontalLineTo(17f)
            }
            lucidePath(sw) {
                moveTo(4f, 7f)
                horizontalLineTo(20f)
            }
            lucidePath(sw) {
                moveTo(6f, 7f)
                lineTo(3.5f, 13f)
                curveTo(3.5f, 14.38f, 4.62f, 15.5f, 6f, 15.5f)
                curveTo(7.38f, 15.5f, 8.5f, 14.38f, 8.5f, 13f)
                close()
            }
            lucidePath(sw) {
                moveTo(18f, 7f)
                lineTo(15.5f, 13f)
                curveTo(15.5f, 14.38f, 16.62f, 15.5f, 18f, 15.5f)
                curveTo(19.38f, 15.5f, 20.5f, 14.38f, 20.5f, 13f)
                close()
            }
        }.also { _gavelScale = it }

    private var _downloadTray: ImageVector? = null
    val DownloadTray: ImageVector
        get() = _downloadTray ?: strokeIcon("DownloadTray", 2.0f) { sw ->
            lucidePath(sw) {
                moveTo(21f, 15f)
                verticalLineTo(19f)
                curveTo(21f, 20.1f, 20.1f, 21f, 19f, 21f)
                horizontalLineTo(5f)
                curveTo(3.9f, 21f, 3f, 20.1f, 3f, 19f)
                verticalLineTo(15f)
            }
            lucidePath(sw) {
                moveTo(7f, 10f)
                lineTo(12f, 15f)
                lineTo(17f, 10f)
            }
            lucidePath(sw) {
                moveTo(12f, 15f)
                verticalLineTo(3f)
            }
        }.also { _downloadTray = it }
}
