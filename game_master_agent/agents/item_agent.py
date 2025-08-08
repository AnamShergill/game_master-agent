import random

class ItemAgent:
    def __init__(self, runner):
        self.runner = runner

    def give_reward(self, source):
        rewards = ["Golden Sword", "Healing Potion", "Magic Ring", "Steel Shield", "Bag of Coins"]
        reward = random.choice(rewards)
        print(f"🎁 You obtained: {reward} from {source}!")
        self.runner.add_to_inventory(reward)
        self.runner.handoff("narrator")
