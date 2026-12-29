# Marc OS 5.0 · Galaxy S23 preview

Start with Marc-Face.html for the desktop face, or transfer Marc-OS.apk to a test phone running Android 12 or later. Open the APK in the phone’s file manager and review Android’s install prompt. This is a locally test-signed build of dev.marc.face. It is not a system image, a release build or a replacement for Android. No root or robot required. No device installation has been performed.

## First five minutes

1. Open in landscape. Tap the top edge to restore the controls after they fade. Tap Type, enter “Call me Raphael” and reopen the app. Ask “What’s my name?” The name and four personality sliders stay locally on this device. Controls → Forget me clears those preferences. The keyboard and speech service may have their own histories.
2. Try “tell me a joke”, “hug”, “dance” and “good night”. Responses are scripted in English. There is no language model, cloud account or background listener. The behavior and touch code is shared with the V4 simulator. Only the face renders here. Motion signals do not control motors.
3. Use Controls to try all 12 expressions. Tap the middle for a boop, stroke across the top third for a purr, or tickle a cheek. Poke five times quickly. Try I’m sorry, or let the sulk expire. On the phone, check that the screen is visible through the bezel before planning a permanent mount.
4. Phone only. Enable Voice if desired, return to the face and tap Speak. The phone handles dictation. Offline recognition is requested but the installed provider may use its network. Speech playback uses the configured Android engine. If unavailable, use Type.
5. Check a color launches the system camera. Fill the image with one color and accept the capture. Marc counts coarse color bins in the returned thumbnail. This is not face or object recognition. Marc saves no image. The external camera app controls its own storage.
6. Find ESP32 requests Bluetooth scan permission only when pressed. It looks for the proposed body service 977e1000-5182-468b-b190-1bb9a73716a3 for up to eight seconds. With no controller, expect a timeout. No pairing, connection, identity verification, writes or drive commands. Denying access leaves the other features available.

## Engineering notes

Java activity + local HTML canvas in Android WebView. The bridge supports only speech, TTS, color capture and a filtered BLE scan. The app has no INTERNET permission. Camera and dictation are system activities. Check speech availability, permissions, app switching, sound, screen timeout and thermal behavior on the actual phone. Browser screenshots are illustrative. Chrome tests cannot establish Android service compatibility.

For a local rebuild use JDK 17 and Android 35 platform and Build Tools. Set MARC_JDK to the JDK home, ANDROID_JAR to the platform android.jar, BUILD_TOOLS to the tools directory and TOOLS to an existing writable private directory for staging and a local debug key. Run bash build.sh from this directory. The default paths are temporary on the development Mac. Preserve your key to upgrade a test install. Never use this development key or password for a release. A differently signed build requires removing the old test install, which clears local memory.

The checked-in asset is ready for build.sh. To regenerate it after changes run python3 compose.py alongside the V4 personality sources. node test.cjs uses the workspace Playwright Core and Chrome for the browser test. Android documentation for review includes [BLE permissions](https://developer.android.com/develop/connectivity/bluetooth/bt-permissions), [speech intents](https://developer.android.com/reference/android/speech/RecognizerIntent) and [camera capture](https://developer.android.com/reference/android/provider/MediaStore#ACTION_IMAGE_CAPTURE).
