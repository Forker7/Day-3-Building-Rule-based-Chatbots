import random

places = {
    "beach": ["Bali", "Maldives", "Goa", "Phuket", "Bondi Beach"],
    "mountain": ["Himalayas", "Alps", "Rocky Mountains", "Andes", "Mount Fuji"],
    "city": ["Tokyo", "Paris", "New York", "London", "Dubai"],
    "country": ["Nepal", "Japan", "Canada", "Australia", "Brazil"],
    "island": ["Bora Bora", "Santorini", "Hawaii", "Fiji", "Sri Lanka"],
    "desert": ["Sahara", "Gobi", "Arabian Desert", "Kalahari", "Atacama"],
    "forest": ["Amazon Rainforest", "Black Forest", "Sundarbans", "Sherwood Forest"],
    "lake": ["Lake Tahoe", "Lake Victoria", "Lake Baikal", "Phewa Lake"],
    "waterfall": ["Niagara Falls", "Victoria Falls", "Angel Falls", "Jog Falls"],
    "park": ["Yellowstone", "Yosemite", "Chitwan National Park", "Banff National Park"],
    "temple": ["Pashupatinath", "Angkor Wat", "Golden Temple", "Senso-ji"],
    "museum": ["Louvre", "British Museum", "Metropolitan Museum", "Prado Museum"],
    "stadium": ["Wembley", "Camp Nou", "Old Trafford", "Maracanã"],
    "river": ["Nile", "Amazon", "Ganges", "Koshi", "Yangtze"],
    "castle": ["Neuschwanstein Castle", "Edinburgh Castle", "Windsor Castle"],
    "village": ["Ghandruk", "Nagarkot", "Hallstatt", "Shirakawa-go"]
}

jokes = [
    "Why did the computer go to therapy? It had too many unresolved issues!",
    "Why don't programmers like nature? Too many bugs!",
    "Why did the programmer break up with Wi-Fi? There was no connection!",
    "Why was the keyboard always broke? It kept losing its keys!",
    "Why did the computer go to the gym? To improve its cache!",
    "Why did the gamer bring a ladder? Because the game said 'Reach the next level!'",
    "Why did the computer wear glasses? It couldn't C#!",
    "Why was the Wi-Fi crying? Everyone kept disconnecting from it!",
    "Why did the computer get detention? It kept crashing the class!",
    "Why was the mouse afraid? It saw the CAT-5 cable!",
    "Why don't computers ever get hungry? They already have plenty of bytes!",
    "Why did the laptop become a comedian? It always had good delivery!",
    "Why did the programmer get kicked out of school? He kept copying and pasting his homework!",
    "Why was the computer so bad at boxing? It couldn't handle hard drives!",
    "Why did the CPU fail the exam? It couldn't process the questions!",
    "Why did the monitor blush? It saw the desktop without any icons!",
    "Why did the computer get arrested? It was caught hacking up a laugh!",
    "Why don't programmers play hide and seek? Good luck hiding when everyone can C you!",
    "Why did the keyboard go to the hospital? It lost CTRL!",
    "Why was the internet so slow? It stopped to buffer its feelings!",
    "Why did the computer get promoted? It worked overtime without needing coffee!",
    "Why did the USB go to school? To become a smart drive!",
    "Why did the calculator break up with the computer? It felt used!",
    "Why did the phone laugh at the computer? It had better apps!",
    "Why was the computer always invited to parties? It knew how to byte the dance floor!",
    "Why did the computer scream? Someone unplugged its life support!",
    "Why was the programmer always calm? He had exception handling!",
    "Why did the AI get fired? It kept generating excuses!",
    "Why did Windows cry? Linux kept roasting it!",
    "Why did Linux cross the road? Because Windows was updating again!"
]

print("Welcome to the travel Assitant!😊")
while True:
    c = input("\nrecommend/ packing / joke / exit: ").lower()

    if c == "recommend":
        t = input("beach, mountain, city, country, island, desert, forest, lake, waterfall, park, temple, museum, stadium, river, castle, village?").lower()
        if t in places:
            print("Visit",random.choice(places[t]))
        else:
            print("Not AVALIABLE")

    elif c == "packing":
        d = input("Days: ")
        print(f"Pack clotehs, charger, and toiletires for{d}  days.")

    elif c == "jokes":
        print(random.choice(jokes))

    elif c == "exit":
        print("Goodbye!")
        break
    else:
        print("Invaild CHOICE!!!!!")

