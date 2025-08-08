import random

def roll_dice(sides=6):
    """Simulate rolling a dice"""
    return random.randint(1, sides)

def generate_event():
    """Generate a random game event"""
    events = [
        "You stumble upon an ancient temple",
        "A wild Goblin appears",
        "You find a hidden treasure chest",
        "A mysterious traveler offers you a deal",
        "You hear growls nearby..."
    ]
    return random.choice(events)
