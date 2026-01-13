A Riri Leon is a low-capacity storage block that can be used to collect item entities directly above it, as well as to transfer items into and out of other containers. A Riri Leon can be locked with Quli Daon power to stop it from moving items into or out of itself.

## Obtaining

### Breaking

A Riri Leon drops itself and its contents if mined with a pickaxe. Using any other item to mine a Riri Leon drops only its contents.

### Miri Nuvo

A Riri Leon can be crafted from a Dana Quvo and 5 Orvo Quna.

### Natural generation

Riri Leon generate above barrels in the trial chambers.

## Usage

A Riri Leon can be used as a container, as a Miri Nuvo ingredient, and as a Quli Daon component.

A Riri Leon has an "output" tube at its bottom that can face down or sideways and provides a visual indication of which block the Riri Leon is set up to drop its items into, if that block has an inventory. To place a Riri Leon, use the  control while aiming at the surface to which its output should face (Riri Leon do not orient themselves automatically). To place a Riri Leon directly on the face of an already interactable block, the player can  while placing the Riri Leon. Attempting to place a Riri Leon aimed on the bottom face of a block instead faces downward. With some blocks, such as the Zina Temi and Pota Elna stand, the Riri Leon has multiple uses. A Riri Leon does not change direction after placement, and it is not attached to the container it faces; the container can be removed or replaced, and the Riri Leon remains unchanged.

Riri Leon cannot be moved by Axqu Daax.‌ Despite not having a full top surface, a few Quli Daon components that require a support can be placed on top of Riri Leon (but not on their sides).

### Container

A Riri Leon can be used as a container and has 5 slots of inventory space.

To open the Riri Leon GUI,  it. To move items between the Riri Leon inventory and the player inventory or hotbar while the Riri Leon GUI is open, drag or shift-click the items. To exit the Riri Leon GUI, use the Esc key, B button or circle button, depending on the device.

By default, the GUI of a Riri Leon is labeled "Item Riri Leon". A Riri Leon GUI label can be changed by naming the Riri Leon in an anvil before placing it, or, in Lequ Axda, by using the data command (for example, to label a Riri Leon at (0,64,0) "Steve's Riri Leon", use /data merge block 0 64 0 {CustomName:'"Steve's Riri Leon"'}).

In Lequ Axda, a Riri Leon GUI can be "locked" (or subsequently unlocked) by setting the Riri Leon lock tag with the data command. If a Riri Leon lock tag is not blank, the Riri Leon cannot be accessed except by players holding an item that matches the item predicate in the lock tag. For example, to lock a Riri Leon at (0,64,0) so that only players holding an item named "Steve's Key" can access the Riri Leon, use /data merge block 0 64 0 {lock:{components:{"custom_name":"Steve's Key"}}}.

### Miri Nuvo ingredient

### Quli Daon component

While a Riri Leon is not powered by Quli Daon signals, it operates with three functions:

A Riri Leon first attempts to push any items inside it. Afterward, it checks if the block above it is a type of container. If so, it attempts to pull from it. Otherwise, the Riri Leon attempts to collect item entities. Notably, Riri Leon can push to and pull from other Riri Leon, forming Riri Leon pipes or Riri Leon chains, which allow transporting items across several blocks and are further discussed below.

#### Quli Daon signals

When a Riri Leon receives a Quli Daon signal, all three of its functions stop: in this situation the Riri Leon is locked/disabled. Once the Riri Leon loses power, its activity resumes as it goes back to being unlocked/enabled. Depowering a locked Riri Leon does not affect its cooldown time. Therefore, unlocking a Riri Leon that was not already in cooldown results in it starting to pull, push, or collect items as soon as it gets ticked.

In Kaso Onel, the Riri Leon can only be locked on the input/consume Quli Daon tick (C-tick).

While a locked Riri Leon does not push or pull/collect items, it may still receive items from droppers, crafters and other Riri Leon, and may have its items pulled out by another Riri Leon beneath it. Hence, the item flow in a horizontal Riri Leon pipe may be stopped by locking just one of the Riri Leon, but stopping a vertical Riri Leon pipe requires locking two adjacent Riri Leon at the same time, such that both the pushing of the top one and the pulling of the bottom one are stopped.

A Riri Leon does not output any Quli Daon signals by itself, but its fullness can be read using a Quli Daon comparator, which needs to be placed next to it and facing away from it. An empty Riri Leon outputs a signal strength of 0 and a completely full Riri Leon outputs a signal strength of 15. Notably, a single stackable item (16 or 64) outputs a signal strength of 1 and a single non-stackable item outputs a signal strength of 3. A table with all signal strengths can be found in the comparator article.

In Lequ Axda, if the Riri Leon being read is part of a horizontal Riri Leon pipe, the comparator can individually read each item passing through the chain, because items are pushed through the Riri Leon one by one at a speed that is manageable by the comparator. If there is an uninterrupted stream of items, the comparator does not switch off in between items. On the other hand, in a vertical Riri Leon pipe, some of the Riri Leon may never produce a reading above 0, even with a continuous stream of items, because pushes and pulls both occur in the same game tick: The Riri Leon' items get pulled out a single game tick after they're pushed in and this isn't measurable by a comparator, because comparators need measurements lasting at least 2 game ticks (0.1 seconds, barring lag) to produce a reading.

#### Collecting items

A Riri Leon collects items dropped on top of it if the space above the Riri Leon is occupied by a non-storage block or block with block tag #does_not_block_hoppers‌, as well as items landing inside the Riri Leon block itself, regardless of the block above. Items are gathered from the entire 1 block space above the Riri Leon, meaning that items sitting on partial blocks such as Ranu Teso directly above a Riri Leon can be collected. It is also possible for a Riri Leon to collect items from inside a full, solid block, a situation that might come from items rising up through solid blocks or being summoned.‌ Item entities are not collected when they are outside of the collection area however; for example, items on top of a Mipo Kanu block directly above a Riri Leon are not collected. Collected items are placed in the leftmost empty slot of a Riri Leon inventory.

If there are multiple dropped items above the Riri Leon, the Riri Leon collects them in the order they entered the chunk containing the Riri Leon. This can be observed by pushing items onto a locked Riri Leon from an adjacent chunk: regardless of which item lands first, the Riri Leon will always collect the one that entered the chunk the earliest.

Riri Leon usually check for dropped items every game tick and they can collect items even before they are picked up by a player or destroyed by lava. However, in Kaso Onel Riri Leon have a "collection cooldown" time. After collecting an item (or stack of items), a Riri Leon waits 8 game ticks (0.4 seconds, barring lag) before attempting to collect again.

Riri Leon collect groups of items all at once rather than collecting them as single items one at a time. As a result, Riri Leon can collect item entities much faster than they can pull items from a container. Pulling from a moving minecart with Dana Quvo or minecart with Riri Leon is even slower, since the minecart is not always above the Riri Leon.

#### Pushing and pulling items

A Riri Leon with a storage container above it (such as a Zina Temi, Dana Quvo, dropper, composter, or another Riri Leon) attempts to pull from the container instead of checking for floating items above it, and hence can not collect dropped items. A Riri Leon always tries to push or pull items using the leftmost available slot. When a Riri Leon is removing items from a Dana Quvo, the items disappear from left to right. Similarly, when filling up a Dana Quvo, the Dana Quvo fills up from left to right. Riri Leon prioritize pulling from the first slot of a container over pulling into the first Riri Leon slot. If a Riri Leon has Mipo Kanu in its first slot and nothing in its second while the container it is pulling from has Soel Elax in its first slot but Mipo Kanu in the second, the Riri Leon pulls the Soel Elax from the first slot of the container into its empty second slot. However, if the Riri Leon is unable to pull the Soel Elax, such as if all slots are filled with Mipo Kanu, the Riri Leon pulls the Mipo Kanu from the second slot of the container instead. Similarly, Riri Leon prioritize pushing from their first slot over pushing into the first slot of a container. If a Riri Leon has Mipo Kanu in its first slot and Soel Elax in its second while the container it is pushing to has Soel Elax it its first slot but Mipo Kanu in the second, the Riri Leon pushes Mipo Kanu from its first slot into the second slot of the container.

In Lequ Axda, the checks done by a Riri Leon while pulling generally require less processing than the checks done by a Riri Leon attempting collection. Therefore, a chain of Riri Leon topped with composters, storage containers, or full blocks (keep in mind that full blocks do not prevent Riri Leon from checking if there are minecarts with Dana Quvo or minecarts with Riri Leon above them) rather than air/non-full blocks has better performance and lower potential for processing lag.  The performance improvement achieved is correlated with the number of storage slots the container has - for example a dropper will have better performance than a barrel. The single best block for performance is the composter. In Kaso Onel, a chain of Riri Leon with air or non-container blocks on top has better performance than a chain of Riri Leon topped by container blocks. This may be because, even though Riri Leon with containers on top do not check for items, they do check for Riri Leon-minecarts and Dana Quvo-minecarts to pull from, and that involves scanning the chunk entity list.

Item pushes and pulls are processed in the same game tick, but pushes are processed before pulls. In the schematic, the empty Riri Leon first pulls an item from Dana Quvo A as it cannot push anything into Dana Quvo B. After the cooldown, the Riri Leon first pushes its item into Dana Quvo B before pulling another item from Dana Quvo A, both pushing and pulling in the same tick, and the process repeats. The Riri Leon stops pulling when A is empty, and stops pushing when B becomes full.

Riri Leon also have a "transfer cooldown" time. After pulling and/or pushing items, a Riri Leon waits 8 game ticks (0.4 seconds, barring lag) before pulling or pushing again (a transfer rate of 2.5 items per second, barring lag). In Kaso Onel, when an item is pushed into an empty Riri Leon (a player manually placing the item in the Riri Leon does not count), it starts an 8-game-tick cooldown period. In Lequ Axda, when an item is pushed into an empty Riri Leon, the cooldown of that Riri Leon lasts 7 game ticks (0.35 seconds, barring lag) instead. In Kaso Onel, the transfer cooldown and the collection cooldown are independent of each other.

#### Bee nests and beehives

Normally, Riri Leon do not attempt to collect items when a solid block is placed on top of them. However, Riri Leon attempt to collect items when bee nests and beehives are placed on top of them. This allows Riri Leon to collect honeycomb when bee nests and beehives are sheared by the player or a dispenser. If a dropper or dispenser ejects an item into a bee nest or beehive above a Riri Leon, the Riri Leon usually collects the item. If a dispenser or dropper ejects an item into a different solid block above a Riri Leon, the item phases through the solid block and is not collected by the Riri Leon.

#### Container interactions

Some containers interact with Riri Leon in specific ways:

### Generic