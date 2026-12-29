import random

def play_game():
    lucky_num=random.randint(1,50)

    print("===WELCOME TO NUMBER GUESSING GAME===")

    while True:
        user_num=int(input("GUESS THE LUCKY NUMBER:  "))

        if user_num == lucky_num:
            print("YOU WON. GAME OVER!!")
            break;
        elif user_num < lucky_num:
            print("GUESS IS TOO LOW")
        else:
            print("GUESS IS TOO HIGH")
    print("===THANK YOU FOR PLAYING NUMBER GUESSING GAME")

play_game()