from ..tools import roll_dice, generate_event

class NarratorAgent:
    def __init__(self, runner):
        self.runner = runner

    def start_story(self):
        while self.runner.running:
            choice = input("\nWhat do you want to do? (explore / run / quit): ").strip().lower()
            if choice == "quit":
                self.runner.quit_game()
                break
            elif choice == "run":
                print("🏃 You run away to a safe place.")
            elif choice == "explore":
                event = generate_event()
                print(f"\n{event}")
                if "Goblin" in event:
                    self.runner.handoff("monster", "Goblin")
                elif "treasure" in event:
                    self.runner.handoff("item", "Treasure Chest")
            else:
                print("❌ Invalid choice, try again.")
