import time
print("Thank you for playing this")
time.sleep(3)

#Initial player stats
playerhealth = 100
playerhealthmax = 100
playerlevel = 1 
playergold = 100
playername = ""
playerlocation = "0"
# 0 = spawn, 1 = out of spawn town, 2 = Body of water, 3 = Forest, 4 = Caves
print("What is your name?")
playername = input("")
playerdefense = 0

playerlocation = str(playerlocation)

# def blocks start here

def merchantcity():
    
    print("You enter the merchant's shop, you see some skins, food and junk across the entire room.")
    print("The merchant notices you eyeing the indiviual items on their walls, and asks if you want anything to buy or sell")
    print("\nYou have " + str(playergold) + " gold.\n")
    print("1. Armour, tools , weapons (Can be upgraded)")
    print("2. Aid/consumables")
    print("3. Misc/junk")
    print("4. Sell")
    print("5. Exit the merchant's shop")
    merchantchoice = input("")
    if merchantchoice == "1":
        print("\n1. Weapons + armour")
        print("2. Tools")
        print("3. Back")
        merchantchoicetools = input("")
        if merchantchoicetools == "1":
            print("\n1. 70g - copper armour")
            print("2. 34g - Tin sword")
        elif merchantchoicetools == "2":
            print("1. 23g - Wooden fishing pole")
            print("2. 18g - Pot (for cooking)")
            print("3. 7g - Matchbox - 20 matches")
        elif merchantchoicetools == "3":
            merchantcity()
    elif merchantchoice == "2":
        print("\n1. 10g - Small healing potion - 20hp")
        print("2. 30g - Medium healing potion -t 50hp ")
        print("3. 5g - Random medium sized fish - ?hp")
    elif merchantchoice == "3":
        print("")
    elif merchantchoice == "5":
        playerchoicedef()


def playerchoicedef():
    global playerlocation
    print("What would you like to do? (type the number)")
    print("1. Open your inventory")
    print("2. Check the map")
    print("3. Cook (requires a cooking station of some sort)")
    print("4. Rest")
    playerchoice = input("")
    if playerchoice == "1":
        print(playername + "'s stats")    
        print("Level: " + str(playerlevel))
        print("Health: " + str(playerhealth) + "/" + str(playerhealthmax))
        print("Gold: " +  str(playergold))
        print("\n1. Health/food")
        print("2. Weapons/armour")
        print("3. Misc/other resources")
        print("4. Go back")
        print("\nWhat would you like to do?")
        playerchoiceinv = input("")
        if playerchoiceinv == "4":
            playerchoicedef()
    elif playerchoice == "2":
        if playerlocation == '0':
            print("")
            print("Where would you like to go?")
            print("\n1. Visit the merchant")
            print("2. Visit the Armourer")
            print("3. Explore within the city (random event)")
            print("4. Leave the city")
            playerchoicemap = input("")
            if playerchoicemap == "1":
                merchantcity()
            elif playerchoicemap == "4":
                print("The guards wish you the best on your journey")
                playerlocation = "1"
        elif playerlocation == "1":
            print("1. Enter the city")
            print("2. Go to a body of water")
            print("3. Enter the forest")
            print("4. Enter the caves")
    else: 
        print("You typed the wrong thing.")
        playerchoicedef()
# def blocks end here

playerchoicedef()
