# Marc OS 5.1 · Local companion

## Try it on this Mac

Double-click **Start Marc.command** in Finder. Leave Terminal open. The launcher builds the Swift helper using the installed Xcode tools and serves Marc at http://127.0.0.1:17851/ on this Mac only. If macOS asks for confirmation, inspect the local script first. Alternatively run `bash "Start Marc.command"` in this folder. Stop with Control-C. Requires macOS 26 with Apple Intelligence and the local model available. Directly opening Marc-Face.html launches the scripted fallback.

Choose **Type**, send “Call me Raphael”, then “Remember that my bicycle is called Waffle”. Reload and try “What did I name my bicycle?” For a generated answer ask “Where should I take my bicycle this weekend?” Try “Be more playful” or “Be less shy”. Tap the upper edge to restore the buttons. Controls includes a memory list, recent conversation, sliders and opt-in conversation starters. Responses can be inaccurate or repetitive. English only for this prototype.

## Android

Marc-OS.apk is a local test build for Android 12+ with the same package name and temporary development signing key as V5.0. Install it on a test phone through the phone’s normal package installer. The S23 can independently run the scripted face, explicit notes, personality, speech service, color sampler and BLE discovery. It has no bundled generative model. No device was attached during development.

For optional AI on a trusted development phone with an existing authorized ADB connection, start the Mac helper above, run `adb reverse tcp:17851 tcp:17851`, then enable Local AI in Controls on the phone. Leave the connection active while chatting. Disable Local AI and run `adb reverse --remove tcp:17851` when finished. No public listener or cloud key. This prototype uses an unauthenticated loopback service. Use only on trusted devices. No port forwarding is configured by the app. On the phone, the INTERNET permission allows the native client to contact the fixed localhost port. The WebView itself blocks remote loads. The helper does not log prompts. Do not enter secrets.

**Speak** requests the phone's speech recognizer, which may use a network. **Voice** enables the installed speech engine. **Check a color** asks the system camera for a thumbnail. Marc samples color locally and does not save images. There is no identification of people. **Find ESP32** is an eight-second discovery scan for the proposed body UUID. There is no pairing or movement control.

## Memory and behavior

Each device or browser origin has its own name, up to ten notes and four trait values. These persist in local storage. The last four AI exchanges stay in page memory until cleared or reloaded. The Mac receives the question, notes, name, sliders and recent context when generating a reply. The app never automatically saves generated facts. Remove individual notes in Controls. Forget me resets notes, name, session history and sliders. This does not affect system keyboards, speech providers or other browsers. Occasional conversation starters are off by default, selected from local phrases and active only with the face visible. No background surveillance.

## Build and checks

The APK includes the exact HTML tested in Chrome. See build-report.txt and SHA256.txt. Run python3 compose.py from v5.1 to assemble the face from the V4 sources. build.sh uses JDK 17, Android SDK 35 platform and Build Tools. Set MARC_JDK, ANDROID_JAR, BUILD_TOOLS and TOOLS (private work folder) as needed. The development key is excluded. Rebuilding with another key requires a separate installation. The browser tests use workspace Playwright Core and Chrome. verify.sh uses this Mac’s temporary build directory. Tests cover the actual Mac model, saved context, trait updates, touch, moods, apology and memory removal. Android service integration needs phone testing.
