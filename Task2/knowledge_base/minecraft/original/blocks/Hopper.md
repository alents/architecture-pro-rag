A hopper is a low-capacity storage block that can be used to collect item entities directly above it, as well as to transfer items into and out of other containers. A hopper can be locked with redstone power to stop it from moving items into or out of itself.

## Obtaining

### Breaking

A hopper drops itself and its contents if mined with a pickaxe. Using any other item to mine a hopper drops only its contents.

### Crafting

A hopper can be crafted from a chest and 5 iron ingots.

### Natural generation

Hoppers generate above barrels in the trial chambers.

## Usage

A hopper can be used as a container, as a crafting ingredient, and as a redstone component.

A hopper has an "output" tube at its bottom that can face down or sideways and provides a visual indication of which block the hopper is set up to drop its items into, if that block has an inventory. To place a hopper, use the  control while aiming at the surface to which its output should face (Hoppers do not orient themselves automatically). To place a hopper directly on the face of an already interactable block, the player can  while placing the hopper. Attempting to place a hopper aimed on the bottom face of a block instead faces downward. With some blocks, such as the furnace and brewing stand, the hopper has multiple uses. A hopper does not change direction after placement, and it is not attached to the container it faces; the container can be removed or replaced, and the hopper remains unchanged.

Hoppers cannot be moved by pistons.‌ Despite not having a full top surface, a few redstone components that require a support can be placed on top of hoppers (but not on their sides).

### Container

A hopper can be used as a container and has 5 slots of inventory space.

To open the hopper GUI,  it. To move items between the hopper inventory and the player inventory or hotbar while the hopper GUI is open, drag or shift-click the items. To exit the hopper GUI, use the Esc key, B button or circle button, depending on the device.

By default, the GUI of a hopper is labeled "Item Hopper". A hopper's GUI label can be changed by naming the hopper in an anvil before placing it, or, in Java Edition, by using the data command (for example, to label a hopper at (0,64,0) "Steve's Hopper", use /data merge block 0 64 0 {CustomName:'"Steve's Hopper"'}).

In Java Edition, a hopper's GUI can be "locked" (or subsequently unlocked) by setting the hopper's lock tag with the data command. If a hopper's lock tag is not blank, the hopper cannot be accessed except by players holding an item that matches the item predicate in the lock tag. For example, to lock a hopper at (0,64,0) so that only players holding an item named "Steve's Key" can access the hopper, use /data merge block 0 64 0 {lock:{components:{"custom_name":"Steve's Key"}}}.

### Crafting ingredient

### Redstone component

While a hopper is not powered by redstone signals, it operates with three functions:

A hopper first attempts to push any items inside it. Afterward, it checks if the block above it is a type of container. If so, it attempts to pull from it. Otherwise, the hopper attempts to collect item entities. Notably, hoppers can push to and pull from other hoppers, forming hopper pipes or hopper chains, which allow transporting items across several blocks and are further discussed below.

#### Redstone signals

When a hopper receives a redstone signal, all three of its functions stop: in this situation the hopper is locked/disabled. Once the hopper loses power, its activity resumes as it goes back to being unlocked/enabled. Depowering a locked hopper does not affect its cooldown time. Therefore, unlocking a hopper that was not already in cooldown results in it starting to pull, push, or collect items as soon as it gets ticked.

In Bedrock Edition, the hoppers can only be locked on the input/consume redstone tick (C-tick).

While a locked hopper does not push or pull/collect items, it may still receive items from droppers, crafters and other hoppers, and may have its items pulled out by another hopper beneath it. Hence, the item flow in a horizontal hopper pipe may be stopped by locking just one of the hoppers, but stopping a vertical hopper pipe requires locking two adjacent hoppers at the same time, such that both the pushing of the top one and the pulling of the bottom one are stopped.

A hopper does not output any redstone signals by itself, but its fullness can be read using a redstone comparator, which needs to be placed next to it and facing away from it. An empty hopper outputs a signal strength of 0 and a completely full hopper outputs a signal strength of 15. Notably, a single stackable item (16 or 64) outputs a signal strength of 1 and a single non-stackable item outputs a signal strength of 3. A table with all signal strengths can be found in the comparator article.

In Java Edition, if the hopper being read is part of a horizontal hopper pipe, the comparator can individually read each item passing through the chain, because items are pushed through the hoppers one by one at a speed that is manageable by the comparator. If there is an uninterrupted stream of items, the comparator does not switch off in between items. On the other hand, in a vertical hopper pipe, some of the hoppers may never produce a reading above 0, even with a continuous stream of items, because pushes and pulls both occur in the same game tick: The hoppers' items get pulled out a single game tick after they're pushed in and this isn't measurable by a comparator, because comparators need measurements lasting at least 2 game ticks (0.1 seconds, barring lag) to produce a reading.

#### Collecting items

A hopper collects items dropped on top of it if the space above the hopper is occupied by a non-storage block or block with block tag #does_not_block_hoppers‌, as well as items landing inside the hopper block itself, regardless of the block above. Items are gathered from the entire 1 block space above the hopper, meaning that items sitting on partial blocks such as soul sand directly above a hopper can be collected. It is also possible for a hopper to collect items from inside a full, solid block, a situation that might come from items rising up through solid blocks or being summoned.‌ Item entities are not collected when they are outside of the collection area however; for example, items on top of a stone block directly above a hopper are not collected. Collected items are placed in the leftmost empty slot of a hopper's inventory.

If there are multiple dropped items above the hopper, the hopper collects them in the order they entered the chunk containing the hopper. This can be observed by pushing items onto a locked hopper from an adjacent chunk: regardless of which item lands first, the hopper will always collect the one that entered the chunk the earliest.

Hoppers usually check for dropped items every game tick and they can collect items even before they are picked up by a player or destroyed by lava. However, in Bedrock Edition hoppers have a "collection cooldown" time. After collecting an item (or stack of items), a hopper waits 8 game ticks (0.4 seconds, barring lag) before attempting to collect again.

Hoppers collect groups of items all at once rather than collecting them as single items one at a time. As a result, hoppers can collect item entities much faster than they can pull items from a container. Pulling from a moving minecart with chest or minecart with hopper is even slower, since the minecart is not always above the hopper.

#### Pushing and pulling items

A hopper with a storage container above it (such as a furnace, chest, dropper, composter, or another hopper) attempts to pull from the container instead of checking for floating items above it, and hence can not collect dropped items. A hopper always tries to push or pull items using the leftmost available slot. When a hopper is removing items from a chest, the items disappear from left to right. Similarly, when filling up a chest, the chest fills up from left to right. Hoppers prioritize pulling from the first slot of a container over pulling into the first hopper slot. If a hopper has stone in its first slot and nothing in its second while the container it is pulling from has chicken in its first slot but stone in the second, the hopper pulls the chicken from the first slot of the container into its empty second slot. However, if the hopper is unable to pull the chicken, such as if all slots are filled with stone, the hopper pulls the stone from the second slot of the container instead. Similarly, hoppers prioritize pushing from their first slot over pushing into the first slot of a container. If a hopper has stone in its first slot and chicken in its second while the container it is pushing to has chicken it its first slot but stone in the second, the hopper pushes stone from its first slot into the second slot of the container.

In Java Edition, the checks done by a hopper while pulling generally require less processing than the checks done by a hopper attempting collection. Therefore, a chain of hoppers topped with composters, storage containers, or full blocks (keep in mind that full blocks do not prevent hoppers from checking if there are minecarts with chests or minecarts with hoppers above them) rather than air/non-full blocks has better performance and lower potential for processing lag.  The performance improvement achieved is correlated with the number of storage slots the container has - for example a dropper will have better performance than a barrel. The single best block for performance is the composter. In Bedrock Edition, a chain of hoppers with air or non-container blocks on top has better performance than a chain of hoppers topped by container blocks. This may be because, even though hoppers with containers on top do not check for items, they do check for hopper-minecarts and chest-minecarts to pull from, and that involves scanning the chunk entity list.

Item pushes and pulls are processed in the same game tick, but pushes are processed before pulls. In the schematic, the empty hopper first pulls an item from chest A as it cannot push anything into chest B. After the cooldown, the hopper first pushes its item into chest B before pulling another item from chest A, both pushing and pulling in the same tick, and the process repeats. The hopper stops pulling when A is empty, and stops pushing when B becomes full.

Hoppers also have a "transfer cooldown" time. After pulling and/or pushing items, a hopper waits 8 game ticks (0.4 seconds, barring lag) before pulling or pushing again (a transfer rate of 2.5 items per second, barring lag). In Bedrock Edition, when an item is pushed into an empty hopper (a player manually placing the item in the hopper does not count), it starts an 8-game-tick cooldown period. In Java Edition, when an item is pushed into an empty hopper, the cooldown of that hopper lasts 7 game ticks (0.35 seconds, barring lag) instead. In Bedrock Edition, the transfer cooldown and the collection cooldown are independent of each other.

#### Bee nests and beehives

Normally, hoppers do not attempt to collect items when a solid block is placed on top of them. However, hoppers attempt to collect items when bee nests and beehives are placed on top of them. This allows hoppers to collect honeycomb when bee nests and beehives are sheared by the player or a dispenser. If a dropper or dispenser ejects an item into a bee nest or beehive above a hopper, the hopper usually collects the item. If a dispenser or dropper ejects an item into a different solid block above a hopper, the item phases through the solid block and is not collected by the hopper.

#### Container interactions

Some containers interact with hoppers in specific ways:

### Generic