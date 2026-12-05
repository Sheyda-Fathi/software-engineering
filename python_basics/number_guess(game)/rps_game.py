import random
CHOICES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def get_player_choice():
    """get the player choice"""
    choices = { '1':"rock" , '2':"paper" , '3':"scissors"}
    while True :
        player_choice = input("choice one of the number \n1)rock\n2)paper\n3)scissors\n").strip()
        if player_choice in choices :
            return choices[player_choice]
        print("invalid input.try again")


def decide_winner(player,computer):
    """decide who is the winner"""
    if player == computer:
        return 'tie'
    elif BEATS[player] == computer:
        return 'player'
    else:
        return 'computer'

def play_games():
    """after 3 times who wins the game"""
    scores = {'player':0 , 'computer':0}
    while max(scores.values()) < 2 :
        player= get_player_choice()
        computer= random.choice(CHOICES)
        print(f"computer move:'{computer}'")
        result = decide_winner(player,computer)
        if result=='tie':
            print("equal. play again")
        elif result =='player':
            scores['player']+=1
            print("you win this time")
        else:
            scores["computer"]+=1
            print('computer wins this time')
        
        print("-----------------------------------------------------")
        print(f"your total scores : {scores['player']}")
        print(f"computer total scores : {scores['computer']}\n")
        print("-----------------------------------------------------")
    
    if scores["player"] > scores["computer"]:
        print("you win")
    else:
        print("computer wins")



def main():
    """Main function of rock-paper-scissors game."""
    while True :
        print(40*"*")
        print("hello , welcome to our game\n")
        print(40*"*")
        play_games()
        again = input("wanna play again?(Press enter as yes , type q to quit)").strip().lower()
        if again == 'q':
            print("well, goodbye ")
            break

if __name__ == "__main__":
    main()
