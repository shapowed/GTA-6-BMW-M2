# BMW M2 Competition (F87) for GTA 6
![BMW M2 at the airport](picture.jpg)

Replaces the Cypher with a 2019 BMW M2 Competition: working headlights, brake lights and indicators, opening doors, windows, licence plate, black M2 rims and BMW wheel caps.

## What you need
- Your own copy of GTA VI, version 1.0.2.1, story mode
- A launcher that runs VISE: VODKA, [VODKA Continued](https://git.gtahub.st/ClemEsBot1/vodka-continued), Tequila, [Darner](https://git.gtahub.st/TrustNo1/Darner) or another one
- [VISE](https://github.com/letilav0/VISE), installed for your launcher. Best the newest one (1.0.1 at least, 1.2.0 for Darner)

## Install
1. Click the green **Code** button above, then **Download ZIP**, and unzip it.
2. Close the game and the launcher.
3. Double-click **INSTALL.cmd**. It finds your launcher and your game by itself. If you have several launchers, it asks which one.
4. Only if the installer says so at the end: start with the **Start with mods.cmd** it made. Otherwise start the game as always.

To take the car out again, double-click **UNINSTALL.cmd**.

The installer only reads your game files and never changes them. Some tables and all shop parts belong to the game, so they are not in this download: the installer reads them from your own game and adds only our changes. Anything it replaces in the mod folder is backed up first.

## If something does not fit
The installer no longer stops because your game is "another version". It looks for what it needs by content, also when your game files are packed differently, and leaves out only what it can't use:
- **Wheel list changed by another mod:** the car comes with the old car's wheels and parts. Change them in a mod shop.
- **Some shop parts are different:** those keep the old car's shape.
- **Light table is different:** the small light dots stay where the old car had them.

Something wrong? Open an issue and attach **install-report.txt** (the installer writes it next to INSTALL.cmd, without your Windows user name) and `mods\VODKA-CarPacks.log`.

**Darner with VISE 1.2.0 or 1.2.1:** the installer replaces VISE's texture plugin there, or the logos are missing (1.2.0) or the screen stays black (1.2.1). **UNINSTALL.cmd** puts it back. After repairing VISE, run **INSTALL.cmd** again. Newer VISE versions do not need this.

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
**1.3.1**
- No more "Your game is another version than this mod was made for" on a game that is 1.0.2.1
- Installs for any launcher with VISE, Tequila included, and finds the launcher and the game by itself
- Tried in the game with Tequila 1.1.0 and 2.0.0 (VISE 1.3.0)
- The BMW wheels and lamps no longer go missing when VISE's texture plugin takes over the loader's place
- Works together with mods that change the same game files, where possible; what does not fit is left out with a note
- New file install-report.txt for questions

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
