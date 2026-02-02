from game_art import art, vs
from game_data import data
import random 

print(art)
print("\n")

def get_random_data():
    return random.choice(data)
        
def game_function():
    score = 0
    game_over = False
    
    while not game_over: 
        data_A = get_random_data()
        data_B = get_random_data()
        
        while data_A == data_B:
            data_B = get_random_data()
            
        print(f"Compare A: {data_A['name']} , a {data_A['description']} , from {data_A['country']}")
        print(vs)
        print(f"Compare B: {data_B['name']} , a {data_B['description']} , from {data_B['country']}")

        while True:
            print("\n")
            user_answer = input("Who has more followers? Type 'A' or 'B': ").upper()
            if user_answer in ['A' , 'B']:
                break
            print("Invalid Input.")
        
        correct_answer = "A" if data_A['follower_count'] > data_B['follower_count'] else "B"
        
        if user_answer == correct_answer:
            score += 1
            print(f"You're right! Current Score: {score}")
            print("\n")  
        else:
            print(f"Sorry! You lose! Current Score: {score}")
            game_over = True

game_function()