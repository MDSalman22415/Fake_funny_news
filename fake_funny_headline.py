import random
subject = [
    "Arman Khan",
    "Rehan Khan",
    "Imran Khan",
    " Faheem Khan",
    "Faraz Khan",
    "Sarfaraz Khan",
    "Shadab Khan",
    "Rizwan Khan",
    "Salman khan",
    "Aale khan",
    "Shabaz khan",
    "Aarif khan",
    "Aasif",
    "Aadil khan"
]

action_words = [
    "attack",
    "destroy",
    "explode",
    "fight",
    "capture",
    "threaten",
    "kill",
    "injure",
    "blast",
    "shoot",
    "raid",
    "arrest",
    "protest",
    "strike",
    "block",
    "occupy",
    "invade",
    "burn",
    "steal",
    "harm",
    "expose",
    "spread",
    "manipulate",
    "hack",
    "claim",
    "accuse",
    "warn",
    "pressure",
    "damage",
    "collapse"
]
place_phrases = [
    "inside Red Fort",
    "in Mumbai Local Train",
    "near a plate of samosa stall",
    "inside Parliament",
    "at Ganga Ghat",
    "during an IPL Match",
    "at India Gate",
    "inside a crowded market",
    "near Delhi Railway Station",
    "inside a school classroom",
    "outside a government office",
    "inside a busy hospital",
    "near a village pond",
    "inside a shopping mall",
    "at a cricket stadium",
    "inside a movie theatre",
    "near a roadside tea shop",
    "inside a police station",
    "near a bus stand",
    "at a festival ground"
]
while True:
    subjects = random.choice(subject)
    action_word = random.choice(action_words)
    place_of_thing = random.choice(place_phrases)
    print(f"BREAKIN NEWS {subjects} {action_word} {place_of_thing}")
    user = input("Do you want to another hadline (yes/no)")
    if user == "no":
        break
print("Code is complete")

