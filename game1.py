
import random
import json

# Player
player = {
    "name": "Commander",
    "health": 100,
    "shield": 50,
    "fuel": 100,
    "ammo": 20,
    "credits": 100,
    "score": 0
}
# Missions
mission = {
    "name": "Enemy Patrol",
    "description": "Destroy 3 enemy spaceships.",
    "target": 3,
    "progress": 0,
    "reward": 150,
    "completed": False
}
# Planets
planets = {
    "1": {"name": "Mars", "description": "A dangerous radioactive desert planet.","reward": 50},
    "2": {"name": "Europa", "description": "A frozen moon with hidden treasures but crowling with danger creatures.","reward": 75},
    "3": {"name": "Titan", "description": "A mysterious moon with a thick atmosphere and hidden secrets.","reward": 100}  
}
# Save Game
def save_game():
    save_data = {
        "player": player,
        "mission": mission
    }
    with open("savegame.json", "w") as file:
        json.dump(save_data, file, indent=4)
        
    print("Game saved successfully!")
    
# Load Game
def load_game():
    global player, mission
    
    try:
        with open("savegame.json", "r") as file:
            save_data = json.load(file)
        player = save_data["player"]
        mission = save_data["mission"]
        print("Saved game loaded successfully!")
            
    except FileNotFoundError:
        print("No saved game found.")
        
def show_mission():
    print("\n===== CURRENT MISSION =====")
    print(f"Mission: {mission['name']}")
    print(f"Objective: {mission['description']}")
    print(f"Progress: {mission['progress']}/{mission['target']}")
    
    if mission["completed"]:
        print("Mission Completed! 🎉")
    else:
        print("Mission In Progress... 🚀")
def show_status():
    print("\n===== SPACESHIP STATUS =====")
    print(f"Commander: {player['name']}")
    print(f"❤️ Health: {player['health']}")
    print(f"🛡️ Shield: {player['shield']}")
    print(f"⛽ Fuel: {player['fuel']}")
    print(f"🔫 Ammo: {player['ammo']}")
    print(f"💰 Credits: {player['credits']}")
    print(f"⭐ Score: {player['score']}")
    print("============================")
def explore():
    print("\n🚀 Exploring deep space...")

    if player["fuel"] < 10:
        print("⛽ Not enough fuel to explore!")
        return

    event = random.choice(["enemy", "treasure", "nothing"])

    if event == "enemy":
        print("⚠️ Enemy spaceship detected!")
        battle()

    elif event == "treasure":
        reward = random.randint(20, 100)
        player["credits"] += reward
        player["score"] += 10
        print(f"💰 You discovered {reward} credits!")

    else:
        print("🌌 Nothing found. Space is quiet...")

    player["fuel"] -= 10
    print("⛽ Fuel consumed: 10")
    
def battle():
    enemy_health = 50

    print("\n⚠️ Enemy spaceship approaching!")
    print("Enemy health:", enemy_health)

    while enemy_health > 0 and player["health"] > 0:
        print("\n1. Attack")
        print("2. Retreat")

        choice = input("Choose your action: ")

        if choice == "1":
            if player["ammo"] <= 0:
                print("Out of ammunition!")
                continue

            damage = random.randint(10, 25)
            enemy_health -= damage
            player["ammo"] -= 1

            print(f"💥 You dealt {damage} damage!")

            if enemy_health <= 0:
                print("🏆 Enemy spaceship destroyed!")
                player["credits"] += 50
                player["score"] += 25
                
                if not mission["completed"]:
                    mission["progress"] += 1
                    print(f"Mission progress: {mission['progress']}/{mission['target']}")
                    
                    if mission["progress"] >= mission["target"]:
                        mission["completed"] = True
                        player["credits"] += mission["reward"]
                        print("🎉 Mission completed!")
                        print(f"Bonus reward: {mission['reward']} credits")
                break

            enemy_damage = random.randint(5, 15)
            player["health"] -= enemy_damage

            print(f"💔 Enemy attacked! Health -{enemy_damage}")

        elif choice == "2":
            print("🏃 You escaped from battle!")
            break

        else:
            print("Invalid choice!")

    if player["health"] <= 0:
        print("☠️ Your spaceship has been destroyed!")


def space_station():
    while True:
        print("\n===== SPACE STATION =====")
        print(f"Credits: {player['credits']}")
        print("1. Buy Fuel (+20) - 20 credits")
        print("2. Buy Ammo (+5) - 15 credits")
        print("3. Repair Health (+20) - 25 credits")
        print("4. Leave Station")

        choice = input("Choose an option: ")

        if choice == "1":
            if player["credits"] >= 20:
                if player["fuel"] >= 100:
                    print("Fuel tank is already full!")
                else:
                    player["credits"] -= 20
                    player["fuel"] = min(100, player["fuel"] + 20)
                    print("Fuel purchased!")

            else:
                print("Not enough credits!")

        elif choice == "2":
            if player["credits"] >= 15:
                player["credits"] -= 15
                player["ammo"] += 5
                print("Ammo purchased!")
            else:
                print("Not enough credits!")

        elif choice == "3":
            if player["credits"] >= 25:
                if player["health"] >= 100:
                    print("Health is already full!")
                else:
                    player["credits"] -= 25
                    player["health"] = min(100, player["health"] + 20)
                    print("Health repaired!")
            else:
                print("Not enough credits!")

        elif choice == "4":
            print("Leaving space station...")
            break

        else:
            print("Invalid choice!")
# Planets exploration function
def visit_planet():
    print("\n===== AVAILABLE PLANETS =====")
    
    for key, planet in planets.items():
        print(f"{key}. {planet['name']} - {planet['description']}")
    
    print("4. Return to Command Center")
    
    choice = input("\nChoose a planet to explore: ")
    
    if choice == "4":
        print("Returning to Command Center...")
        return
    elif choice in planets:
        selected_planet = planets[choice]
        print(f"\n🚀 Traveling to {selected_planet['name']}...")
        print("You have successfully landed!")
        
        player["credits"] += selected_planet["reward"]
        
        print(f" You discovered {selected_planet['reward']} credits!")
        print(f" Total Credits: {player['credits']}")
    else:
        print("Invalid planet selection!")
load_game()

# MAIN MENU

print("🚀 SPACE COMMANDER")
print("Your adventure begins!")

show_status()

while True:
    print("\n===== COMMAND CENTER =====")
    print("1. Explore space")
    print("2. Battle Enemy")
    print("3. Visit Space Station")
    print("4. View Mission")
    print("5. Spaceship Status")
    print("6. Explore Planets")
    print("7. Quit Game")

    choice = input("Choose your action: ")

    if choice == "1":
        explore()

    elif choice == "2":
        battle()

    elif choice == "3":
        space_station()

    elif choice == "4":
        show_mission()
    
    elif choice == "5":
        show_status()
    
    elif choice == "6":
        visit_planet()
    
    elif choice == "7":
        save_game()
        print("Exiting game. Goodbye!")
        break

    else:
        print("Invalid choice!")
