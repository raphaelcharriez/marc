# Marc V1 · From Blender to the bench

![Marc](../Marc.png)

**First milestone** — A phone on a stationary mock-up changes four ear lights over Bluetooth. A separate four-wheel chassis accepts a hold-to-drive command and stops on disconnect. Combine them only after both tests pass.

[Wiring and parts](wiring.md) · [Printing and assembly](printing.md) · [App and firmware](software.md) · [Movement experiments](movement.md)

## What stays

Keep the smooth bars, amber face, two light-up ears, one front drive per side, free rear wheels and removable Android phone. The [Blender file](../Marc-V1.blend) is an exterior reference. The visible grille and buttons remain deleted. No dedicated speaker. Leave acoustic paths for the phone.

## What to build in order

| Stage | Build | Evidence needed to move on |
|---|---|---|
| 0 | Print the small lid samples. Mock up the phone and plug in card. | Record clearance, plug depth, camera view and sound with the back closed. |
| 1 | USB-powered head board and LEDs, phone on its internal battery | Both ears follow the phone. Reconnect after a power cycle. Check light spill and heat. |
| 2 | Body on blocks with one driver, two motors and encoders | Correct polarity, reliable counts, motor power cut works with phone disconnected. |
| 3 | Bars mechanically pinned down, weighted dummy head | Record straight, reverse, arc, pivot and braking on each floor. Resolve steering before ordering lift hardware. |
| 4 | Add removable phone cradle, limited yaw and power contacts | No flicker, resets, rubbing or dropped head retention over repeated cycles. |
| 5 | Add instrumented lift joints in a supporting rig | Validate torque, interference, power loss and controlled landing before considering free balance. |

## Decisions still open

The Pixel 4a envelope comes from PIP. Confirm the actual handset, case, port, battery condition and usable screen. Weigh the phone and every module. The printer, nozzle, filament, flooring, target runtime and desired top speed all affect the final parts. Record mass, mounting holes, connectors and wire exits before freezing CAD. The motor, battery, contact and regulator choices are conditional. This folder contains design notes, test prints and a simulation, not production electronics or a validated robot.

The previous idea of magnetic power contacts alone was incomplete. A detachable joint needs mechanical retention, protection against shorts and a path for power while rotating. V1 uses a rotating top plate with a finite internal cable loop. Continuous rotation would require a separately rated rotary connection.
