# Import random module to select card ranks and suits at random
import random

# Define card suits, face cards, and numeric ranks
suit = ["Clubs", "Spades", "Hearts", "Diamonds"]
faces = ["Jack", "Queen", "King", "Ace"]
numbers = [2,3,4,5,6,7,8,9,10]

# Draw one random card rank and suit
def draw():
    fanNum = random.choice(faces + numbers)
    su = random.choice(suit)
    return fanNum"of",su

draw()
