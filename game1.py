
import random

player = {
    "name": "Commander",
    "health": 100,
    "shield": 50,
    "fuel": 100,
    "ammo": 20,
    "credits": 100,
    "score": 0
}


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


# MAIN MENU

print("🚀 SPACE COMMANDER")
print("Your adventure begins!")

show_status()

while True:
    print("\n===== SPACE COMMANDER =====")
    print("1. Explore")
    print("2. View Status")
    print("3. Quit")
    print("4. Battle Enemy")

    choice = input("Choose an action: ")

    if choice == "1":
        explore()

    elif choice == "2":
        show_status()

    elif choice == "3":
        print("👋 Mission ended. Goodbye, Commander!")
        break

    elif choice == "4":
        battle()

    else:
        print("Invalid choice!")
