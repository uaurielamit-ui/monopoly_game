from random import randint
import maneg

BOARD = [
  {"name": "התחלה", "type": "start"},
  {"name": "קריית שמונה", "type": "property", "price": 60, "rent": 15, "owner": None},
  {"name": "צפת", "type": "property", "price": 80, "rent": 20, "owner": None},
  {"name": "טבריה", "type": "property", "price": 100, "rent": 25, "owner": None},
  {"name": "מס הכנסה", "type": "tax", "amount": 150},
  {"name": "תחנת רכבת הגליל", "type": "property", "price": 200, "rent": 50, "owner": None},
  {"name": "עכו", "type": "property", "price": 120, "rent": 30, "owner": None},
  {"name": "נהריה", "type": "property", "price": 140, "rent": 35, "owner": None},
  {"name": "כרמיאל", "type": "property", "price": 140, "rent": 35, "owner": None},
  {"name": "חיפה", "type": "property", "price": 180, "rent": 45, "owner": None},
  {"name": "חדרה", "type": "property", "price": 180, "rent": 45, "owner": None},
  {"name": "נתניה", "type": "property", "price": 200, "rent": 50, "owner": None},
  {"name": "חניה חופשית", "type": "parking"},
  {"name": "אשקלון", "type": "property", "price": 220, "rent": 55, "owner": None},
  {"name": "אשדוד", "type": "property", "price": 240, "rent": 60, "owner": None},
  {"name": "באר שבע", "type": "property", "price": 260, "rent": 65, "owner": None},
  {"name": "מס עירייה", "type": "tax", "amount": 100},
  {"name": "תחנת רכבת גוש דן", "type": "property", "price": 200, "rent": 50, "owner": None},
  {"name": "רחובות", "type": "property", "price": 260, "rent": 65, "owner": None},
  {"name": "ראשון לציון", "type": "property", "price": 280, "rent": 70, "owner": None},
  {"name": "רמת גן", "type": "property", "price": 300, "rent": 75, "owner": None},
  {"name": "הרצליה", "type": "property", "price": 320, "rent": 80, "owner": None},
  {"name": "תל אביב-יפו", "type": "property", "price": 350, "rent": 90, "owner": None},
  {"name": "ירושלים", "type": "property", "price": 400, "rent": 100, "owner": None},
]





def make_player():
    name = input("enter your name: ")
    player = {"name": name, "balance": 1500, "place": 1}
    return player


def roll_dise():
    dise1 = randint(1,6)
    dise2 = randint(1,6)
    print(f"your dice {dise1}, {dise2}")
    return dise1 + dise2

def maneg_place(dise, player):
    base = 24
    place = player["place"] + dise
    if place > 24 :
        place = place - base
        maneg.start(player)
    player["place"] = place 