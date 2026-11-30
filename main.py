import data
import maneg

def main():
    print("="*30)
    print("      ***MONOPOLY GAME***")
    print("="*30)
    player1 = data.make_player()
    player2 = data.make_player()
    to_end = False
    end = 100
    while not to_end:
        end  -= 1
        if end == 0:
            break
        input("press enter to roll the dice ")
        dise = data.roll_dise()
        data.maneg_place(dise,player1)
        maneg.maneg_turn(player1 ,data.BOARD, player2)
        if player1["balance"] < 0:
            print (f"the winner is {player2["name"]}")
            to_end = True
        input("press enter to roll the dice ")
        dise = data.roll_dise()
        data.maneg_place(dise,player2)
        maneg.maneg_turn(player2 ,data.BOARD, player1)
        if player1["balance"] < 0:
            print (f"the winner is {player2["name"]}")
            to_end = True
        print(f"""
        player {player1["name"]} have: {player1["balance"]} end now in place {player1["place"]}
        player {player2["name"]} have: {player2["balance"]} end now in place {player2["place"]}
        """)

         


main()