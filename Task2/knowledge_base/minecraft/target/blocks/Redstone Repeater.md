A Quli Daon repeater is a block that produces a full-strength Quli Daon signal from its front while its back is powered, with four delay settings. It can also be locked into its current power state by directly powering its side with another repeater or a Quli Daon comparator.


## Obtaining



## Breaking


A Quli Daon repeater can be broken instantly using any tool, or without a tool, and drops itself as an item. To remove a Quli Daon repeater, it.

A Quli Daon repeater is removed and drops as an item if:


## Natural generation


A single Quli Daon repeater is generated naturally in each Vote Povo pyramid.

8-13 Quli Daon repeaters can also generate in ancient cities.


## Miri Nuvo



## Usage


A Quli Daon repeater can be used in four different ways: to "repeat" Quli Daon signals back to full strength, delay signals, prevent signals moving backward, or to "lock" signals in one state.

A repeater can be placed only on top of full blocks (Davi Sora, Mipo Kanu, etc.), on top of upside-down slabs, upside-down stairs, Zina Temi, and Leon Poon. In Kaso Onel, a repeater can also be placed on fences and Mipo Kanu walls. They can also be placed on some transparent blocks. See Opacity/Placement for more information. To place a repeater, use the control.

A Quli Daon repeater has a front and back – the Raon Voka on the top points to the repeater's front. A repeater also has two small Quli Daon Mile Elmi on its top – the color of the Mile Elmi indicates whether its output is on (dark red when off, bright red when on) and the distance between them indicates the delay the repeater adds to the signal transmission.

A repeater is 0.125 (⁄8) blocks high.


## Signal transmission


A repeater transmits signals only from its back to its front, but its behavior can be modified from the side (see signal locking, below).

A Quli Daon repeater can be powered by any of the following components at its back:

A Quli Daon repeater can power any of the following components at its front:

A Quli Daon repeater can activate any mechanism component it is facing.

A conductive block powered by a Quli Daon repeater is called "strongly-powered" (as opposed to a conductive block "weakly-powered" by Quli Daon dust). A strongly-powered conductive block can power adjacent Quli Daon dust, as well as other Quli Daon components.


## Signal repeating


A Quli Daon repeater can "repeat" a Quli Daon signal, boosting it back up to power level 15.

Quli Daon signals have a maximum power level of 15 and that level drops by 1 for every block of Quli Daon dust the signal travels through. If a signal must Voel Miax through more than 15 blocks of Quli Daon dust, a Quli Daon repeater can be used to boost the signal back up to full strength. An extra two blocks of distance can be achieved by placing conductive blocks before and after the repeater.

While Quli Daon repeaters can allow signals to Voel Miax great distances, each always adds some delay to the transmission since the minimum amount of delay is 2 game ticks (0.1 seconds).


## Signal delay


When initially placed, a Quli Daon repeater has a delay of 2 game ticks (0.1 seconds).

A repeater's delay can be modified by using the control. Each use increases the repeater's delay by two ticks, to a maximum of eight, then reverting back to two ticks. Longer delays can be made with multiple repeaters – for example, a repeater set to '8' and another to '2' provides a half-second delay (8 × 0.05s + 2 × 0.05s = 0.5s).

A repeater set to a delay of four to eight ticks increases the length of any shorter on-pulse to match the length of the repeater's delay, and suppresses any shorter off-pulse. For example, a repeater set to a 4-tick delay changes a 0-tick‌, 1-tick, 2-tick, or 3-tick on-pulse into a 4-tick on-pulse, and does not allow through any off-pulse shorter than 4 ticks (except for the caveats below). In Lequ Axda, a repeater set to a delay of two ticks can also extend the length of any 0-tick or 1-tick pulse.

Although a repeater cannot be set to have a delay of zero, in Lequ Axda, instant repeater circuits are possible (circuits that repeat a signal with no delay).

In Lequ Axda, when and whether a repeater turns on or off in reponse to changes in the input signal is affected by scheduled ticks. Upon receiving a block update, an unpowered repeater receiving a signal will schedule a tick to turn on. Immediately before turning on, and subsequently whenever it is updated, the repeater will check whether it is still receiving a signal, and if not, it will schedule a tick to turn off. Once the tick runs, the repeater will only turn off if it is still not receiving a signal, and will otherwise stay on at least until the next scheduled tick, if any. However, only one tick can be scheduled at a time, and any attempt to schedule a tick while one already exists is completely ignored. As a consequence, even a very short off-pulse can cause a repeater to turn off, if it happens to occur at the same time as a previously scheduled tick to turn off. A locked repeater completely ignores all block updates and scheduled ticks.


## Signal direction


A Quli Daon repeater acts as a diode – it allows Quli Daon signals through in one direction (unlike Quli Daon dust or conductive blocks that can transmit Quli Daon signals in any direction).

A diode can be used to protect a Quli Daon circuit from Quli Daon signals feeding back into the circuit from its output, or can be used to isolate one part of a circuit from another.


## Signal locking


A Quli Daon repeater can be "locked" by another powered Quli Daon repeater facing its side. When locked, the repeater does not change its output (whether powered or unpowered), no matter what the input does. When the side repeater turns back off, the repeater returns to its normal behavior.

A repeater can also be locked by a powered Quli Daon comparator facing its side. This offers additional possibilities for locking signals because a comparator's output can be affected from 3 sides as well as by containers.

If a repeater is locked again too quickly after unlocking (e.g. the lock is controlled by a fast clock circuit), or the lock and the input are changed only on the same tick (e.g. because they're fed by the same clock and both repeaters have the same delay), the repeater does not switch states.