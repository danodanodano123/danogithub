print("You wake up, stuck in a wizard's tower...")

game_map = {
    "bedroom": {
        "description": "You find yourself in a bedroom with a door to the north.",
        "exits": {
            "north": "hallway"
        }
    } ,
    "hallway": {
            "description": "You are now in what seems to a hallway. There are doors to the north, east, and south.",
            "exits": {
                "south": "bedroom",
                "north": "treasure room",
                "east": "dragon's den"
            }
        } ,
    "treasure room": {
            "description": "You enter a room filled with mountains of gold, no doubt from the wizard's many pilferings. You also find a key. There is a door to the west, and the hallway to the south.",
            "exits": {
                "west": "escape",
                "south": "hallway"
            }
        } ,
    "dragon's den": {
            "description": "ROAR! You've just entered the dragon's den, and it's quite hungry. Back to the west is the hallway, and there is another door to the north.",
            "exits": {
                "west": "hallway",
                "north": "armory"
            }
        } ,
    "armory": {
            "description": "You enter an armory, filled with various weapons. There is a locked door to the north that you could bust down...",
            "exits": {
                "north": "escape",
                "south": "dragon's den"
            }
        }
}

current="bedroom"

while True:
    print("")
    print(game_map[current]["description"])
    playerchoice=input("Where shall you go? (north/east/west/south) ").lower()
    if playerchoice in game_map[current]["exits"]:
        current=game_map[current]["exits"][playerchoice]
        if current=="escape":
            print("You've escaped the wizard's tower!")
            break
    elif playerchoice not in game_map[current]["exits"]:
        print("You've done and run yourself into the wall.")