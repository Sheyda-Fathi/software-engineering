import random

def get_number():
    """get the user's guess number"""
    while True :
        try :
            user_guess = int(input("enter your guess number (between(1-100)):\n  "))
        except ValueError:
            print(" please enter a integer number.\n")
            continue
        if not 1 <= user_guess <= 100:
            print("the number should be between 1 and 100\n")
            continue
        return user_guess

def check_number(guess,answer):
    """check the random number with user_guess"""
    if guess < answer:
        print("up please")
        return False
    elif guess > answer :
        print("down please")
        return False
    return True

def play_game():
    """play game and return total number of guess"""
    answer = random.randint(1,100)
    counter = 0
    while True :
        guess = get_number()
        counter+=1
        if check_number (guess,answer):
            print('done !')
            print(f"\n found the number with {counter} attempts")
            break
        


def main():
    """main function of  guess number game"""
    while True :
        print(40*"*")
        print("hello , welcome to our game\n")
        print(40*"*")
        play_game()
        again = input("wanna play again?(Press enter as yes , type q to quit)").strip().lower()
        if again == 'q':
            print("well, goodbye then")
            break

if __name__ == "__main__":
    main()