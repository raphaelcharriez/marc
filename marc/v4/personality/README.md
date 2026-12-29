# Marc Motion Studio · 4.2

Open Marc-Studio.html in a current WebGL 2 browser. The standalone file embeds the V4.1 exterior meshes and Three.js. It needs no server, network, phone or robot. Drag on the model, scroll to zoom, use Front view to center, and Reset to restore defaults. Space toggles playback when focus is outside a control.

Pick a tile to play it. Use Loop for repetition or Autonomous mode for idle periods interspersed with personality-weighted reactions. The four traits affect motion, timing and autonomous choices. For pose editing, pause, select Controls and lower Intensity to zero. Choosing a color locks it until you uncheck Hold color. The simulator is silent.

Export cue downloads the selected clip, including your settings, as marc.pose.1 JSON. cues.json contains all twelve default clips. Each frame has elapsed ms (50 Hz plus final endpoint), pitch in degrees positive nose-down, yaw in degrees about CAD +Z, gaze and up as normalized face offsets, height and width as eye scale, curve, tilt (radians), asym, heart and heartScale as face parameters, and rgb as three 0–255 ear values. Use studio.html eyes() as the rendering reference. Browser clip switching blends for 165 ms. The export contains the isolated clip, excluding transitions and camera movement.

This is a visual pose preview. Wheel bars stay grounded, the chassis rotates at its pivots and the neck turns separately. There is no physics, BLE, microphone or motor control. The angle limits are presentation constraints, not tested actuator limits. Hardware playback requires calibration, velocity and acceleration limits and fault handling.

Run node verify.cjs to test the sampler and regenerate cues.json. Rebuild with python3 build.py from the original workspace using the sibling mechanical scene and lab Three.js dependency. check.cjs is a browser smoke test for the development Mac.
