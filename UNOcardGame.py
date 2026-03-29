import random
#UNO CARD GAME
# Copy and pase code here from Part 1: Create a Deck.

# List of possible card values
UNO_values = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
              "Skip", "Reverse", "Draw Two"]
UNO_colors = ["Red", "Green", "Yellow", "Blue"]
UNO_wilds = ["Wild", "Wild Draw Four"]

# List of possible suits (H = Hearts, S = Spades, C = Clubs, D = Diamonds)
#A single UNO card with the color and the value 
class Card:
    def __init__(self, value, color):
        self.value = value
        self.color = color
        
    def __repr__(self):
        if self.color =="Wild":
            return f"{self.value}"
        return f"{self.color} {self.value}"
        
#Creates a deck of cards with the shuffle and deal
class Deck:
    def __init__(self):
        self.cards = []
        
    def __repr__(self):
        return f"Deck of {len(self.cards)} cards."
#creates all UNO cards        
    def create_deck(self):
        for color in UNO_colors:
            self.cards.append(Card("0",color))
            for value in UNO_values[1:10]:
                self.cards.append(Card(value, color))
                self.cards.append(Card(value, color))
            for value in UNO_values[10:]:
                self.cards.append(Card(value, color))
                self.cards.append(Card(value, color))

        for i in range(4):
            self.cards.append(Card("Wild", "Wild"))
            self.cards.append(Card("Wild Draw Four", "Wild"))
#randomly shuffles the deck
    def shuffle(self):
        random.shuffle(self.cards)
        
#removes and returns the top card from the deck        
    def deal_one(self):
        if self.cards: 
            return self.cards.pop(0)
        else:
            return None

#Creates a player's hand that will "play" cards 
class Hand:
    def __init__(self, owner="Player"):
        self.owner = owner
        self.cards= []
    def __repr__(self):
        return f"{self.owner}'s hand: {self.cards}"
#adds a card to this player's hand
    def add_card(self, card):
        self.cards.append(card)
        
#Removes a card form this player        
    def remove_card(self,card):
        self.cards.remove(card)

#Checks if player can play any card based on current color or value
    def has_playable_cards(self,current_color, current_value):
        for card in self.cards:
            if (card.color == current_color or card.value == current_value or card.color == "Wild"):
                return True
        return False
        
#This is the main class controlling the turns, logic, and rules        
class UnoGame:
    def __init__(self, num_players):
        self.num_players = num_players
        self.deck = Deck()
        self.deck.create_deck()
        self.deck.shuffle()
        self.hands = []
        for i in range(num_players):
            self.hands.append(Hand(f"Player {i+1}"))
        for deal in range(7):
            for player_index in range(self.num_players):
                card = self.deck.deal_one()
                self.hands[player_index].add_card(card)
        self.discard = [self.deck.deal_one()]
        self.current_color = self.discard[-1].color
        self.current_value = self.discard[-1].value
        self.direction = 1
        self.current_player =0
        print("Game starting!")
        print(f"Starting card: {self.discard[-1]}")

#move the turn to the next player in the current direction        
    def next_player(self):
            self.current_player = (self.current_player + self.direction) % self.num_players
#lets players draw a card form the deck, or reshuffles if the deck is empty
    def draw_card(self, player_index):
            card = self.deck.deal_one()
            if card is None:
                if len(self.discard)>1:
                    
                    top = self.discard.pop()
                    self.deck.cards = self.discard
                    random.shuffle(self.deck.cards)
                    self.discard = [top]
                    card = self.deck.deal_one()
                else:
                    print("No more cards to draw. Skipping your turn.")
                    return None
            self.hands[player_index].add_card(card)
            return card
    #This method will handle applying a card and its effects like skip, reverse, draw, etc.  

#plays a card, updates the color and value, and applies the special effects
    def play_card(self, player_index, card):
            hand = self.hands[player_index]
            hand.remove_card(card)
            self.discard.append(card)
            self.current_color = card.color
            self.current_value = card.value
            if card.value == "Reverse":
                self.direction *=-1
                print("Play direction reversed!")
                if self.num_players == 2:
                    print("Only 2 players. Next player skipped!")
                    self.next_player()
            elif card.value == "Skip":
                print("Next player is skipped!")
                self.next_player()
            elif card.value == "Draw Two":
                self.next_player()
                print(f"{self.hands[self.current_player].owner} draws 2 cards!")
                for i in range(2):
                    self.draw_card(self.current_player)
            elif card.value == "Wild":
                if player_index == 0:
                    new_color = input("Choose a color (Red/Green/Yellow/Blue):").capitalize()
                else:
                    new_color = random.choice(UNO_colors)
                self.current_color = new_color
                print(f"Color changed to {new_color}")
            elif card.value == "Wild Draw Four":
                if player_index == 0:
                    new_color = input("Choose a color (Red/Green/Yellow/Blue): ").capitalize()
                else:
                    new_color = random.choice(UNO_colors)
                self.current_color = new_color
                print(f"Color changed to {new_color}")
                self.next_player()
                print(f"{self.hands[self.current_player].owner} draws 4 cards!")
                for i in range(4):
                    self.draw_card(self.current_player)
                self.next_player()
                
#handles a single player's turn, including choosing playable cards and drawing
    def player_turn(self, player_index):
            print("-" *40)
            player = self.hands[player_index]
            print(f"\n{player.owner}'s turn.")
            print(f"Top card: {self.discard[-1]}")
            print(f"Current color: {self.current_color}")
            print(player)
            if player_index == 0:
                playable = []
                for card in player.cards:
                    if card.color == self.current_color or card.value ==self.current_value or card.color == "Wild":
                        playable.append(card)
                if not playable:
                        print("No playable cards. Drawing a card...")
                        new_card = self.draw_card(player_index)
                        print(f"You drew: {new_card}")
                        if new_card.color == self.current_color or new_card.value == self.current_value or new_card.color == "Wild":
                            play = input("Play drawn card? (yes/no):").lower()
                            if play == "yes":
                                self.play_card(player_index, new_card)
                        return
                print("Playable cards:")
                index = 0
                for card in playable:
                    print(str(index)+ ": "+ str(card))
                    index +=1
                try:
                    choice = int(input("Enter the number of the card to play, or -1 to draw: "))
                except ValueError:
                    print("Invalid input. Drawing a card instead")
                    choice = -1
                
                if choice < -1 or choice>= len(playable):
                    print("Invalid choice. Drawing a card instead.")
                    choice = -1
                
                if choice == -1:
                    new_card = self.draw_card(player_index)
                    print(f"You drew: {new_card}")
                    if new_card.color == self.current_color or new_card.value == self.current_value or new_card.value=="Wild":
                        play = input("Play drawn card (yes/no): ").lower()
                        if play == "yes":
                            self.play_card(player_index, new_card)
                else:
                    chosen_card = playable[choice]
                    self.play_card(player_index, chosen_card)
            else:
                playable = []
                for card in player.cards:
                    if card.color == self.current_color or card.value == self.current_value or card.color == "Wild":
                        playable.append(card)
                if playable:
                    chosen = playable[0]
                    print(f"{player.owner} plays {chosen}")
                    self.play_card(player_index, chosen)
                    if chosen.color == "Wild":
                        new_color = random.choice(UNO_colors)
                        self.current_color = new_color
                        print(f"Color changed to {new_color}")
                else:
                    new_card = self.draw_card(player_index)
                    print(f"{player.owner} draws a card: {new_card}")
                    if new_card.color == self.current_color or new_card.value == self.current_value or new_card.color == "Wild":
                        print(f"{player.owner} plays drawn card {new_card}")
                        self.play_card(player_index, new_card)

#Checks if any player has won or says UNO
    def check_winner(self):
            for hand in self.hands:
                if len(hand.cards)==0:
                    print(f"\n{hand.owner} has won the game!")
                    return True
                elif len(hand.cards)==1:
                    print(f"{hand.owner} says: UNO!")
            return False
            
#Starts the game loop until someone wins            
    def start_game(self):
            game_over = False
            while not game_over:
                self.player_turn(self.current_player)
                game_over =self.check_winner()
                self.next_player()
                
            
#Main Program that asks for number of players 
while True:
    try:
        num_players = int(input("How many players are there? (between 2-4 players only): "))
        if 2 <=num_players <=4:
            break
        else:
            print("Please enter a number between 2 and 4.")
    except ValueError:
        print("Invalid Input. Please enter a number.")
        
#officially starts the game of UNO        
game = UnoGame(num_players)
game.start_game()