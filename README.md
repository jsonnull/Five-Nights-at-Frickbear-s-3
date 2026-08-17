# Archipelago Manual - Five Nights at Frickbear's 3

# Please finish the game before you play this Manual. There will be major spoilers.

## Notes
- This randomizer expects you to finish the game before you play it.
  - This is both because it means you have access to basically everyone in the Custom Night and also so you can experience the game for yourself before you go in blindly during a randomizer.
- Due to this game's recent release (and requiring multiple playthroughs to see all the game has to offer), this will likely be updated over time as more is uncovered, rather than only being a single version with a few patches. Have patience!
## Goal(s)
- Complete Any Ending
- Complete Specific Ending (chosen by Player)
- Complete All Endings
  - Archipelago uses Lunatic item logic for this goal so every difficulty remains safely playable.
  - Assign each ending an in-game difficulty and honor that assignment when reporting completion.
- Complete Custom Night Challenges
  - Might be able to make it a number of them, but may have to look into it.
- Complete Custom Night Max Mode
  - If you wish to go down this path, good luck.
## Items
- Mendo Shop Items (Progression/Useful)
- Upgrade Cadet Items (Progression/Useful)
- Animatronics (Progression)
- Key Items (Progression)
- Tokens (Filler)
## Checks
- Completing Nights
- Inspecting Animatronics (aka talking to them and considering salvaging them)
- Collecting Key Items
- Buying Mendo Shop Items
- Buying Upgrade Cadet Items
- Upgrade Cadet Stories
- Completing a Night with X Animatronic Active
- Completing [SPOILER]
  - Some of these are removed depending on the Player's Goal.
- Completing Endings
  - Some of these are removed depending on the Player's Goal.
## Options
- Difficulty: Choose the difficulty of your run. Impacts how hard the game is, primarily by requiring you to salvage an extra animatronic per difficulty above Easy.
  - Difficulty options include Easy, Normal, Hard, and Lunatic.
  - The All Endings goal always uses Lunatic item logic, but each ending may be played on any difficulty according to your honor-system assignment.
- Custom Night: Toggle Checks related to the Custom Night.
  - Can only be disabled if you don’t have a Custom Night goal.
- Jumpscaresanity: Toggle Checks for being jumpscared by each animatronic that can jumpscare you.
- Achievements: Toggle Checks for completing Achievements.

## Development

Enter the Python development environment and run the standalone data tests with:

```sh
nix-shell
python -m unittest discover -s manual_fivenightsatfrickbears3_wolfboi008/test -p 'test_*.py'
```
