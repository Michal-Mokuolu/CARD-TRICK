# CardTrick.py

import random

def main():
    # Declare variables
    column = 0
    loopCounter = 0

    # Declare the deck list
    deck = [0] * 52

    # Declare a 7 row by 3 column list
    play = [[0, 0, 0] for _ in range(7)]

    # Openning message
    print("Welcome.  I'm not the latest development in AI, but ")
    print("I'm a computer program that can perform a card trick.")
    print("Let's begin!")
    print()
    print("Building the deck of cards...")

    # Call BuildDeck()
    deck = BuildDeck(deck)

    print("Done! \n")
    seeDeck = input("Now would you like to see the deck (y/n)?")

    # Call PrintDeck()
    if seeDeck.lower() == 'y':
        PrintDeck(deck)

    # Begin the main card trick loop
    for loopCounter in range(3):
        # Call Deal()
        Deal(deck, play)

        # Input validation loop
        while True:
            try:
                column = int(input("\nWhich column is your card in (0, 1, or 2)?: "))
                if column in [0, 1, 2]:
                    break
                else:
                    print("Enter either 0, 1, or 2.")
            except ValueError:
                # Handle non-numeric input
                print("Invalid. Enter number 0, 1, or 2.")

        # Call PickUp()
        PickUp(deck, play, column)

    # Call SecretCard()
    SecretCard(deck)

    print("Thank you for playing the card trick!")


def PrintCard(card):
    rank = card % 13
    suit = card // 13

    if rank == 0:
        rankString = "King"
    elif rank == 1:
        rankString = "Ace"
    elif rank == 11:
        rankString = "Jack"
    elif rank == 12:
        rankString = "Queen"
    else:
        rankString = str(rank + 1)

    if suit == 0:
        suitString = "Clubs"
    elif suit == 1:
        suitString = "Diamonds"
    elif suit == 2:
        suitString = "Hearts"
    else:
        suitString = "Spades"

    # Format: rank right-justified (6), "of" centered (4), suit left-justified (9)
    print(f"{rankString:>6} {'of':^4} {suitString:<9}", end='')


def BuildDeck(deck):
    # Define local variables
    used = [0] * 52
    card = 0
    i = 0

    # Generate cards until the deck is full of integers
    while i < 52:
        # Generate a random integer between 0 and 51
        card = random.randint(0, 51)

        # Test to see if the value has already been used
        # If not, add it to the deck
        if used[card] == 0:
            used[card] = 1
            deck[i] = card
            i += 1

    # End while loop
    return deck


def PrintDeck(deck):
    # Define local variables
    card = 0

    for card in range(52):
        PrintCard(deck[card])
        if (card + 1) % 3 == 0:
            print()
        else:
            print("   ", end='')

    # End for loop


def Deal(deck, play):
    # Define local variables
    card = 0

    # Deal the cards from the deck to the play list
    print()
    print("   Column 0               Column 1               Column 2")
    print("==============================================================")

    for row in range(7):
        for col in range(3):
            play[row][col] = deck[card]
            PrintCard(deck[card])
            card += 1
            if col < 2:
                print("   ", end='')
        print()

    # End nested for loop structure


def PickUp(deck, play, column):
    # Define local variables
    card = 0
    row = 0

    # Identify the order of columns to pick up
    columns = [0, 1, 2]
    columns.remove(column)
    first = columns[0]
    last = columns[1]

    # Now pick up cards from the play list by column and put them in deck
    for row in range(7):
        deck[card] = play[row][first]
        card += 1
    for row in range(7):
        deck[card] = play[row][column]
        card += 1
    for row in range(7):
        deck[card] = play[row][last]
        card += 1

    # The rest of the undealt cards are added back to the deck
    for i in range(21, 52):
        deck[card] = deck[i]
        card += 1

    # End for loop structure


def SecretCard(deck):
    # Define local variables
    card = 0

    print()
    print("Finding secret card...")
    for card in range(0, 10):
        PrintCard(deck[card])
        print()

    print("Your secret card is: ", end='')
    PrintCard(deck[10])
    print()


main()
