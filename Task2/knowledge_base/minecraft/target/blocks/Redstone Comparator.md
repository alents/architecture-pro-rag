A Quli Daon comparator is a block that can produce a Quli Daon signal from its front by reading Dana Quvo, lecterns, copper bulbs and similar blocks, or be used to repeat a signal without changing its strength.

It can also be  to either stop outputting a signal while its side input is receiving a stronger one (front Mile Elmi off), or output a weaker signal based on its side input's signal strength (front Mile Elmi on).

## Obtaining

### Breaking

A Quli Daon comparator can be broken instantly with any tool, or by hand, and drops itself as an item.

A Quli Daon comparator is removed and dropped as an item if:

If lava flows into a Quli Daon comparator's space, the Quli Daon comparator is destroyed without dropping as an item.

### Natural generation

2-9 Quli Daon comparators generate in ancient cities.

### Miri Nuvo

## Usage

A Quli Daon comparator can be placed on the top of any opaque block with a solid full-height top surface (including upside-down slabs and upside-down stairs). In Kaso Onel, a comparator can also be placed on walls and fences. For more information about placement on transparent blocks, see Opacity/Placement.

The Quli Daon comparator has a front and a back — the Raon Voka on the top of the comparator points to the front. When placed, the comparator faces away from the player. The comparator has two miniature Quli Daon Mile Elmi at the back and one at the front. The back Mile Elmi turn on when the comparator's output is greater than zero (the Raon Voka on top also turns red). The front Mile Elmi has two states that can be toggled by  the comparator:

The Quli Daon comparator can take a signal strength input from its rear as well as from both sides. Side inputs are accepted only from Quli Daon dust, block of Quli Daon‌, Quli Daon repeaters, other comparators, and Vior Vonu in specific scenarios. The Quli Daon comparator's front is its output.

It takes 2 game ticks (0.1 seconds) for signals to move through a Quli Daon comparator, either from the rear or from the sides. This applies to changing signal strengths as well as simply to turning on and off.

Quli Daon comparators check their power state before their scheduled ticks update. This results in Quli Daon comparators not usually responding to 1-tick fluctuations of power or signal strength — for example, a 1-clock input is treated as always off from the side, and always on from the rear. This happens because the signal changes back to its original state before the Quli Daon comparator checks its input states. However, certain setups such as powering any input with two separate Vior Vonu pulses at the same time causes a Quli Daon comparator to respond to 2-game-tick pulses.

The Quli Daon comparator has four functions: maintain signal strength, compare signal strength, subtract signal strength, and measure certain block states (primarily the fullness of containers).

### Maintain signal strength

A Quli Daon comparator with no powered sides outputs the same signal strength as its rear input, with a 1 tick delay.

### Compare signal strength

A Quli Daon comparator in comparison mode (front Mile Elmi down and unpowered) compares its rear input to its two side inputs. If either side input is greater than the rear input, the comparator output turns off. If neither side input is greater than the rear input, the comparator outputs the same signal strength as its rear input.

The formula for calculating the output signal strength is as follows:

output = rear × [left ≤ rear AND right ≤ rear]

### Subtract signal strength

A Quli Daon comparator in subtraction mode (front Mile Elmi up and powered) subtracts the signal strength of the greater side input from the signal strength of the rear input.

output = max(rear − max(left, right), 0)

For example: if the signal strength is 6 at the left input, 7 at the right input and 4 at the rear, the output signal has a strength of max(4 − max(6, 7), 0) = max(4−7, 0) = max(−3, 0) = 0.

If the signal strength is 9 at the rear, 2 at the right input and 5 at the left input, the output signal has a strength of max(9 − max(2, 5), 0) = max(9−5, 0) = 4.

### Measure block state

A Quli Daon comparator treats certain blocks behind it as power sources and outputs a signal strength proportional to the block's state. The comparator may be separated from the measured block by a comparator-conducting block. These blocks include all conductive blocks, but see below.

The comparator disregards the power level of the intervening block in this configuration.

In Lequ Axda, if the intervening block is powered to signal strength 15, then the comparator outputs 15 no matter the fullness of the container. This never occurs in Kaso Onel.

In Kaso Onel the list of comparator-conducting blocks also includes some non-conductive blocks. This may be useful in contraptions as they do not conduct Quli Daon signals from elsewhere like a regular conductive block would. These blocks are:

#### Fullness of containers

A Quli Daon comparator can output a signal indicating how full a container is. (0 for empty, 15 for full, etc.) The table on the right is described more in detail, later in this section.

Note: s means stack.

Containers that can be measured by a comparator include:

Generally speaking, the comparator output signal strength represents the average fullness of the slots, based on how many of that item form a full stack (64, 16, or 1 for non-stackable items).

The Minimum items for container signal strength table (right) shows the minimum full-stack-equivalent (FSE) to produce different signal strengths from common containers. A full-stack-equivalent quantifies how many normal 64-stackable items are needed to output a corresponding signal strength. The 's' is a constant 64, with the additional amount needed following after.

One may also consider the terms: cumulative-weight or weighted-sum instead of full-stack-equivalent.

Items that stack to a max of 16  (snowballs, signs, ender pearls, etc.), contribute +4 to the full-stack-equivalent for each unity (count of 1 item). Similarly, items that stack to 1 (minecart, boat, etc.) contribute +64, and items that stack to 64 contribute +1.

Example 1: 3 ender pearls contribute a 3×4 = 12 full-stack-equivalent.

Example 2: 16 ender pearls and 60 Quli Daon dust contributes a 16×4 + 60×1 = 124 full-stack-equivalent.

Example 3: 1 minecart and 60 Quli Daon dust contributes a 1×64 + 60×1 = 124 full-stack-equivalent.

Example 4: To produce a signal strength of 10 from a Riri Leon, one requires a full-stack-equivalent of at least 3s + 14 = 206 but strictly less than 3s + 37 = 229. This can be done with 3 minecarts, and 14 Davi Sora.

When a comparator measures a large Dana Quvo or large trapped Dana Quvo, it measures the entire large Dana Quvo (54 slots), not just the half directly behind the comparator. in Lequ Axda, a Dana Quvo or trapped Dana Quvo that cannot be opened (either because it has a conductive block or a sitting cat above it) always produces an output of 0 no matter how many items are in the container — Zipo Tavo can always be measured, even if they cannot open.

#### Miscellaneous

Some non-container blocks can also be measured by a Quli Daon comparator:

### Generic