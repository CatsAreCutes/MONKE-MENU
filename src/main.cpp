#include <android/log.h>
#include <string>

#define LOG_TAG "MONKE-MENU"
#define LOGI(...) __android_log_print(ANDROID_LOG_INFO, LOG_TAG, __VA_ARGS__)

// QuestLoader passes this structure to the exported setup() function.
// Its field order and types match QuestLoader's ModInfo declaration.
struct ModInfo {
    std::string id;
    std::string version;
};

extern "C" __attribute__((visibility("default")))
void setup(ModInfo& info) {
    info.id = "monke-menu";
    info.version = "0.1.1";
    LOGI("MONKE MENU registered with QuestLoader.");
}

// Called before IL2CPP is ready.
extern "C" __attribute__((visibility("default")))
void init() {
    LOGI("MONKE MENU native module initialized.");
}

// Called after IL2CPP initialization. The in-game UI is not implemented yet.
extern "C" __attribute__((visibility("default")))
void load() {
    LOGI("MONKE MENU load callback reached; waiting for verified game UI bindings.");
}
