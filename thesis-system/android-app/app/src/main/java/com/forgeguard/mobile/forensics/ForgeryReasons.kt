package com.forgeguard.mobile.forensics

/**
 * Explains a FORGED verdict in plain words.
 *
 * 1. [findFieldLines] locates the text lines of a GCash Express Send receipt
 *    (name, mobile number, "Sent via GCash", amount, total, ref no. and date)
 *    from the original pixels. Pure functions, no Android APIs, so they are unit-tested on the JVM.
 * 2. [rankFields] blanks each line's band in the 224x224 ELA tensor, re-scores the
 *    Basic CNN, and ranks the fields by how much the forgery score drops. The field
 *    whose removal lowers the score most is the part that made the model say "forged".
 *
 * This explains the model's own decision; it never changes the verdict.
 */
object ForgeryReasons {

    enum class Field(val phrase: String) {
        NAME("Name or number looks edited"),
        AMOUNT("Amount looks edited"),
        REF("Ref No. or date looks edited")
    }

    /** A text line in original-image rows [top, bottom); [left, right) is the card's text area. */
    data class FieldLine(val field: Field?, val top: Int, val bottom: Int, val left: Int = 0, val right: Int = 0)

    /** Strip size fed to the line-strip model (strip_cnn.tflite). */
    const val STRIP_H = 48
    const val STRIP_W = 768

    /** Minimum score drop for a field to be named as a reason. */
    const val MIN_DROP = 0.12f

    private fun lum(p: Int): Int {
        val r = (p shr 16) and 0xFF
        val g = (p shr 8) and 0xFF
        val b = p and 0xFF
        return (299 * r + 587 * g + 114 * b) / 1000
    }

    private fun isWhite(p: Int): Boolean {
        val r = (p shr 16) and 0xFF
        val g = (p shr 8) and 0xFF
        val b = p and 0xFF
        return minOf(r, minOf(g, b)) > 235
    }

    /**
     * Finds the first six text lines inside the white receipt card, in order:
     * name, phone, "Sent via GCash", amount, total, ref/date. Returns null if the
     * layout can't be read (other receipt types).
     */
    fun findFieldLines(pixels: IntArray, width: Int, height: Int): List<FieldLine>? {
        if (width < 200 || height < 400 || pixels.size != width * height) return null
        val s = width / 828f

        // Card columns: white in more than 30% of rows of the 20-50% height band
        val y0 = (height * 0.20f).toInt()
        val y1 = (height * 0.50f).toInt()
        val whiteCount = IntArray(width)
        for (y in y0 until y1) {
            val row = y * width
            for (x in 0 until width) if (isWhite(pixels[row + x])) whiteCount[x]++
        }
        val band = (y1 - y0).coerceAtLeast(1)
        var cx0 = -1
        var cx1 = -1
        for (x in 0 until width) if (whiteCount[x] > band * 0.3f) { if (cx0 < 0) cx0 = x; cx1 = x }
        if (cx0 < 0 || cx1 - cx0 < width * 0.5f) return null
        val x0 = cx0 + (20 * s).toInt()
        val x1 = cx1 - (20 * s).toInt()
        if (x1 <= x0) return null

        // Card top: first row that is more than half white between x0 and x1
        var top = -1
        val dark = IntArray(height)
        for (y in 0 until height) {
            val row = y * width
            var white = 0
            var d = 0
            for (x in x0 until x1) {
                val p = pixels[row + x]
                if (isWhite(p)) white++
                if (lum(p) < 165) d++
            }
            dark[y] = d
            if (top < 0 && white * 2 > (x1 - x0)) top = y
        }
        if (top < 0) return null

        // Text rows: runs of rows with dark pixels, merging gaps < 3*s
        val gap = maxOf(2, (3 * s).toInt())
        val runs = ArrayList<IntArray>()
        var y = 0
        while (y < height) {
            if (dark[y] > 1) {
                var j = y
                while (j < height && dark[j] > 1) j++
                val last = runs.lastOrNull()
                if (last != null && y - last[1] < gap) last[1] = j else runs.add(intArrayOf(y, j))
                y = j
            } else y++
        }
        val minH = 12 * s
        val maxH = 70 * s
        val rows = runs.filter { it[0] > top && (it[1] - it[0]) >= minH && (it[1] - it[0]) <= maxH }
        if (rows.size < 6) return null
        val fields = listOf(Field.NAME, Field.NAME, null, Field.AMOUNT, Field.AMOUNT, Field.REF)
        return rows.take(6).mapIndexed { i, r -> FieldLine(fields[i], r[0], r[1], x0, x1) }
    }

    /**
     * Blanks each line's band in a copy of the 224x224x3 tensor, re-scores it, and returns
     * fields ordered by score drop (largest first), keeping only drops >= [MIN_DROP].
     */
    fun rankFields(
        tensor: FloatArray,
        lines: List<FieldLine>,
        imageHeight: Int,
        size: Int,
        baseScore: Float,
        score: (FloatArray) -> Float
    ): List<Field> {
        val drops = HashMap<Field, Float>()
        val pad = 8f * imageHeight / 1608f
        for (line in lines) {
            val field = line.field ?: continue
            val t0 = (((line.top - pad) * size) / imageHeight).toInt().coerceIn(0, size)
            val t1 = kotlin.math.ceil(((line.bottom + pad) * size) / imageHeight).toInt().coerceIn(0, size)
            if (t1 <= t0) continue
            val copy = tensor.copyOf()
            java.util.Arrays.fill(copy, t0 * size * 3, t1 * size * 3, 0f)
            val drop = baseScore - score(copy)
            drops[field] = maxOf(drops[field] ?: Float.NEGATIVE_INFINITY, drop)
        }
        return drops.entries
            .filter { it.value >= MIN_DROP }
            .sortedByDescending { it.value }
            .map { it.key }
    }

    /**
     * Full-detail ELA strips, one per informative line (the "Sent via GCash" line is skipped),
     * cut exactly like the Colab notebook's cut_strips(): rows padded by 8*s, columns widened by 10*s,
     * bilinear-resized to [STRIP_H] x [STRIP_W] and scaled to [0, 1].
     */
    fun cutStrips(elaPixels: IntArray, width: Int, height: Int, lines: List<FieldLine>): List<Pair<Field, FloatArray>> {
        val s = width / 828f
        val pad = (8 * s).toInt()
        val side = (10 * s).toInt()
        return lines.mapNotNull { line ->
            val field = line.field ?: return@mapNotNull null
            val y0 = maxOf(0, line.top - pad)
            val y1 = minOf(height, line.bottom + pad)
            val x0 = maxOf(0, line.left - side)
            val x1 = minOf(width, line.right + side)
            if (y1 <= y0 || x1 <= x0) return@mapNotNull null
            val cw = x1 - x0
            val crop = IntArray(cw * (y1 - y0))
            for (y in y0 until y1) System.arraycopy(elaPixels, y * width + x0, crop, (y - y0) * cw, cw)
            val strip = ElaPreprocessor.resizeBilinearPixels(crop, cw, y1 - y0, STRIP_W, STRIP_H)
            field to ElaPreprocessor.toNormalizedFloatTensor(strip, STRIP_W, STRIP_H)
        }
    }

    /** One short line for the result screen. */
    fun summary(fields: List<Field>): String = when {
        fields.isEmpty() -> "Edit traces spread across the receipt"
        else -> fields.first().phrase
    }
}
