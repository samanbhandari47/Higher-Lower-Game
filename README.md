# Higher-Lower Game

A simple Python command-line game where you guess which celebrity or public figure has more Instagram followers. The game continues until you make a wrong guess.

## Features

* Displays two randomly selected profiles for comparison.
* Users guess who has more followers by typing `A` or `B`.
* Keeps track of the score until the user guesses incorrectly.

## Requirements

* Python 3.x
* Modules used: `random`
* Local files:

  * `game_art.py` – contains ASCII art for game start (`art`) and comparison symbol (`vs`).
  * `game_data.py` – contains a list of dictionaries `data` with profile info (`name`, `description`, `country`, `follower_count`).