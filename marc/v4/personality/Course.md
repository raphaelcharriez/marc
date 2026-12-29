# Marc V4.7 · Obstacle course

Open Marc-Course.html in a WebGL 2 browser. No install or network connection needed. Leave the cursor outside the floor to watch Marc navigate around the two posts toward a toy. Try Follow and place the cursor beyond a post. Come here returns to the central ring. Close-up stops roaming for face interaction. Switch off Obstacle course to restore the open floor. Switching resets Marc.

The dashed line shows the planned path to the target. Marc pauses short of the toy. Targets too close to posts are projected outward. Clearance uses a 170 mm circle around the robot origin and 36 mm post radii. The route planner uses a visibility graph with 16 sample nodes around each post. A separate segment check limits movement and rear travel during a sulk. The wide view assumes a known map, flat floor, ideal wheel motion and exact pose. There is no live obstacle detection, edge sensing or real-world safety controller.

The nine seeded 90-second trials in trials.txt report frame rate, energy, minimum extra gap in mm beyond the model circles, number of sampled poses where a full 180 mm retreat was unavailable, and whether Marc returned for attention. Run node coursecheck.cjs in the extracted folder. The browser test and builder require the development workspace. Export saves the selected expression only.
