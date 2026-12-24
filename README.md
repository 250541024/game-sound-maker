# GameSoundMaker

**English** | [Türkçe](README.tr.md)

A Claude Code skill that prepares realistic sound effects for people who make games.
The result is WAV files you can put straight into a game (48 kHz, 16-bit, mono).

**Status:** Work in progress. There are 36 approved sounds, the skill is not ready yet.

## Rules

- A human ear decides if a sound is good. A sound that is not approved does not get in.
- Realistic sounds are made mainly from CC0 (free to use) recordings.
- The same settings always give the same sound.
- All texts are in Turkish and English.

## Sets

- **Realistic:** dungeon, horror, adventure and simulation games
- **Stylized:** cute, blocky games. The sounds are shorter, simpler and softer

Sounds from the two sets are not mixed in one game.

## Roadmap

1. Basics: reading/writing WAV, loudness, error checks, listening page (done)
2. Quality test: button and wooden door (done)
3. Shop and teahouse: tea, backgammon, coins, cash register, door bell. 4 variants of each sound
4. Game pack
5. Unity
6. Remaining sounds: gold and sword, footstep, hit, laser, explosion, power-up, error, looping sounds such as an engine
7. Stylized set
8. SKILL.md and a trial with 3 different games: dungeon, blocky, simulation
9. Optional: imitating a sound with your mouth

The decisions and the reasons behind them are in [DECISIONS.md](DECISIONS.md).
The people who made the recordings and the licenses are in [SOURCES.md](SOURCES.md).

## Folders

- `listeler`: sound lists. Each one says which part of which recording is used and how
- `scripts`: the programs that prepare the sounds and the listening page
- `yerel`: downloaded recordings and listening pages. It stays on your computer and is not in the repo

File names are in Turkish: `parca3-tur2` means part 3, round 2.

## Tests

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python -m unittest discover tests

One of the tests compares our measurement with ffmpeg, so ffmpeg is required.
