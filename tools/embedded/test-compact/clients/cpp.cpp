#include "bindings/cpp/lmx.hpp"
#include <iostream>

int main() {
    lmx::context c;
    auto doc = c.read("pages: 41\n");
    doc.put("pages", doc.get("pages").as_long() + 1);
    const auto out = doc.dumps();
    if (out != "pages: 42") return 1;
    try {
        c.message_text("message:\n    id: \"cpp\"\n    expression:\n"
                       "        invoke:\n            method: \"tools/list\"\n");
        throw std::runtime_error("Compact unexpectedly answered tools/list");
    } catch (const lmx::error& e) {
        if (e.code != LMX_UNAVAILABLE) throw;
    }
    std::cout << out << '\n';
}
