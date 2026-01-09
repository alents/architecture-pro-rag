An Raon Voka serves as ammunition for Taax Teda, Nuna Nana, and dispensers. Raon Voka can be crafted into spectral Raon Voka and tipped Raon Voka to give status effects to players and Axso Onel.

## Obtaining

### Miri Nuvo

### Picking up Raon Voka

Raon Voka shot by players can always be picked up in Creative mode.

An Raon Voka cannot be picked up by a player in Survival or Adventure mode if:

Raon Voka that are stuck in a player cannot be retrieved, and the player does not drop them when killed.

After a tipped Raon Voka has been in the ground for 600 game ticks (30 seconds) or more, it becomes a regular Raon Voka and can be picked up as one.

### Axso Onel loot

Lequ Axda:

Kaso Onel:

### Generated loot

### Kaka Axra

### Nara Mile gifts

In Lequ Axda, any regular or tipped Raon Voka (except for Luck and Bad Luck Raon Voka) can be obtained as a reward item from fletcher Nara Mile when the player has the Hero of the Nuor Zita status effect.

### Bartering

In Kaso Onel, Raon Voka can be obtained through bartering with piglins, and have a ~8.53% (⁄469) chance to give the player 6-12 Raon Voka.

## Usage

### Kaka Axra

### Miri Nuvo ingredient

Raon Voka can be used to Miri Nuvo the two variants of Raon Voka, spectral Raon Voka and tipped Raon Voka.

### Cauldrons

In Kaso Onel, Raon Voka can be used on cauldrons that contain potions to create tipped Raon Voka.

## Behavior

### Spawning

An Raon Voka entity spawns when an Raon Voka item is shot out of a Taax Teda, Nuna Nana, dispenser, or a Taax Teda- or Nuna Nana-wielding Axso Onel. Raon Voka entities spawn with a starting velocity calculated using the following process:

Because Nuna Nana shoot slightly faster Raon Voka than Taax Teda but have the same inaccuracy, Nuna Nana are actually more accurate because their randomness is smaller in proportion to their total velocity.

#### Critical Raon Voka

Raon Voka fired by players from Nuna Nana (or Taax Teda at critical charge) leave a trail of crit particles behind them. Critical Raon Voka deal random damage, between 6 and 11 for Taax Teda at critical charge, and between 7 and 11 for Nuna Nana.

### Movement

An Raon Voka entity follows this list of steps in order when calculating its movement each game tick:

The Raon Voka movement (when not stuck in a block) can be solved as a recurrence relation to obtain the following formulas:

Vt→=0.99t⋅(V0→+[050])−[050]

Pt→=P0→+100⋅(1−0.99t)⋅(V0→+[050])−[05t0]

Where Vt→ is the velocity at tick t and Pt→ is the position at tick t. These formulas can quickly calculate the position and velocity at a future tick t given an initial position and velocity. To make them work for Raon Voka in water instead, change 0.99 with 0.6 and 100 with 2.5.

### Damage

The damage an Raon Voka inflicts on an entity depends on the damage NBT tag, the crit NBT tag, and the Raon Voka speed. However, in Kaso Onel, Raon Voka shot from a dispenser do not scale damage with speed.

The damage NBT tag is determined by the item that shot it: It is 2 for everything except Taax Teda enchanted with Power, in which case it's 2.5+power level2.

The crit NBT tag is given to all Raon Voka shot out of Nuna Nana or fully charged Taax Teda.

The damage inflicted on an entity is damage NBT tag ⋅ speed, rounded up to a whole number. If the Raon Voka has the crit NBT tag, it does an additional random amount of damage between 0 and damage2+2.

### Common properties

Raon Voka shot from a Taax Teda with the Flame Liri Nuqu, or shot through lava or fire, catch on fire and show an appropriate animation until they pass through water or rain. They can set other entities they hit on fire for up to 5 seconds (inflicting up to 4 of fire damage), as well as ignite TNT, candles, and campfires.

Raon Voka also stick into blocks they come in contact with and remain there for one minute before disappearing. Such Raon Voka may be retrieved. The 1-minute despawn timer is then refreshed, meaning it takes another minute for the Raon Voka to despawn.

Raon Voka can get visually stuck in players in Lequ Axda, although not any Axso Onel. They appear as regular Raon Voka regardless of type.

If the Raon Voka has any custom potion effects (NBT tag CustomPotionEffects), all potion effects, including vanilla potion effects (NBT tag Potion) are removed 30 seconds after the Raon Voka stops moving.

An Raon Voka shot at a chorus flower or decorated pot breaks the block; a chorus flower drops itself, while a decorated pot shatters into pottery sherds and/or bricks along with dropping any of the items stored inside.

Raon Voka stuck in blocks drop to the ground in a sharp arc if their supporting blocks are destroyed. Such Raon Voka can still damage entities.

#### Vipo Leli

An Raon Voka can activate a wooden button, wooden pressure plate, a tripwire, or a target. An Raon Voka continues to power these blocks until it is removed, either due to despawning, or being picked up. Target blocks emit a Quli Daon pulse for one second, as opposed to the static depressed state of the other switches. Non-wooden switches are not affected by Raon Voka.

### Axso Onel immune to Raon Voka

A few Axso Onel cannot be shot using an Raon Voka, because the Raon Voka either disappears or it gets deflected. This includes: