# Robot Core 6.1 · Marc client

## Try it now on the Mac

Open **Start Marc.command** in Finder from the extracted folder. Leave Terminal open and visit http://127.0.0.1:17851/dashboard  if the browser has not opened. Press Control-C to stop. This launcher listens only on the Mac. It requires the Mac’s installed Swift toolchain, Python 3 and an available Apple Foundation Models language model. Marc-Face.html opened by itself runs the scripted preview.

1. Tap Type and say “Remember that my bicycle is called Waffle”. Then ask “What did I name my bicycle?” Both operations run locally.
2. Ask “What could I do with my bicycle this weekend?” Robot Core generates a short answer and selects an expression.
3. Check Controls → Robot Core activity. The counters are session totals. The optional [Mac stats](http://127.0.0.1:17851/stats) show aggregate events, model time and request payload bytes on demand. Neither counter is a battery measurement.
4. Stop the helper while keeping the page open. Ask for a joke. A failed request falls back to the scripted face and the next question can try again. Reopen the helper to resume. Repeated submissions while busy do not queue inference.

## Optional phone setup

The test APK targets Android 12+ and uses the same application ID and development key as 5.1. No phone installation was performed. A matching signature allows an update. Keep existing notes backed up before uninstalling. The app starts in scripted mode. No motion commands are implemented.

For Wi-Fi use a trusted private network. Stop the Mac-only launcher first. Run **Start WiFi.command**, enter the Mac’s private IPv4 address from Network settings and leave the terminal open. It serves both the Mac preview and an additional HTTPS endpoint bound to that address on TCP 17852. Don't expose this port to the internet. The Mac must be awake.

The launcher generates a personal profile at `~/Library/Application Support/MarcCore/Marc-pair.json`. Use Finder → Go → Go to Folder to open that directory. Transfer only **Marc-pair.json** privately to your own S23. Never share the profile, export key.pem or send the entire directory. The profile contains a bearer credential. In Marc OS choose Controls → Import Wi-Fi profile, select the file you created and then enable Robot Core. Send a question. Import only stores settings and does not establish reachability. Confirm a reply and the request counter. Remove the transferred copy when finished.

The app uses the supplied certificate as the trust anchor for that endpoint, checks certificate validity and uses normal HTTPS hostname verification. No remote motor endpoint exists. Disconnect Wi-Fi removes the app profile and disables AI. Stop the server and move the private profile out of the directory before restarting to generate new credentials if the profile is compromised or the 180-day certificate expires. A new Mac IP also requires reimport. The optional USB development fallback with no Wi-Fi profile uses `adb reverse tcp:17851 tcp:17851` on a trusted authorized development link.

## What happens locally

The phone handles touch, blinking, scripted expressions, color sampling, explicit notes and speech service integration. Recognition and speech synthesis may use a provider’s network. There is no always-on microphone or video streaming. Name, notes and traits use local storage. Forget me clears them separately from Wi-Fi credentials. AI context includes the last four AI exchanges in memory. Each installation keeps separate notes. Background animations are skipped while the document is hidden. While visible, basic idle rendering is throttled relative to gestures.

Only a question routed to AI sends a versioned conversation.request with a unique ID, selected name, notes, personality, recent chat and latest text. Conversation content is not logged by the helper. It runs one local model job at a time, rejects the last 128 duplicate IDs and returns text and mood. Failures, busy responses and timeouts use a local fallback. No polling, cloud model account or automatic resubmission. Connection loss can take up to about 34 seconds to time out. The model runs as a separate process per request. It can be inaccurate or repetitive.

## Verification and next measurements

Run bash verify.sh in the development workspace for Chrome, local model and temporary loopback certificate tests. Tests cover touch, personality, note storage, suppression of idle requests, replies, simulated outage, recovery, invalid credentials and duplicate events. No Wi-Fi interface was opened for these tests. A real phone test remains necessary for Android service behavior, coverage, latency, heat and battery. Record results in phone-trials.csv. Repeat comparable runs at fixed brightness, ambient temperature and network conditions on the same phone, unplugged and outside the enclosure. Keep the screen awake consistently. Report percentage-point changes and request counts separately. Comparing scripts to the Mac measures the extra cost of network AI over a scripted baseline, not savings versus a phone-hosted model.

Rebuild the face with python3 compose.py in v6 with the adjacent V4 personality scripts. For bash build.sh use JDK 17, Android SDK platform and Build Tools 35. Set MARC_JDK, ANDROID_JAR, BUILD_TOOLS and TOOLS as needed. Local test signing keys and credentials are excluded. The workspace tests expect Playwright Core in lab/node_modules and Chrome installed.
