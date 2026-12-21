package com.forgeguard.mobile.forensics

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.DataInputStream

class ForgeryReasonsTest {

    /** Half-size copy of a real Express Send receipt: 8-byte header (width, height) + RGB bytes. */
    private fun receiptPixels(): Triple<IntArray, Int, Int> {
        DataInputStream(javaClass.classLoader!!.getResourceAsStream("receipts/express_send_414x804.rgb")).use { input ->
            val w = input.readInt()
            val h = input.readInt()
            val rgb = ByteArray(w * h * 3)
            input.readFully(rgb)
            val px = IntArray(w * h) { i ->
                val r = rgb[i * 3].toInt() and 0xFF
                val g = rgb[i * 3 + 1].toInt() and 0xFF
                val b = rgb[i * 3 + 2].toInt() and 0xFF
                (0xFF shl 24) or (r shl 16) or (g shl 8) or b
            }
            return Triple(px, w, h)
        }
    }

    @Test
    fun findsSixLinesInOrderOnAnExpressSendReceipt() {
        val (px, w, h) = receiptPixels()
        val lines = ForgeryReasons.findFieldLines(px, w, h)
        assertNotNull(lines)
        assertEquals(6, lines!!.size)
        assertEquals(
            listOf(ForgeryReasons.Field.NAME, ForgeryReasons.Field.NAME, null,
                ForgeryReasons.Field.AMOUNT, ForgeryReasons.Field.AMOUNT, ForgeryReasons.Field.REF),
            lines.map { it.field }
        )
        // Lines are ordered top to bottom and sit in the upper half of the receipt
        assertTrue(lines.zipWithNext().all { (a, b) -> a.bottom <= b.top })
        assertTrue(lines.last().bottom < h / 2)
    }

    @Test
    fun returnsNullForAPlainImage() {
        val w = 828
        val h = 1608
        assertNull(ForgeryReasons.findFieldLines(IntArray(w * h) { 0xFF0055E6.toInt() }, w, h))
    }

    @Test
    fun ranksTheFieldWhoseRemovalDropsTheScoreMost() {
        val size = 224
        val tensor = FloatArray(size * size * 3) { 0.5f }
        val lines = listOf(
            ForgeryReasons.FieldLine(ForgeryReasons.Field.NAME, 200, 230),
            ForgeryReasons.FieldLine(ForgeryReasons.Field.AMOUNT, 600, 640),
            ForgeryReasons.FieldLine(ForgeryReasons.Field.REF, 750, 780)
        )
        // Fake model: the score only depends on the amount band (rows ~83-89 of 224)
        val score = { t: FloatArray -> if (t[86 * size * 3] == 0f) 0.2f else 0.9f }
        val ranked = ForgeryReasons.rankFields(tensor, lines, 1608, size, 0.9f, score)
        assertEquals(listOf(ForgeryReasons.Field.AMOUNT), ranked)
        assertEquals("Amount looks edited", ForgeryReasons.summary(ranked))
        assertEquals("Edit traces spread across the receipt", ForgeryReasons.summary(emptyList()))
    }
}
