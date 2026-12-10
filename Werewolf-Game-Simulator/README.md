# Werewolf Game Simulator 🐺

A console-based Werewolf game simulation built with Python and object-oriented programming. The program reads player names from a text file, randomly assigns two Werewolves, and runs alternating night and day phases until either the Villagers or Werewolves win.

## Features

- Loads player names from `player_names.txt`.
- Creates player objects with a role and alive/eliminated status.
- Randomly assigns two Werewolves; remaining players become Villagers.
- Simulates night attacks and daytime voting.
- Includes two custom events: a **footprint clue** and an **elder pardon**.
- Checks the winning condition after each phase.
- Saves the complete game log and final player statuses to `game_result.txt`.
- Keeps secret roles hidden from the in-progress player list; roles are shown when a player is eliminated and in the final result.

## How the game works

1. The simulator loads at least six player names from `player_names.txt`.
2. Two players are selected randomly as Werewolves.
3. During each night, the Werewolves eliminate one living Villager.
4. During the day, a player is selected for elimination. The footprint clue may help identify a Werewolf, and the elder pardon event may change the vote outcome.
5. The simulation ends when all Werewolves are eliminated or the Werewolves equal or outnumber the living Villagers.

## Custom events

| Event | Probability | Effect |
|---|---:|---|
| Footprint clue | 35% | If Werewolves remain, villagers receive a clue that points to one of them. |
| Elder pardon | 20% | The first selected player is pardoned and a different living player is selected. |

These probabilities are fixed in this version of the program.

## Project structure

```text
Werewolf-Game-Simulator/
├── README.md
├── werewolf_game.py
├── Werewolf_Game_Simulator.ipynb
├── player_names.txt
└── .gitignore
```

## Requirements

- Python 3.8 or later
- No third-party packages are required; the program uses Python's standard library.

## Run the Python script

1. Clone or download this repository.

   ```bash
   git clone https://github.com/YOUR-USERNAME/Werewolf-Game-Simulator.git
   cd Werewolf-Game-Simulator
   ```

2. Run the game.

   ```bash
   python werewolf_game.py
   ```

The program reads `player_names.txt` from the current directory and creates or overwrites `game_result.txt` with the latest game result. Keep at least six non-empty player names in the input file.

## Run the Jupyter Notebook

Open `Werewolf_Game_Simulator.ipynb` in Jupyter Notebook, JupyterLab, or Google Colab and run the cells from top to bottom. The notebook creates its own sample `player_names.txt` before running the game.

## Customizing players

Edit `player_names.txt` and add one player name per line. The simulator requires at least six players. The current implementation assigns exactly two Werewolves.

## Limitations

- This is an automated simulation; users do not make interactive choices.
- Daytime voting is randomized except when the footprint clue event occurs.
- The number of Werewolves is fixed at two.
- The program uses simple random events rather than strategy or artificial intelligence.

## Author

Mahinur E Jannat
