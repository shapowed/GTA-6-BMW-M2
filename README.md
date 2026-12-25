# BMW M2 Competition (F87) for GTA 6
![BMW M2 at the airport](picture.jpg)

Replaces the Cypher with a 2019 BMW M2 Competition: working headlights, brake lights and indicators, opening doors, windows, licence plate, M2 rims and BMW wheel caps.

## What you need
- Your own copy of GTA VI, version 1.0.2.1, story mode
- VODKA or [VODKA Continued](https://git.gtahub.st/ClemEsBot1/vodka-continued)
- [VISE](https://github.com/letilav0/VISE) 0.9.10

## Install
1. Close the game and the launcher.
2. Install VISE in the VODKA folder.
3. Copy everything inside `install` into the VODKA folder.
4. **VODKA Continued only:** start the launcher with `VISE_GAME_DIR` pointing at your game folder, or the logos, dials and wheel caps are missing. Put these lines in a `.cmd` file next to the launcher, with your own path:
   ```
   set "VISE_GAME_DIR=C:\Games\Grand Theft Auto VI\game"
   start "" "%~dp0vodka-continued-launcher.exe"
   ```

Every Cypher in the game becomes the M2. To remove it, delete the files you copied.

## Good to know
- The picture shows my own setup. To keep the game's own data out of this download, two things are missing here: the black M2 rims are not on every car by default (pick them in the shop), and the small light dots seen from far away stay where the Cypher had them.
- This exact download has not been tested in the game without those two files.
- The BMW caps also appear on other Übermacht cars that use the same caps.
- Reversing lights are not confirmed.

## Made with AI
Directed and checked in the game by shapowed. The conversion fixes and scripts were made with Claude (Anthropic).

## Credits and licence
**Car model: "2019 BMW M2 Competition" by Ddiaz Design**, CC BY-NC-SA 4.0. Not for money, and changed versions must keep the same licence ([LICENSE](LICENSE)). Everyone else: [CREDITS.md](CREDITS.md). Fan project, not connected with BMW, Rockstar Games or Take-Two.
