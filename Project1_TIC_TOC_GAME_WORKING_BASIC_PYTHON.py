
import numpy as np
user1=''
user2=''
user_choise_list=np.arange(0,10)
game_board=[]
List_with_already_data_is_done=[]
validate_user=False
game_on=True

def validate_user1_check(user1):
    validate_user_symbol=['*','X']
    if user1 in validate_user_symbol:
        return True
    else :
        return False


def user_ask():
    global user1,user2,validate_user
    validate_user1=False
    while validate_user1==False:
        user1=input("user1 assign your symbol")
        validate_user1=validate_user1_check(user1)
        if (validate_user1==False):
            print("you can give Onlu * or X")

    if user1=='*':
        user2='X'
    else:
        user2='*'
    print ("user1: symbol=",user1, "user2: symbol=",user2)



def create_game_board():
    global game_board
    game_board=[[7,8,9],
                [6,5,4],
                [3,2,1]]

    return game_board

def print_game_board(game_board):
    for row in game_board:
        print(" | ".join (str(column) for column in row))
        print("-"*13)

def user_chose_index(game_user):
    user_input_in_int_with_range=False
    while user_input_in_int_with_range==False:
        user_input=input("enter your input {game_user}:".format(game_user=game_user))

        if(user_input.isdigit()==True):
            user_input=int(user_input)
            if(user_input in range(1,10)):
                if(user_input  not in List_with_already_data_is_done):
                    List_with_already_data_is_done.append(user_input)
                    user_input_in_int_with_range = True
                    return user_input
                else:
                    user_input_in_int_with_range = False
                    print("please enter  int value which is not in game board")
            else:
                user_input_in_int_with_range=False
                print("please enter  int value and range 1 to 9")
        else:
            print("please enter int value in")
            user_input_in_int_with_range = False


def replace_user_input_with_symbol(game_board,user_input,user):
    for row in range(len(game_board)):
            for column in range(len(game_board[row])):
                if game_board[row][column]==user_input:
                    game_board[row][column]=user
    return game_board

def user_want_end_game():
    input_var=input("you want to end the game then please enter Y or y")
    if input_var.upper()=="Y":
        return False
    else:
        return True


def check_winning_condition(game_board):
    for row in game_board:
        if (row[0]==row[1])and (row[0]==row[2]):
            return True
    for i in range(0,3):
      if(game_board[0][i]==game_board[1][i]==game_board[2][i]):
          return True
    if(game_board[0][0]==game_board[1][1]==game_board[2][2]):
        return True
    if (game_board[0][2] == game_board[1][1] == game_board[2][0]):
        return True
    return False


user_ask()

game_board=create_game_board()
print_game_board(game_board)
game_on=user_want_end_game()
if(game_on==True):
    print("enjoy the game")
else:
    print("thnks for enter the game")


User_list=[user1,user2]
check_win_game=False
while ((game_on==True) and (len(List_with_already_data_is_done)<9) and (check_win_game==False)):
    for game_user in User_list:
        user_input = user_chose_index(game_user)
        replace_user_input_with_symbol(game_board, user_input, game_user)
        print_game_board(game_board)
        if (len(List_with_already_data_is_done)>4):
            check_win_game=check_winning_condition(game_board)
            if(check_win_game==True):
                print("user win the game:congratulation ",game_user)
                break



    if (game_on==True) and (check_win_game!=True):
        game_on = user_want_end_game()


















