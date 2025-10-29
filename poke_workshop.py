import random

def menu():
    print("1. fight")
    print("2. bag")
    print("3. pokemon")
    print("4. run")

def enemy_attack(starter, p_hp):
    print("-------------")
    print("pikachu used thunderbolt!")

    e_attack = random.randint(1, 10)

    p_hp = max(0, p_hp - e_attack)

    print(f"{starter}'s hp is now {p_hp}!")

    return p_hp

def choice1(enemy_hp):
    p_attack = random.randint(1, 10)

    enemy_hp = max(0, enemy_hp - p_attack)

    print(f"pikachu's hp is now {enemy_hp}")

    return enemy_hp

def choice2(starter, p_hp, max_hp, potion):
    print(f"you have {potion} hp potion(s).")

    if potion > 0:
        use = input("do you want to use it? type 'yes' or 'no'\n").strip().lower()
        if use == 'yes':
            if p_hp < max_hp:
                heal = random.randint(1, 15)
                p_hp += heal # p_hp = p_hp + heal
                potion -= 1
                if p_hp > max_hp:
                    p_hp = max_hp
                print(f"{starter}'s hp is now {p_hp}")
            else:
                print("you cannot use this item.")
    else:
        print("you have no more potions...")
    return p_hp, potion

def main():
    print("hello! welcome to the world of pokemon. today, you will do your first ever pokemon battle!")
    name = input("before we begin, what's your name?\n")
    print(f"hey {name}!")

    print("it's time to choose your starter. please select from the following choices:")
    print("charmander | squirtle | bulbasaur")

    valid_starters = ['charmander', 'squirtle', 'bulbasaur']
    starter = input(f"hey {name}, who do you choose?\n").lower()
    while starter not in valid_starters:
        print("that is not one of the options. please try again!")
        starter = input("who do you choose?\n").lower()
    print("\ngreat choice!\nnow let's begin the battle.\n")

    print("--- A WILD PIKACHU APPEARED ---")

    max_hp = 25
    enemy_hp = 30
    potion = 1

    print(f"your max hp is {max_hp}!\n")
    p_hp = max_hp

    # Move mapping for each starter
    moves = {
        'charmander': 'scratch',
        'squirtle': 'water gun',
        'bulbasaur': 'vine whip'
    }

    while True:
        print("---------------------------")

        menu()
        
        # Input validation for menu choice
        while True:
            try:
                choice = int(input(f"what will {starter} do?\n"))
                break
            except ValueError:
                print("please enter a valid number (1-4).")

        if choice == 1:
            print(f"{starter} used {moves[starter]}!")
            enemy_hp = choice1(enemy_hp)

            if enemy_hp == 0:
                print("you win!!! :D")
                break
            
            p_hp = enemy_attack(starter, p_hp)
            if p_hp == 0:
                print("you lose :(")
                break
        elif choice == 2:
            p_hp, potion = choice2(starter, p_hp, max_hp, potion)
        elif choice == 3:
            print("you have no other pokemon available.")
        elif choice == 4:
            print("you ran away!")
            break
        else:
            print("choose a valid option...")

main()



