import time
import random

class CardPile:
    def __init__(self):
        self.items = []
        #new var
        self.revealed_cards = []
        #
    def add_top(self, item):
        self.items.insert(0, item)

    def add_bottom(self, item):
        self.items.append(item)

    def remove_top(self):
        if len(self.items) != 0:
            return self.items.pop(0)
        else:
            return None

    def remove_bottom(self):
        if len(self.items) != 0:
            return self.items.pop()
        else:
            return None

    def size(self):
        return len(self.items)

    def peek_top(self):
        if len(self.items) != 0:
            return self.items[0]
        else:
            return None

    def peek_bottom(self):
        if len(self.items) != 0:
            return self.items[-1]
        else:
            return None
    #added methods
    def card_is_revealed(self, revealed_card):
        self.revealed_cards.append(revealed_card)

    def remove_card_revealed(self):
        if len(self.revealed_cards) != 0:
            return self.revealed_cards.pop(0)
        else:
            return None
        
    def remove_card_revealed_bottom(self):
        if len(self.revealed_cards) != 0:
            return self.revealed_cards.pop()
        else:
            return None
        
    def test(self):
        return self.revealed_cards

    def make_empty(self):
        self.revealed_cards = []

    def peek_revealed(self):
        if len(self.revealed_cards) != 0:
            return self.revealed_cards[-1]
        else:
            return None

    def peek_revealed_top(self):
        if len(self.revealed_cards) != 0:
            return self.revealed_cards[0]
        else:
            return None
    def reveal_size(self):
        return len(self.revealed_cards)
    #
    def print_all(self, index):
        if len(self.items) != 0:
            if index == 0:
                output = ([str(self.items[0])] +
                          ["]" for unturned_cards in range(1, self.size())])
            else:
                output = (["[" for unturned_cards in range(1, self.size())] +
                          [str(self.revealed_cards)])
            print("".join(output))
        else:
            print()
    
class Solitaire:
    def __init__(self, cards):
        self.piles = []
        #these are new var I made.
        self.suit_piles = {'♥H': 0, '♦D': 0, '♣C': 0, '♠S': 0}
        #
        self.number_cards = len(cards)
        self.number_piles = 8
        self.max_number_moves = self.number_cards * 3
        for _ in range(self.number_piles):
            self.piles.append(CardPile())

        for index in range(24):
            self.piles[0].add_bottom(cards[index])
        start = 24
        for pile in range(1, 8):
            end = pile + start
            for card in range(start, end):
                if card == end - 1:
                    self.piles[pile].card_is_revealed(cards[card])
                self.piles[pile].add_bottom(cards[card])
                start = end

    def get_pile(self, index):
        return self.piles[index]
    
    #Altered the display
    def display(self):
        print()
        print(f"(0) Pick Up: ", end="")
        self.piles[0].print_all(0)
        print()
        for pile_number in range(1, self.number_piles):
            print(f"{pile_number}: ", end="")
            self.piles[pile_number].print_all(pile_number)
        print()
        print("(8) ♥H:", self.suit_piles['♥H'], "    (9) ♦D:", self.suit_piles['♦D'], "    (10) ♣C:", self.suit_piles['♣C'],
              "    (11) ♠S:", self.suit_piles['♠S'])
        print()
        
    def move(self, pile_1, pile_2):
        try:
            if pile_1 >= 0 and (pile_2 > 7 and pile_2 < 12):  #  move card to suit pile
                if pile_1 > 0:
                    card = self.piles[pile_1].peek_revealed()
                elif pile_1 == 0:
                    card = self.piles[pile_1].peek_top()
                if (((int(card[0]) - 1) == ((list(self.suit_piles.values()))[(int(pile_2) - 8)]))
                    and (((list(self.suit_piles.keys()))[(int(pile_2) - 8)]) == (card[1]))):
                    self.suit_piles[card[1]] = int(card[0])
                    self.piles[pile_1].remove_card_revealed_bottom()
                    if (self.piles[pile_1].size() > 0) or (pile_1 == 0):
                        self.piles[pile_1].card_is_revealed(self.piles[pile_1].remove_top())
                    for _ in range(1, self.piles[pile_1].reveal_size()):
                        self.piles[pile_1].remove_card_revealed_bottom()


            elif pile_2 > 0 and (pile_1 > 7 and pile_1 < 12):   #   move card from suit pile to piles
                card = self.piles[pile_2].peek_revealed()
                value_of_pile_1 = (list(self.suit_piles.values()))[(int(pile_1) - 8)]
                key_of_pile_1 = (list(self.suit_piles.keys()))[(int(pile_1) - 8)]

                if (((int(card[0]) - 1) == (value_of_pile_1))
                    and self.suit_compatibility(card[1], key_of_pile_1)):
                    
                    list_of_dict = [(v, k) for k, v in self.suit_piles.items()]
                    self.piles[pile_2].card_is_revealed(list_of_dict[(int(pile_1) - 8)])
                    self.piles[pile_2].add_bottom(self.piles[pile_2].peek_revealed())
                    self.suit_piles[key_of_pile_1] = ((value_of_pile_1) - 1)

            elif pile_1 == pile_2 == 0:  # Condition 1
                card = self.piles[0].remove_top()
                if card is not None:
                    self.piles[0].add_bottom(card)
                        
            elif pile_1 == 0 and pile_2 > 0:  # Condition 2
                card_1 = self.piles[0].peek_top()
                card_2 = self.piles[pile_2].peek_bottom()
                if card_2 == None:
                    self.piles[pile_2].make_empty()
                    self.piles[pile_2].card_is_revealed(self.piles[0].remove_top())
                    self.piles[pile_2].add_bottom(self.piles[pile_2].peek_revealed())
                elif card_1 is not None and (int(card_1[0]) == int(card_2[0]) - 1) and self.suit_compatibility(card_1[1], card_2[1]):
                    self.piles[pile_2].card_is_revealed(self.piles[0].remove_top())
                        
            elif pile_1 > 0 and pile_2 > 0:  # Condition 3
                card_1 = self.piles[pile_1].peek_revealed_top()
                card_2 = self.piles[pile_2].peek_revealed()

                if self.piles[pile_2].peek_bottom() == None:
                    self.piles[pile_2].make_empty()
                    for _ in range(self.piles[pile_1].reveal_size()):
                        self.piles[pile_2].card_is_revealed(self.piles[pile_1].remove_card_revealed())
                    self.piles[pile_1].card_is_revealed(self.piles[pile_1].remove_top())
                    self.piles[pile_2].add_bottom(self.piles[pile_2].peek_revealed())

                elif card_1 is not None and card_2 is not None and int(card_1[0]) == int(card_2[0]) - 1 and self.suit_compatibility(card_1[1], card_2[1]):
                    for _ in range(self.piles[pile_1].reveal_size()):
                        self.piles[pile_2].card_is_revealed(self.piles[pile_1].remove_card_revealed())
                    self.piles[pile_1].card_is_revealed(self.piles[pile_1].remove_top())
                    self.piles[pile_2].add_bottom(self.piles[pile_2].peek_revealed())
        except:
            print("Unavaliable move")


            
    #These are new method I made                
    def suit_compatibility(self, suit_1, suit_2):
        if suit_1 == "♥H" and (suit_2 == "♣C" or suit_2 == "♠S"):
            return True
        elif suit_1 == "♦D" and (suit_2 == "♣C" or suit_2 == "♠S"):
            return True
        elif suit_1 == "♣C" and (suit_2 == "♦D" or suit_2 == "♥H"):
            return True
        elif suit_1 == "♠S" and (suit_2 == "♦D" or suit_2 == "♥H"):
            return True
        elif suit_2 == "":
            return True
        return False
    
    #altered is_complete
    def is_complete(self):
        finished = 0
        for cards in list(self.suit_piles.values()):
            if cards == 13:
                finished += 1
        if finished == 4:
            return True
        return False
    #added time to play method
    def play(self):
        print("                     _     _     _     _   ")
        print("                    / \\   / \\   / \\   / \\  ")
        print("                   / A \\ / K \\ / Q \\ / J \\ ")
        print("                  (  ♥  )  ♠  )  ♦  )  ♣  ) ")
        print("                   \\ A / \\ K / \\ Q / \\ J / ")
        print("                    \\_/   \\_/   \\_/   \\_/  ")
        print()
        print("                        ____________")
        print("!***********************! SOLITARE !***********************!")
        print("                        ------------")
        move_number = 1
        start_time = time.time()  # Start the stopwatch
        while move_number <= self.max_number_moves and not self.is_complete():
            try:
            
                self.display()
                print("Round", move_number, "out of", self.max_number_moves, end = ": ")
                pile_1 = int(input("Move from pile no.: "))
                print("Round", move_number, "out of", self.max_number_moves, end = ": ")
                pile_2 = int(input("Move to pile no.: "))
                if (pile_1 >= 0 and pile_2 >= 0 and
                    pile_1 < (self.number_piles + 4) and pile_2 < (self.number_piles + 4)):
                    self.move(pile_1, pile_2)
                move_number += 1
            except:
                print('Invalid input')
                move_number -= 1
                
        end_time = time.time()  # Stop the stopwatch
        elapsed_time = end_time - start_time  # Calculate elapsed time
        if self.is_complete():
            print("You Won in", move_number - 1, "steps!")
            print("｡ﾟ( ﾟ^∀^ﾟ)ﾟ｡")
            print()
            minutes = elapsed_time / 60
            print(f"Time in minutes: {round(minutes, 2)}")
            print("Time in seconds: {:.2f} seconds".format(elapsed_time))

        else:
            print()
            print("You Lose!    ༼;´༎ຶ ۝ ༎ຶ༽")
            
def game():
    try_again = 'a'
    print("|  There are two option of Decks, one is the shuffled version. The other is the non_shuffled verserion.  |")
    print("|  The shuffle version has possiblities of impossiblities since there is no AI that prevents it.         |")
    print("|  The non_shuffled version is definitely winnable and it is more for testing certain function.          |")
    while try_again != 'N':
        print()
        type_of_deck = '0'
        while type_of_deck != '1' and type_of_deck != '2':
            type_of_deck = input("Enter 1 for shuffled and 2 for non shuffled: ")
        if type_of_deck == '1':
            cards = []
            for suit in ["♥H", "♦D", "♣C", "♠S"]:
                for value in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"]:
                    cards.append((value, suit))
            random.shuffle(cards)

        #test sample
        else:
            cards = []
            for value in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"]:
                for suit in ["♥H", "♦D", "♣C", "♠S"]:
                    cards.append((value, suit))

        game = Solitaire(cards)
        game.play()
        while try_again != 'N' and try_again != 'Y':
            try_again = input("Do you want to try again? Y/N: ")
            
    if try_again == 'Y':
        print()
        print("[***********************+ NEW GAME +***********************]")
    else:
        print()
        print("Game end")

game()
