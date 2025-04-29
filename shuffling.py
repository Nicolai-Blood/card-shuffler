import random
from python_hardware_files.improved_hw_test import rotate_left_servo, rotate_right_servo

SPEED = 9.5
SLEEP_TIME = 0.45
SPIN_TIME = 0.6



def shuffle(left_deck, right_deck):
    
    from python_hardware_files.improved_hw_test import initialize_servos, stop_servos
    initialize_servos()
    
    shuffled_deck = []
    
    while left_deck or right_deck:
        side = random.choice(['left', 'right'])

        if side == 'left' and left_deck:
            num_cards = random.randint(1, 4)
            num_cards = min(num_cards, len(left_deck))
            shuffled_deck.extend(left_deck[:num_cards])
            left_deck = left_deck[num_cards:]
            
            # Pass the constants to the function
            rotate_left_servo(SPIN_TIME, SLEEP_TIME)

        elif side == 'right' and right_deck:
            num_cards = random.randint(1, 4)
            num_cards = min(num_cards, len(right_deck))
            shuffled_deck.extend(right_deck[:num_cards])
            right_deck = right_deck[num_cards:]
            
            # Pass the constants to the function
            rotate_right_servo(SPIN_TIME, SLEEP_TIME)
            
    stop_servos()

    return shuffled_deck




# def shuffle(left_deck, right_deck):
#     shuffled_deck = []
    
#     # Perform a shuffle where 1-4 cards are chosen per rotation from either deck
#     while left_deck or right_deck:
#         side = random.choice(['left', 'right'])

#         if side == 'left' and left_deck:
#             num_cards = random.randint(1, 4)
#             num_cards = min(num_cards, len(left_deck))  # Don't pick more cards than available
#             shuffled_deck.extend(left_deck[:num_cards])
#             left_deck = left_deck[num_cards:]  # Remove the chosen cards
            
#             # After moving cards, rotate the left servo
#             rotate_left_servo()

#         elif side == 'right' and right_deck:
#             num_cards = random.randint(1, 4)
#             num_cards = min(num_cards, len(right_deck))  # Don't pick more cards than available
#             shuffled_deck.extend(right_deck[:num_cards])
#             right_deck = right_deck[num_cards:]  # Remove the chosen cards
            
#             # After moving cards, rotate the right servo
#             rotate_right_servo()

#     return shuffled_deck
