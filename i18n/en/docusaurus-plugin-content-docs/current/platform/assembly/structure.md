---
sidebar_position: 3
title: Structure assembly
---

# Structure assembly

The structure is assembled from the bottom up, level by level. Each level can be shown on its
own with the **L1**, **L2**, **L3** buttons under the [3D model](./overview.md).

The battery and the Raspberry Pi stack are separate subassemblies. It is convenient to build them
in advance: [Battery assembly](./battery.md), [Raspberry Pi stack assembly](./raspberry-pi.md).

In the pictures, what is already assembled is grey and the parts of the step are black. A dashed
line is the axis along which a part is installed. The box lists the fasteners for the step and their
quantity. Pictures 2, 3 and 5 show the chassis from below.

## 1. Making the plates

The plates are made from ready-cut A5 plywood blanks (210×148 mm): L1 is 6 mm, L2 and L3 are 3 mm.
Holes are marked out with a paper template.

1. Download the [drill templates](pathname:///files/kpi-rover-drill-templates.pdf). The file has
   three A4 sheets, one per plate. They are 1:1 Fusion drawings.
2. Print at **100 %** scale: choose "Actual size" in the print settings and turn off
   "Fit to page".
3. Check the scale with a ruler: both scales on the sheet, the horizontal one at the top and the
   vertical one on the left, must be exactly 100 mm. If not, change the print settings.
4. Cut the template along the plate outline. Place it on the **top** face of the plate, align it
   to the corners and fix it with masking tape.
5. Punch the centre of every cross with an awl or centre punch.
6. Remove the template and drill the holes. Diameters are given by the dimensions on the drawing
   and in the **Holes** line under the plate, together with the number of holes of each diameter.
7. **Slots and wire passages.** The slot in L1 and the groups of overlapping Ø10 holes (L2, L3)
   are wire passages. Drill Ø10 at every cross, cut out the bridges with a jigsaw and clean up
   with a needle file.
8. Mark each plate's name (L1, L2, L3) in pencil on its top face.

## 2. L1: brackets on the plate

![Step 2](/img/assembly/structure/2-brackets.png)

The motors come assembled with the bracket and wheel. Before this step, remove the wheel with the
hub and the motor from the bracket; keep the fasteners, you will need them later.

Fix each bracket under the plate with four M3×12 countersunk screws and M3 nuts. The screws go in
from the top of the plate; tighten them until the head sinks into the plywood flush with the
surface. The bracket wall with the shaft hole faces the long edge of the plate.

## 3. L1: motors

![Step 3](/img/assembly/structure/3-motors.png)

Insert the motor into the bracket from the middle of the plate, shaft outward, and fix it with six
M3×5 screws. Do not use longer screws: the thread in the motor face is only 3.6 mm deep.

## 4. L1: wheels

![Step 4](/img/assembly/structure/4-wheels.png)

Push the hub onto the shaft and tighten the M4×4 set screw on the flat of the shaft. Fix the wheel
to the hub with the M4×10 screw.

## 5. L1: battery pack

![Step 5](/img/assembly/structure/5-battery.png)

Build the battery pack following [Battery assembly](./battery.md).

Fix the case under L1 with four M3×12 countersunk screws. The screws go in from the top of the
plate into the inserts, heads flush with the plate.

## 6. L1: electronics

![Step 6](/img/assembly/structure/6-electronics.png)

The boards on L1 stand on M3×10 plastic standoffs. The standoffs are not screwed in: their
threaded stud (8 mm) is pushed into a Ø3 hole in the plywood and glued with superglue. The stud
sticks out 2 mm under the plate.

1. Screw the standoffs to the board with nylon M3×5 screws: four for each L298N and four for the
   chassis controller.
2. Put a drop of superglue into the standoff holes, insert the board with its standoffs and press
   for a few seconds. This way the standoffs exactly match the board holes.
3. Let the glue set before connecting wires.

## 7. L1: SPL-82 and toggle switch

![Step 7](/img/assembly/structure/7-power.png)

1. Place the **SPL-82** with its outputs (eight levers) towards the nearest long edge of the plate
   and its inputs towards the controller, and fix it with two Ø2×10 self-tapping screws through its
   mounting ears into the Ø1 holes in the plate.
2. Insert the **toggle switch** into the Ø12 hole in the middle of the short edge of the plate and
   tighten the nut. The two Ø10 holes on either side of it are for wires.

:::warning
Route and connect the wiring on L1 ([Wiring](./wiring.md)) **before** installing plate L2: after that, access
to it is limited.
:::

## 8. L1–L2 columns

![Step 8](/img/assembly/structure/8-columns.png)

Install four M3×50 male-female standoffs in the corners of L1. They are fixed from below with
M3×12 countersunk screws (corner holes), heads flush with the bottom face of the plate.

## 9. L2: plate with the Raspberry Pi stack

![Step 9](/img/assembly/structure/9-l2.png)

1. First build the Raspberry Pi stack on plate L2 following [Raspberry Pi stack assembly](./raspberry-pi.md).
   The stack screws go in from below the plate, so this cannot be done after L2 is installed.
2. Put plate L2 on the L1–L2 columns: the M3×50 standoff threads pass through the corner holes of
   L2. Screw plastic M3×50 female-female standoffs on top; they also clamp the plate. Screw plastic
   M3×30 male-female standoffs into them. Tighten the nylon standoffs by hand.
3. Route the power wires from L1 through the Ø10 holes in plate L2.

## 10. L3: LiDAR

![Step 10](/img/assembly/structure/10-lidar.png)

1. Screw the LiDAR to plate L3 with four M2.5×6 screws from below (Ø2.5 holes).
2. Route the LiDAR cable through the shaped slot.

![Step 10b](/img/assembly/structure/11-l3.png)

3. Put L3 on the M3×30 standoffs and fix it from the top with four M3×12 screws.
