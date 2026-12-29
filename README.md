# BMW M2 Competition (F87) for GTA 6
![BMW M2 at the airport](picture.jpg)

Replaces the Cypher with a 2019 BMW M2 Competition: working headlights, brake lights and indicators, opening doors, windows, licence plate, black M2 rims and BMW wheel caps.

## What you need
- Your own copy of GTA VI, version 1.0.2.1, story mode
- VODKA, [VODKA Continued](https://git.gtahub.st/ClemEsBot1/vodka-continued) or [Darner](https://radicle.network/nodes/oak.radicle.garden/rad%3Az3ULDktgDAGeQZNxJa1e6gfoNzFzt)
- [VISE](https://github.com/letilav0/VISE) 1.0.1 or newer, installed for the one you use (Darner: 1.2.0 or newer)

## Install
1. Click the green **Code** button above, then **Download ZIP**, and unzip it.
2. Close the game and the launcher.
3. Double-click **INSTALL.cmd**. If it can't find your VODKA, Darner or game folder, it asks you to pick it.
4. **VODKA Continued only:** from now on, start with **Start with mods.cmd** in the VODKA folder. Otherwise the logos and wheel caps are missing.

To take the car out again, double-click **UNINSTALL.cmd**.

The installer only reads your game files and never changes them. Some tables and all shop parts belong to the game, so they are not in this download: the installer reads them from your own game and adds only our changes. Anything it replaces in the mod folder is backed up first.

## Darner
**New.** Tried in the game with Darner v2026.12.28.01 and VISE 1.2.0 and 1.2.1. If something is wrong, please open an issue and attach `mods\VODKA-CarPacks.log`.

- You need Darner v2026.12.25.01 or newer. The installer puts the car where your VISE is (beside `darner.exe`, or in Darner's folder `native`).
- Is Darner in a folder of its own, not in the game folder? Then start it with **Start Darner with mods.cmd**, which the installer makes there. Otherwise the logos and wheel caps are missing.
- In Darner, VISE 1.2.0 leaves out the logos and wheel caps, and with VISE 1.2.1 the game hangs on a black screen as soon as any texture mod is installed. The installer therefore replaces VISE's texture plugin with a changed one, only in Darner, and **UNINSTALL.cmd** puts the original back.
- **Black screen after updating or repairing VISE?** Close the game and run **INSTALL.cmd** again.
- If you move VISE to the other place, run **UNINSTALL.cmd** first and **INSTALL.cmd** again afterwards.
- The first start with the car takes about 10 seconds longer, and the game may load a little slower than without it.

## Good to know
- Every Cypher in the game becomes the M2.
- Hoods and bash bars in the shop are still shaped for the Cypher.
- It works together with my [BMW M5](https://github.com/shapowed/GTA-6-BMW-M5). Install them in any order.
- The BMW caps also appear on other Übermacht cars that use the same caps.
- Reversing lights are not confirmed.

## In the mod shops
![BMW M2 from behind with the round steel exhaust, carbon ducktail and carbon trim](rear.jpg)

- **Exhausts:** round steel tips (standard), carbon wrapped tips, or one carbon piece around both tips, in the game's own metal and with the game's exhaust colours
- **Rear:** carbon ducktail and carbon trim with fins come with the car; four other wings and two other diffusers fit too
- **Body:** splitters, canards, side skirts and roof scoops now follow the M2's shape
- What you pick in a shop stays. Take a part off and the standard one comes back.

## Changes
**1.3.0**
- Works with Darner too (new)

**1.2.1**
- Works with VISE 1.1.0 too: it no longer turns the tail lights dark
- The shop's exhaust flames now come out of the four pipes

**1.2.0**
- New exhausts, carbon ducktail and carbon rear trim
- 30 shop parts fitted to the M2
- The Track Racing Setup no longer pushes the wheels out of the body

**1.1.0**
- Fixed spikes shooting out of the wheels when you see the car from far away
- The mirrors are bright instead of dark
- The BMW wheel caps stay on with every ready-made setup

Updating from an older version: run **INSTALL.cmd** from the new download. If you also have my M5, update both.

## Made with AI
Directed and checked in the game by shapowed. The conversion work, installer and scripts were made with Claude (Anthropic).

## Credits and licence
**Car model: "2019 BMW M2 Competition" by Ddiaz Design**, CC BY-NC-SA 4.0. Not for money, and changed versions must keep the same licence ([LICENSE](LICENSE)). Everyone else: [CREDITS.md](CREDITS.md). Fan project, not connected with BMW, Rockstar Games or Take-Two.
