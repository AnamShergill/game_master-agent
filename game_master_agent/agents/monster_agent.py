from ..tools import roll_dice

class MonsterAgent:
    def __init__(self, runner):
        self.runner = runner

    def encounter(self, monster_name):
        print(f"\n⚔️ A wild {monster_name} attacks!")
        action = input("Do you want to fight or run? ").strip().lower()

        if action == "fight":
            player_roll = roll_dice(12)
            monster_roll = roll_dice(12)
            print(f"You rolled {player_roll}, {monster_name} rolled {monster_roll}")

            if player_roll >= monster_roll:
                print(f"🏆 You defeated the {monster_name}!")
                self.runner.handoff("item", f"{monster_name} Loot")
            else:
                print(f"💀 The {monster_name} defeated you... Game Over!")
                self.runner.quit_game()
        else:
            print(f"🏃 You escape from the {monster_name} safely.")
            self.runner.handoff("narrator")
