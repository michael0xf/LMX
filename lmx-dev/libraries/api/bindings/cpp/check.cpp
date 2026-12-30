#include "lmx.hpp"
#include <cassert>
#include <iostream>

int main() {
    using namespace lmx;
    assert(context::abi() == LMX_ABI_1);
    context c;
    {
        auto d = c.read("count: 1\n");
        d.put("count", d.get("count").as_long() + 1);
        d.append("city", c.text("Минск"));
        assert(d.nth("city", 0).view() == "Минск");
        assert(c.read(d.dumps()).at(0).as_long() == 2);
        assert(d.key(0).view() == "count");
        assert(c.bytes(std::string("a\0b", 3)).view().size() == 3);
        assert(c.real(1.25).as_double() == 1.25 && c.boolean(true).kind() == LMX_BOOL);
        auto list = c.make();
        list.append(c.integer(5));
        list.erase(0);
        assert(list.count() == 0);
        try { d.get("absent"); assert(false); }
        catch (const error& e) { assert(e.code == LMX_NOT_FOUND); }
        try { c.close(); assert(false); }
        catch (const error& e) { assert(e.code == LMX_BUSY); }
    }
    std::string reply = c.message_text(
        "message:\n    id: \"cpp\"\n    limit: 7200000\n"
        "    expression:\n        invoke:\n            method: \"tools/list\"\n");
    c.close();
    assert(reply.find("cpp") != std::string::npos && reply.find("spawn") != std::string::npos);
    assert(loader_check() == 0);
    std::cout << "C++ OK\n";
}
