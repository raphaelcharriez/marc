# Robot Core 6.1 · Dashboard

Open **Start Marc.command** in Finder on the Mac. Leave Terminal open. The dashboard is at http://127.0.0.1:17851/dashboard and **Open face** launches Marc in another tab. If V6.0 is still running, stop that Terminal session with Control-C first. The dashboard needs the server. Opening the HTML file by itself will not work.

## Try it

1. In the face tab choose Type and ask “What should we do this weekend?” Return to the dashboard to see the model time, expression and event source. The chart displays up to 20 successful replies from the last 50 events. Mean latency is model time over all successful calls this session, excluding client and network time.
2. Change a personality slider. Other V6.1 preview tabs in the same browser profile receive it through browser storage. Tell Marc “Remember that my bicycle is called Waffle” and expand Saved notes. Removing a note asks for confirmation. Edits affect the Mac browser only. The expression is the last reported by a local face tab, which may have since closed.
3. Export session downloads a JSON snapshot containing counters, last phone status and recent event metadata. It excludes raw prompts, responses, pairing credentials and note contents. The Mac server resets the counters and latest phone sample on restart. Exports may contain device information. Keep them private.
4. For the S23 use the V6.1 test APK and [Wi-Fi instructions](Pairing.md). Use **Start WiFi.command** instead of the Mac-only launcher. Visit the dashboard URL on the Mac. Under Controls → Robot Core activity on the phone, tap Send snapshot. Optionally attach status to AI questions for this session. No continuous upload. The Mac checks its own server every four seconds while visible. Phone samples are marked stale after two minutes. Each sample reports battery percentage, battery sensor temperature, plugged state, current base expression, note count and Bluetooth scan permission. This is not a CPU temperature reading.
5. Camera and speech use external system activities. The dashboard describes how access works and cannot change Android permissions. The hardware panel has no ESP32 data until firmware integration. Pip has no client in this version. There is no actuator control.

## Verification

The dashboard screenshot is from a Mac test session with actual model timings. Phone tests used a synthetic HTTPS snapshot on loopback. No real phone, battery measurement or household network connection was tested. The dashboard is served on loopback only. Use a trusted local machine. Avoid exposing the port or exporting local pairing files.

The included client, server and build scripts use the existing workspace layout. See Pairing.md for build dependencies. bash verify.sh runs the local Mac and Chrome tests using the development Mac paths. The signed APK includes the same face asset as the browser preview.
