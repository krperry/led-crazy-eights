# LED Crazy Eights

The card game Crazy Eights for two to six, for blind and sighted players. You
can play it entirely by ear. Sighted players see a dark table with cards of
light. Both play the same game by the same rules.

No handheld of about 1980 with Crazy Eights was found. So this is a new game,
made in the style of the old ones.

Play starts the classic game. For more kinds of game, set Game type in the
main menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-crazy-eights/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

Be the first to play all your cards. Two players get seven cards each, more
players five. One card is turned up.

Play a card of the same suit or of the same rank as the top card. Go through
your cards with the arrow keys and press Enter.

An eight fits always. After it you name the suit that the next card must have:
press S, H, D or C, or an arrow key, and then Enter.

If no card fits, or if you do not want to play, press D to draw one card. If
it fits, you can play it with Enter, or press P to keep it. If not, your turn
is over.

When the stock is empty, the cards under the top one are shuffled and used
again. If nobody can play or draw, the hand is blocked, and the player with
the lowest cards wins the difference.

The winner gets points for what the others still hold: 50 for an eight, 10 for
a picture or a ten, 1 for an ace, and the number of all others. 100 points win
the game.

H reads your cards, T the top card and how many cards the others have, L what
fits, and S the score.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your cards |
| Up and Down Arrow | Go to another suit |
| Enter or Space | Play this card, or go on |
| D | Draw a card |
| P | Keep the card you drew |
| S, H, D or C, then Enter | Name a suit after an eight |
| H | Your cards |
| T | The table |
| L | What fits |
| S | Score |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is classic or extended.

### The classic game

- **Crazy Eights:** against one to three computer players, to 100 points

Options:

- **Computer players:** easy; regular; hard. At first regular. How well they
  play.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Opponents:** 1; 2; 3. At first 1. In the classic game.
- **Practice:** Which cards fit.

### The extended games

- **Eights by your rules:** with the options below
- **Eights, two players:** for two people at one keyboard. The cards are
  hidden until the next player presses Enter.
- **Busy Eights:** twos, jacks and queens do something too

Options:

- **Computer players:** easy; regular; hard. At first regular. How well they
  play.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Opponents in extended games:** 1; 2; 3; 4; 5. At first 3. Up to five.
- **Points to win:** 50; 100; 200. At first 100. In the extended games.
- **Drawing:** one card; until a card fits. At first one card. In the extended
  games: one card, or until one fits.
- **Practice:** Which cards fit.

## How to play the extended games

### Busy Eights

This is Crazy Eights with three more kinds of busy cards. All other rules stay
the same.

After a two the next player draws two cards and misses a turn. After a jack
the next player is skipped. After a queen the turns go the other way around.
With two players, a queen skips the other one.

The keys are the same as above.

### Which cards fit

You hear the top card and one of your cards. Press Y if yours fits and N if it
does not. Remember that an eight fits always, and that after an eight only the
named suit counts.

| Key | What it does |
|---|---|
| Y | It fits |
| N | It does not fit |
| C | The cards again |

## Practice

Practice is in Options.

- **Which cards fit:** twelve cards: does this one fit?

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### Crazy Eights, Busy Eights

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| Directional pad or left stick, up and down | Go to another suit. |
| A | Play this card, or go on. |
| B | Keep the card you drew. |
| X | Your cards. |
| Y | Draw a card. |
| Left bumper | The table. |
| Right bumper | What fits. |
| Right trigger | Score. |
| Right stick, left and right | Choose a character. Press the stick to type it. Name a suit after an eight. |

### Which cards fit

| Control | What it does |
| --- | --- |
| A | It fits. |
| B | It does not fit. |
| X | The cards again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Crazy
Eights`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDCrazyEightsSetup-<version>.exe` with Inno Setup 6. If Inno
Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `game.py`: the rules and the computer's play
- `tables.py`: keys, words and sounds, and the drill
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `cardplay.py`: a hand to walk through, shared by the card games
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Crazy Eights is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is a new version of a traditional game and uses
nobody's artwork or recordings.
