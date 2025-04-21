import random
import time


# function to simulate human-like riffle shuffle using chunks of 1-4 cards from either side
def shuffle(left_deck, right_deck):
    shuffled_deck = []
    random.seed(time.time())
    
    # Loop until both left and right decks are empty
    while left_deck or right_deck:
        # Decide which side to take cards from
        if not left_deck: # If left is empty, pick from right
            side = 'right'
        elif not right_deck: # If right is empty, pick from left
            side = 'left'
        else:
            side = random.choice(['left', 'right']) # If both have cards, rnadomly choose one or other
        
        # Pick how many cards to take
        if side == 'left': # Left deck
            take = min(random.randint(1,4), len(left_deck)) # Get # of cards to take, but not more than what's left
            chunk = left_deck[:take] # Slices that many cards from top of left deck
            left_deck = left_deck[take:] # Remove these cards from left_deck
        else: # Right deck
            take = min(random.randint(1,4), len(right_deck))
            chunk = right_deck[:take]
            right_deck = right_deck[take:]
            
        shuffled_deck.extend(chunk) # Add the selected cards in chunk to shuffled_deck (center)
        
    return shuffled_deck # Return final shuffled_deck list
        
            
