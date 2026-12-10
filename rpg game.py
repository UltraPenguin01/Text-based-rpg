import time
print("Thank you for playing this")
time.sleep(3)

#Initial player stats
playerhealth = 100
playerhealthmax = 100
playerlevel = 1
playergold = 100
playername = ""
playerlocation = "0" # 0 = spawn, 1 = out of spawn town, 2 = Body of water, 3 = Forest, 4 = Caves
print("What is your name?")
playername = input("")

def playerchoicedef():
    print("What would you like to do? (type the number)")
    print("1. Open your inventory")
    print("2. Check the map")
    print("3. Cook (requires a cooking station of some sort)")
    print("4. Rest")
    playerchoice = input()

    if playerchoice == "1":
        print(playername + "'s stats")    
        print("Level: " + str(playerlevel))
        print("Health: " + str(playerhealth) + "/" + str(playerhealthmax))
        print("Gold: " +  str(playergold))
        print("\n1. Health/food")
        print("2. Weapons/armour")
        print("3. Misc/other resources")
        print("\nWhat would you like to do?")
        playerchoiceinv = input("")
    elif playerchoice == "2":
        if playerlocation == "0":
            print("")
            print("Where would you like to go?")
            print("1. Visit the merchant")
            print("2. Visit the Armourer")
            print("3. Explore within the city (random event)")
            print("4. Leave the city")
            playerchoicemap = input("")
            if playerchoicemap == "4":
                playerlocation = "1"
                print("The guards wish you the best on your journey")

        elif playerlocation == "1":
            print("1. Enter the city")
            print("2. Go to a body of water")
            print("3. Enter the forest")
            print("4. Enter the caves")
    else: 
        print("You typed the wrong thing.")

playerchoicedef()
