import random
from hardware_files.improved_hw import rotate_left_servo, rotate_right_servo

SPEED = 10
SLEEP_TIME = 0.45
SPIN_TIME = 0.6



def shuffle(left_deck, right_deck):
    
    from hardware_files.improved_hw import initialize_servos, stop_servos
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
