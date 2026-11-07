brain = {
    "hello": "Hello! I am your personal chatbot, ready to help.",
    "animals": "A tiger's stripes are unique, just like human fingerprints!",
    "movies": "The oldest surviving motion picture is the very short Roundhay Garden Scene by Louis Le Prince!",
    "presidents": "Franklin D. Roosevelt was the only American president to serve more than two terms, serving a total of four!",
    "weather": "Well, I sure wouldn't know... I hope it's nice out there.",
    "hobby": "I mean, I don't really have a hobby, but... I guess I like maths!",
    "music": "There are only seven music artists with over 250 million record sales: The Beatles, Michael Jackson, Elvis Presley, Madonna, Elton John, Queen, and Led Zeppelin. That's a whole lot of records!",
    "goodbye": "Bye bye!"
}

print("Hey, it's me! I'm your personal chatbot! Ask me anything!")
while True:
    inp=input(f"\nWhat to ask... ")
    if inp in brain and inp!="goodbye":
        print(brain[inp])
    elif inp=="goodbye":
        print(brain[inp])
        break
    else:
        print("Em... Sorry, I don't think I know enough about that...")
        print("Try typing in lower case, or asking something else!")