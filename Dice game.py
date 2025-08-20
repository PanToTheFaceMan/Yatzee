import random

round_num = 0

def die_roll(keep=None):
    dice = [] # an empty list to store the dice values
    for i in range(5): # loops 5 times to roll 5 dice
        if keep and keep[i]: # if keep is not none and the value at index i in keep is not zero
            # if the user wants to keep a specific die, use that value
            dice.append(keep[i]) # otherwise roll a new die
        else:
            dice.append(random.randint(1, 6)) #roll a die with a random value between 1 and 6
    return dice # This funcion returns the list of the rolled dice, so it can be used later in the game

# basicly saying that it will roll 5 dice, and if you want to keep some (i) then you can pass them in the keep list

def play_Yahtze():
    global round_num
    dice = die_roll()
    round_num += 1
    print(f"Round {round_num}: You rolled {dice}") # Display the rolled dice
    for reroll in range(2):  # Allow up to 2 rerolls
        keep_input = input("Enter dice to keep (1-5, space separated) or press enter to reroll all: ") # Get user input for which dice to keep
        keep = [0] * 5 # Initialize the keep list with zeros
        if keep_input.strip(): # if the input is not empty
            for pos in keep_input.split(): # Split the input by spaces, Split means that it will split the input by spaces
                idx = int(pos) - 1 # Convert the input to an intager and adjust for zero-based index, zero-based index means that the first element is at index 0
                if 0 <= idx < 5: # check if the index is valid by checking if it is between 0 and 4
                    keep[idx] = dice[idx] # keep the dice at the specified index (thats what idx means lol)
        dice = die_roll(keep) # Reroll the dice, keeping the specified ones by passing the keep list
        print(f"After reroll {reroll + 1}: {dice}") # DIsplay the dice after the rerool
    print("Final roll:", dice) # Display the final roll

play_Yahtze()