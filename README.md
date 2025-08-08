# 🎮 Game Master Agent – Fantasy Adventure Game

## 🧠 Overview
The **Game Master Agent** is a Python-based text adventure game powered by multiple AI-inspired agents.  
It creates an **interactive fantasy story** where the player’s choices shape the adventure.  

The system **dynamically switches** between specialized agents:
- **NarratorAgent** → Tells the story and describes events
- **MonsterAgent** → Handles combat encounters
- **ItemAgent** → Manages inventory and rewards

---

## 🚀 Features
- **Narrated Story**: Immersive text-based adventure
- **Dynamic Choices**: Players decide their path
- **Combat System**: Dice rolls determine battle outcomes
- **Inventory Management**: Gain items & rewards
- **Multi-Agent System**: Agents hand off control for smooth gameplay

---

## 🛠 Tools Used
- **`roll_dice()`** → Simulates dice rolls for combat/events  
- **`generate_event()`** → Creates random adventure events  
- **Handoff System** → Switches between agents depending on the game state  
- **Python Standard Library** → No external dependencies required

---

## 📂 Folder Structure
```plaintext
game_master_agent/
│── runner.py            # Manages game loop & agent switching
│── tools.py             # Contains utility tools (dice roller, event generator)
│
├── agents/
│   ├── __init__.py      # Initializes the agents package
│   ├── narrator_agent.py # Narrates the story
│   ├── monster_agent.py  # Handles combat phase
│   ├── item_agent.py     # Manages inventory and rewards
│
│── main.py              # Entry point to run the game
