import random
import time

# Player Class
class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
    
    def attack(self):
        return random.randint(10, 30)

    def take_damage(self, dmg):
        self.health -= dmg


# Generator → Creates enemies lazily (one by one)
def enemy_generator():
    enemies = ["Goblin", "Zombie", "Dragon", "Wizard"]
    
    for e in enemies:
        health = random.randint(40, 80)
        yield {"name": e, "health": health}


# Game Start
player = Player("Harshini")

print("\n GAME STARTED ")
time.sleep(1)

for enemy in enemy_generator():   # Generator used here
    print(f"\nEnemy Appeared: {enemy['name']} (Health: {enemy['health']})")

    while enemy["health"] > 0 and player.health > 0:
        dmg = player.attack()
        enemy["health"] -= dmg
        print(f" {player.name} hits {enemy['name']} for {dmg}")
        time.sleep(0.5)

        if enemy["health"] <= 0:
            print(f"✔ {enemy['name']} Defeated!")
            break

        enemy_hit = random.randint(5, 20)
        player.take_damage(enemy_hit)
        print(f"{enemy['name']} hits back! Player Health = {player.health}")
        time.sleep(0.5)

    if player.health <= 0:
        print("\n GAME OVER… You Lost!")
        break

if player.health > 0:
    print("\n YOU WON THE GAME! ")

# Output:
#  GAME STARTED 
#  Enemy Appeared: Goblin (Health: 60)
#  Harshini hits Goblin for 25
#  Goblin hits back! Player Health = 75
#  Harshini hits Goblin for 15
#  Goblin hits back! Player Health = 60
#  Harshini hits Goblin for 30
#  ✔ Goblin Defeated!