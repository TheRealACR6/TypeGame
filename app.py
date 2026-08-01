import time
import random

subjects = ["She", "My dog Cody", "Charlie", "Stephen Hawking", "My girlfriend"]
predicates = ["sells", "steps on", "likes to check out", "does", "collects"]
objects = ["seashells", "bees", "rocks", "drugs", "skate tricks"]
compliments = ["at the seashore.", "in Ireland.", "over there.", "in dark alleyways.", "over here.", "at children's hospitals.", "in gym class."]

times = []

def answer(sentence, i):
    start_time = time.time()
    user_answer = input(">> ")
    elapsed = time.time() - start_time
    if user_answer == sentence:
        print(f"Correct! Answered in {elapsed} seconds!")
        times.append(elapsed)
    else:
        print(f"Incorrect! Answered in {elapsed} seconds!")
        times.append(elapsed)
    if i == 4:
        added_time = 0
        for answer_time in times:
            added_time += answer_time
        average_time = added_time / len(times)
        print(f"Average answer time = {average_time}.")
        times.clear()

def generate_sentence(difficulty, i):
    if difficulty == 1:
        subjects_randy = random.randint(0, len(subjects) - 1)
        subject = subjects[subjects_randy]

        predicates_randy = random.randint(0, len(predicates) - 1)
        predicate = predicates[predicates_randy]

        objects_randy = random.randint(0, len(objects) - 1)
        the_object = objects[objects_randy]

        sentence = f"{subject} {predicate} {the_object}"
        print(sentence)
        answer(sentence, i)

    elif difficulty == 2:
        subjects_randy = random.randint(0, len(subjects) - 1)
        subject = subjects[subjects_randy]

        predicates_randy = random.randint(0, len(predicates) - 1)
        predicate = predicates[predicates_randy]

        objects_randy = random.randint(0, len(objects) - 1)
        the_object = objects[objects_randy]

        compliments_randy = random.randint(0, len(compliments) - 1)
        compliment = compliments[compliments_randy]

        sentence = f"{subject} {predicate} {the_object} {compliment}"
        print(sentence)
        answer(sentence, i)

def get_difficulty():
    while True:
        game_difficulty = input("Game difficulty (EASY or HARD): ").upper()
        if game_difficulty == "EASY":
            for i in range(5):
                generate_sentence(1, i)
        elif game_difficulty == "HARD":
            for i in range(5):
                generate_sentence(2, i)
        else:
            print("Invalid difficulty")

print("Funny silly typing game")
get_difficulty()