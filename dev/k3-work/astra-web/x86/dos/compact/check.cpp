#include "LMX.HPP"
#include <cstdio>

int main() {
    if (lmx::context::abi() != LMX_ABI_1) return 1;
    lmx::context session;
    {
        auto doc = session.read("count: 1\n");
        doc.put("count", doc.get("count").as_long() + 1);
        if (session.read(doc.dumps()).get("count").as_long() != 2) return 1;
    }
    session.close();
    std::puts("OK: LMX C++ ABI 1");
    return 0;
}
