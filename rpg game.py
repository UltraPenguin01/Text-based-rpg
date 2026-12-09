import random
import time

print("\n\nFor suggestions, visit: https://github.com/UltraPenguin01/Text-based-rpg")
input()
print("\nThis is a wip text based rpg game that is no where near refined")
print("Hope you enjoy :D")
input()

print("\nWhat is your name?")
playername = input("")

#Initial Player stats
playerhealth = 100
playerstamina = 10
playerlevel = 1

print("\nWelcome, " + playername)
print("You slowly get out of bed, looking around your room, you decide to admire the painting of some strangely familiar hills that you were gifted sometime ago, although you don't remember what is was for.")
time.sleep(3)
print("\nWhat do you want to do? (Choose the number)")
print("1. Open your inventory")
print("2. Check the map")
print("3. Cook (requires cooking station of some sort)")
print("4. Rest")
playerchoice = input("")

if playerchoice == "1":
    print(playername + "'s stats")    
    print("Level: " + playerlevel)
    print("Health: " + playerhealth)
