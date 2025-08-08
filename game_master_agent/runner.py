from .tools import roll_dice, generate_event
from .agents.narrator_agent import NarratorAgent
from .agents.monster_agent import MonsterAgent
from .agents.item_agent import ItemAgent

class GameRunner:
    def __init__(self):
        self.inventory = []
        self.narrator = NarratorAgent(self)
        self.monster = MonsterAgent(self)
        self.item = ItemAgent(self)
        self.running = True

    def start(self):
        print("\n🏰 Welcome to the Fantasy Adventure Game!")
        print("Your quest begins now...\n")
        self.narrator.start_story()

    def handoff(self, agent_name, data=None):
        """Switch control between agents"""
        if agent_name == "monster":
            self.monster.encounter(data)
        elif agent_name == "item":
            self.item.give_reward(data)
        elif agent_name == "narrator":
            self.narrator.start_story()

    def add_to_inventory(self, item):
        self.inventory.append(item)
        print(f"🎒 Inventory: {self.inventory}")

    def quit_game(self):
        print("\n👋 Thanks for playing!")
        self.running = False
