

def get_participants():
    participants = []

    for i in range(5):
        name = input("Enter participant name: ")
        participants.append(name)

    return participants

import random

def create_matches(participants):
    receivers = participants.copy()

    random.shuffle(receivers)

    return receivers


















