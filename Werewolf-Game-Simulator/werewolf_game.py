# Werewolf Game Simulator
# A simple object-oriented game simulation using Python's standard library.

import random

PLAYER_FILE = "player_names.txt"
RESULT_FILE = "game_result.txt"


class Player:
    """
    Player class stores information about one player.
    Each player has a name, role, and alive status.
    """

    def __init__(self, name):
        self.name = name
        self.role = "Villager"
        self.is_alive = True

    def set_role(self, role):
        self.role = role

    def eliminate(self):
        self.is_alive = False

    def show_info(self):
        status = "Alive" if self.is_alive else "Eliminated"
        return f"{self.name} - {self.role} - {status}"


class Game:
    """
    Game class controls the full Werewolf game simulation.
    It reads players, assigns roles, runs phases, checks winners,
    and saves the result to a file.
    """

    def __init__(self):
        self.players = []
        self.round_number = 0
        self.winner = None
        self.game_log = []

    def add_log(self, message):
        self.game_log.append(message)
        print(message)

    def load_players_from_file(self, filename):
        with open(filename, "r") as file:
            names = file.readlines()

        for name in names:
            clean_name = name.strip()
            if clean_name != "":
                self.players.append(Player(clean_name))

        if len(self.players) < 6:
            raise ValueError("At least 6 players are needed for this simulation.")

        self.add_log("Players loaded from file successfully.")
        self.add_log(f"Total players: {len(self.players)}")

    def assign_roles(self):
        werewolves = random.sample(self.players, 2)

        for player in werewolves:
            player.set_role("Werewolf")

        self.add_log("\nTwo Werewolves have been secretly selected.")
        self.add_log("Roles are assigned randomly.")

    def get_alive_players(self):
        return [player for player in self.players if player.is_alive]

    def get_alive_werewolves(self):
        return [
            player for player in self.players
            if player.is_alive and player.role == "Werewolf"
        ]

    def get_alive_villagers(self):
        return [
            player for player in self.players
            if player.is_alive and player.role == "Villager"
        ]

    def night_phase(self):
        self.add_log(f"\n--- Night Phase {self.round_number} ---")

        alive_villagers = self.get_alive_villagers()

        if len(alive_villagers) == 0:
            return

        target = random.choice(alive_villagers)
        target.eliminate()

        self.add_log(f"The Werewolves attacked {target.name}.")
        self.add_log(f"{target.name} has been eliminated at night.")

    def footprint_clue_event(self):
        """
        Custom Event 1:
        The villagers may find mysterious footprints.
        If the clue works, they become more likely to vote against a Werewolf.
        """
        alive_werewolves = self.get_alive_werewolves()

        if len(alive_werewolves) > 0 and random.randint(1, 100) <= 35:
            self.add_log("Custom Event: Villagers found mysterious footprints near the forest.")
            self.add_log("The clue helped them suspect a Werewolf.")
            return random.choice(alive_werewolves)

        return None

    def elder_pardon_event(self, voted_player):
        """
        Custom Event 2:
        The village elder may request a second discussion.
        If this happens, the first voted player gets pardoned,
        and another random living player is selected instead.
        """
        alive_players = self.get_alive_players()
        possible_targets = [player for player in alive_players if player != voted_player]

        if len(possible_targets) > 0 and random.randint(1, 100) <= 20:
            self.add_log("Custom Event: The village elder requested a second discussion.")
            self.add_log(f"{voted_player.name} was pardoned from the first vote.")
            new_target = random.choice(possible_targets)
            self.add_log(f"After the second discussion, villagers selected {new_target.name}.")
            return new_target

        return voted_player

    def day_phase(self):
        self.add_log(f"\n--- Day Phase {self.round_number} ---")

        alive_players = self.get_alive_players()

        if len(alive_players) == 0:
            return

        clue_target = self.footprint_clue_event()

        if clue_target is not None:
            voted_player = clue_target
        else:
            voted_player = random.choice(alive_players)
            self.add_log("The villagers could not find a clear clue.")
            self.add_log(f"The villagers randomly suspected {voted_player.name}.")

        final_target = self.elder_pardon_event(voted_player)
        final_target.eliminate()

        self.add_log(f"{final_target.name} was removed by village voting.")
        self.add_log(f"Removed player's role was: {final_target.role}")

    def check_winner(self):
        alive_werewolves = self.get_alive_werewolves()
        alive_villagers = self.get_alive_villagers()

        if len(alive_werewolves) == 0:
            self.winner = "Villagers"
            return self.winner

        if len(alive_werewolves) >= len(alive_villagers):
            self.winner = "Werewolves"
            return self.winner

        return None

    def show_alive_players(self):
        self.add_log("\nCurrent alive players:")
        for player in self.get_alive_players():
            # Keep roles hidden until a player is eliminated.
            self.add_log(f"- {player.name}")

    def run_game(self):
        self.add_log("====================================")
        self.add_log("Werewolf Game Simulator")
        self.add_log("====================================")

        self.load_players_from_file(PLAYER_FILE)
        self.assign_roles()

        self.show_alive_players()

        while self.winner is None:
            self.round_number += 1

            self.night_phase()
            self.check_winner()

            if self.winner is not None:
                break

            self.day_phase()
            self.check_winner()

            self.show_alive_players()

        self.add_log("\n====================================")
        self.add_log(f"Game Over! Winner: {self.winner}")
        self.add_log("====================================")

        self.save_result(RESULT_FILE)

    def save_result(self, filename):
        with open(filename, "w") as file:
            file.write(" Werewolf Game Simulator Result\n")
            file.write("====================================\n")
            for line in self.game_log:
                file.write(line + "\n")

            file.write("\nFinal Player Status:\n")
            for player in self.players:
                file.write(player.show_info() + "\n")

        print(f"\nResult has been saved into {filename}.")


# Create and run the game
game = Game()
game.run_game()
