import lmx.Lmx

fun main() {
    Lmx().use { c ->
        val out = c.read("pages: 41\n").use { doc ->
            doc.get("pages").use { doc.putLong("pages", it.asLong() + 1) }
            doc.dumps()
        }
        check(out == "pages: 42")
        try {
            c.messageText("message:\n    id: \"kotlin\"\n    expression:\n" +
                "        invoke:\n            method: \"tools/list\"\n")
            error("Compact unexpectedly answered tools/list")
        } catch (e: Lmx.Failure) {
            if (e.status != Lmx.Status.UNAVAILABLE) throw e
        }
        println(out)
    }
}
