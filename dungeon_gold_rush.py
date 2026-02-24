import random as r



health = 100
gold = 0
total_rooms = 10

print("🏰 Welcome to the Dungeon!")
print("Survive 10 rooms and collect as much gold as you can.\n")



for room_number in range(10):
    
    print(f"--- Room {room_number+1} of {total_rooms} ---")
    
    event = r.choice(["g", "p", "m"])
    
    
    
    if event == "g":
        found_gold = r.randint(10, 30)
        gold+=found_gold
        print(f"💰 You found {found_gold} gold!")
        

    elif event == "p":
        found_health = r.randint(15, 30)
        health += found_health
        print(f"🧪 You found a potion! +{found_health} health!")


    elif event == "m":
        monster_damage = r.randint(10, 25)
        monster_gold = r.randint(10, 30)
        
        print("🧟 A monster appears!")
        while True:
            choice = input("Do you want to fight or run? (f/r): ").lower()
            if choice in ["f", "r"]:
                break
            print("Invalid input. Please enter 'f' or 'r'.")
            
            
        if choice == "f":
            health -= monster_damage
            gold += monster_gold
            print(f"You fought bravely!")
            print(f"-{monster_damage} health")
            print(f"+{monster_gold} gold")
            
            
        else:  # run
            # 50% chance monster still hits you
            if r.random() < 0.5:
                run_damage = r.randint(5, 15)
                health -= run_damage
                print(f"You escaped, but took {run_damage} damage!")
            else:
                print("You escaped safely!")
            
    if health <= 0:
        print("\n💀 You have fallen in the dungeon.")
        print("Game Over.")
        break
    
    print(f"❤️ Health: {health}")
    print(f"💰 Gold: {gold}\n")
    enter = input("Press Enter to continue to the next room...")
    if enter != "":
        break
    
else:
    # This runs ONLY if loop finishes normally (no break)
    print("🎉 You survived all 10 rooms!")
    print("You win!")
    
print("\nFinal Stats:")
print("Health:", health)
print("Gold:", gold)