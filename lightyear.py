import random

print("Welcome to Starillion!")
print("5 prompts • 30 seconds each • rarer answers travel further")

tier_points = {
     "Space Junk": 10,
    "Low Orbit": 30,
    "Midjourney": 60,
    "Deep Dive": 85,
    "One in a Starillion": 100,
}

score = 0

play = input("Blast off? (yes/no) : ")
if play == "yes":
    question_1 = {
    "Name a fruit or vegetable that grows underground: ": {
        "Space Junk": ["potato", "carrot"],
        "Low Orbit": ["onion", "garlic", "ginger", "sweet potato"],
        "Midjourney": ["radish", "beetroot", "turnip"],
        "Deep Dive": ["yam", "taro", "parsnip"],
        "One in a Starillion": ["celeriac"],
    },
    "Name a fruit or vegetable that is red on the inside: ": {
        "Space Junk": ["watermelon", "tomato", "strawberry"],
        "Low Orbit": ["pomegranate", "cherry", "cranberry"],
        "Midjourney": ["guava", "grapefruit", "raspberry"],
        "Deep Dive": ["blood orange", "dragon fruit", "rhubarb"],
        "One in a Starillion": ["miracle fruit"],
    },
}
    chosen_question_1 = random.choice(list(question_1.keys()))
    user_answer_1 = input(f"{chosen_question_1}")

    rarity = None
    for tier, answers in question_1[chosen_question_1].items():
        if user_answer_1 in answers:
            rarity = tier
            break

    if rarity:
        points = tier_points[rarity]
        score += points
        print(f"Rarity: {rarity} (+{points} light years! Total: {score})")
    else:
        print(f"Invalid answer! (+0 light years. Total: {score})")
        
    travel_further = input("Travel further? (yes/no): ").strip().lower()
    if travel_further == "yes":
        question_2 = {
        "Name a country that starts and ends with the same letter: ": {
            "Space Junk": ["argentina", "australia", "austria", "algeria"],
            "Low Orbit": ["albania", "angola", "armenia", "andorra"],
            "Midjourney": ["antigua and barbuda", "seychelles"],
            "Deep Dive": ["solomon islands", "saint kitts and nevis", "saint vincent and the grenadines"],
            "One in a Starillion": ["central african republic"],
        },
        "Name a landlocked country: ": {
            "Space Junk": ["afghanistan", "austria", "bolivia", "czechia", "ethiopia", "hungary", "kazakhstan", "mongolia", "nepal", "paraguay", "switzerland"],
            "Low Orbit": ["armenia", "belarus", "botswana", "laos", "luxembourg", "rwanda", "serbia", "slovakia", "uganda", "zambia", "zimbabwe"],
            "Midjourney": ["azerbaijan", "burkina faso", "burundi", "central african republic", "chad", "kyrgyzstan", "malawi", "mali", "moldova", "niger", "north macedonia", "south sudan", "tajikistan", "turkmenistan"],
            "Deep Dive": ["andorra", "eswatini", "lesotho", "san marino", "uzbekistan", "vatican city"],
            "One in a Starillion": ["liechtenstein"],
        },
    }
        chosen_question_2 = random.choice(list(question_2.keys()))
        user_answer_2 = input(f"{chosen_question_2}")

        rarity = None
        for tier, answers in question_2[chosen_question_2].items():
            if user_answer_2 in answers:
                rarity = tier
                break

        if rarity:
            points = tier_points[rarity]
            score += points
            print(f"Rarity: {rarity} (+{points} light years! Total: {score})")
        else:
            print(f"Invalid answer! (+0 light years. Total: {score})")

        
        #travel_further = input("Travel further? (yes/no): ").strip().lower()
        #if travel_further == "yes":
        #   question_3 = {
        #   "Name a"
        #   }

    elif travel_further == "no":
        print(f"okay, ending the game. Total score: {score} light years.")

    else:
        print("say yes or no")

elif play == "no":
    print("okay...")
else:
    print("say yes or no")
