#include <cstdio>
#include <fstream>
#include <sstream>
#include <string>
#include "squirrel.h"

static void on_compile_error(
    HSQUIRRELVM,
    SQMessageSeverity sev,
    const char* desc,
    const char* source,
    SQInteger line,
    SQInteger column,
    const char*
) {
    if (sev == SEV_ERROR) {
        std::fprintf(stderr, "%s:%lld:%lld: ERROR: %s\n", source, (long long)line, (long long)column, desc);
    }
}

static void register_m2ex_globals(HSQUIRRELVM vm) {
    static const char* kGlobals[] = {
        "require", "println", "print", "assert", "format", "getroottable",
        "events", "units", "game", "scripting", "persistent", "Enum",
        "campaignVoice", "unitAudio",
        "settlements", "factions", "armies", "characters",
        "buildings", "regions", "diplomacy", "religion",
        "console", "ui",
        "abs", "min", "max", "clamp", "sqrt", "sin", "cos", "atan2",
        "floor", "ceil", "round", "rand", "srand",
        nullptr
    };
    sq_pushroottable(vm);
    for (int i = 0; kGlobals[i] != nullptr; ++i) {
        sq_pushstring(vm, kGlobals[i], -1);
        sq_pushnull(vm);
        sq_newslot(vm, -3, SQFalse);
    }
    sq_poptop(vm);
    static const char* kConstBuiltins[] = {
        "require", "println", "print", "assert", "format", "getroottable",
        "abs", "min", "max", "clamp", "sqrt", "sin", "cos", "atan2",
        "floor", "ceil", "round", "rand", "srand",
        nullptr
    };
    sq_pushconsttable(vm);
    for (int i = 0; kConstBuiltins[i] != nullptr; ++i) {
        sq_pushstring(vm, kConstBuiltins[i], -1);
        sq_pushnull(vm);
        sq_newslot(vm, -3, SQFalse);
    }
    sq_poptop(vm);
}

int main(int argc, char** argv) {
    if (argc < 2) {
        std::fprintf(stderr, "Usage: sq_check <file1.nut> [file2.nut ...]\n");
        return 2;
    }
    HSQUIRRELVM vm = sq_open(1024);
    sq_setcompilererrorhandler(vm, on_compile_error);
    register_m2ex_globals(vm);
    int rc = 0;
    for (int i = 1; i < argc; ++i) {
        std::ifstream f(argv[i], std::ios::binary);
        if (!f) {
            std::fprintf(stderr, "cannot open %s\n", argv[i]);
            rc = 1;
            continue;
        }
        std::ostringstream ss;
        ss << f.rdbuf();
        std::string s = ss.str();
        if (SQ_FAILED(sq_compile(vm, s.c_str(), (SQInteger)s.size(), argv[i], SQTrue))) {
            rc = 1;
        } else {
            sq_poptop(vm);
        }
    }
    sq_close(vm);
    return rc;
}
