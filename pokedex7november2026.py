pokedex = {
    "charmander": {
        "Type": "Fire",
        "Category": "Lizard",
        "Abilities": "Blaze",
    } ,
    "squirtle": {
        "Type": "Water",
        "Category": "Tiny Turtle",
        "Abilities": "Torrent",
    } ,
    "bulbasaur": {
        "Type": "Grass, Poison",
        "Category": "Seed",
        "Abilities": "Overgrow",
    } ,
    "pikachu": {
        "Type": "Electric",
        "Category": "Mouse",
        "Abilities": "Static",
    } ,
    "mewtwo": {
        "Type": "Psychic",
        "Category": "Genetic",
        "Abilities": "Pressure",
    }
}

print("Welcome to the Pokedex!")

while True:
    choice=input(f"\nWhat pokemon do you want information about? (Input 'end' to end the program.) ").lower()
    if choice in pokedex:
        print(pokedex[choice])
    elif choice=="end":
        print("Bye!")
        break
    else:
        print("Sorry, it looks like that's not in our database. Try another pokemon!")