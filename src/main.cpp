#include <android/log.h>
#define LOG_TAG "MONKE-MENU"
#define LOGI(...) __android_log_print(ANDROID_LOG_INFO, LOG_TAG, __VA_ARGS__)

// Native starter entry point only. No Gorilla Tag gameplay hooks or player-state changes.
extern "C" __attribute__((visibility("default")))
void monke_menu_initialize() {
    LOGI("MONKE MENU native starter library loaded.");
}
