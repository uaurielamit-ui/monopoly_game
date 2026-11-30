import data

def start(player):
    balance = player["balance"] + 200
    player["balance"] = balance
    print("you move in start point you add 200 to bakance")

def avalable_asets(player,asets):
    if player["balance"] >= asets["price"]:
        ok = False
        while not ok:
            choice = input(f"to by this assets press 1: to pass pres 2: ")
            if choice == "1":
                player ["balance"] -= asets["price"]
                asets["owner"] = player["name"]
                print("The property was purchased.")
                return
            elif choice == "2":
                ok = True
        
        #     ok = True
        # elif choice == "2":
        #     ok = True



def pay_rent(player, owner, place):
    player["balance"] -= place["rent"]
    owner["balance"] += place["rent"]
    print(f"{place["rent"]} pay rent to the owwner")



def collect_fee(player, place):
    player["balance"] -= place["amount"]


def maneg_turn(player, data ,player2):
    status = data[player["place"] - 1]
    # for i in range(1,25):
    #     if i == player["place"]:
    #         status = data[i-1]
    # if status["type"] == "start":
    #     start(player)
    if status["type"] == "property":
        if status["owner"] == None:
            avalable_asets(player,status)
        elif status["owner"] != player["name"] and status["owner"]!= None:
            pay_rent(player,player2,status)
    elif status["type"] == "tax":
        collect_fee(player, status)
    else:
        return
        


