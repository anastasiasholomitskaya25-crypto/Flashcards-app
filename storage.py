import json
import os
def load_decks(filename="decks.json"):
    if not os.path.exists(filename):
        return({})
    else:
        with open(filename, "r", encoding="utf=8") as file:
            return(json.load(file))
def save_deck(deck_name, cards, filename="decks.json"):
    data = load_decks(filename)
    data[deck_name] = cards
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
test = save_deck("English words",[{"q": "Cell", "a": "клетка"}])


    

