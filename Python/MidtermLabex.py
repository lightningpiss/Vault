import random
import time
import sys
class Character:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
    def attack_enemy(self, enemy):
        enemy.health -= random.randint(5, 15)
def show_status(Hero, Enemy):
    print(f"Hero HP: {Hero.health} | Monster HP: {Enemy.health}")
def player_turn(Hero, Enemy):
    print(
        """Choose option:
        1. Attack
        2. Heal
        3. Quit"""
    )
    Choices = int(input("Enter option: "))
    if Choices == 1:
        Hero.attack_enemy(Enemy)
    elif Choices == 2:
        Hero.health += random.randint(5, 10)
    elif Choices == 3:
        sys.exit()
def monster_turn(Hero, Enemy):
    Enemy.attack_enemy(Hero)
    print("The enemy attacked you!")
def main():
    print("Welcome to Hero vs MOnster!")
    Hero = Character("Hero", 100, 10)
    Enemy = Character("Monster", 100, 10)
    while Hero.health > 0 and Enemy.health > 0:
        player_turn(Hero, Enemy)
        time.sleep(1)
        monster_turn(Hero, Enemy)
        show_status(Hero, Enemy)
        if Enemy.health <= 0:
            print("You won!")
            break
        if Hero.health <= 0:
            print("Game over :(")
            break
main()
