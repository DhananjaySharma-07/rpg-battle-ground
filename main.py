import time
import random
from char_data import characters # this fetches the desired details from the file named char_data 
import json
import os

class Player:
     def __init__(self, name, stats, health=100):
          self.name = name
          self.health = health
          self.character = stats["character"]
          self.dmg = stats["dmg"]
          self.heal = stats["heal"]
          self.defense = stats["defense"]
     def attack(self,enemy):   # we are adding critical hit, means in any random attack you will get twice damage
          damage = self.dmg - enemy.defense
          critical_hit = random.randint(1,5)  # 20% chances of getting this hit
          if critical_hit == 1:
               final_damage = damage*2
               enemy.health -= final_damage
               print("💥 CRITICAL HIT! DOUBLE Damage!")
               print(f"{self.name} attacked {enemy.name} by {final_damage} damage!")

          else:
               final_damage = random.randint(damage - 5 ,damage +5)
               if final_damage <= 0:
                    final_damage = random.randint(5,10)
               enemy.health -= final_damage
               print(f"{self.name} attacked {enemy.name} by {final_damage} damage!")

     def use_heal(self):
          actual_heal = random.randint(self.heal-5,self.heal+5)
          self.health += actual_heal
          if self.health >100:
               self.health = 100
          print(f"{self.name} ({self.character}) HEALED for {actual_heal} HP!")
          print(f"Current Health: {self.health}")
     def dodge(self):
          dodge = None
          toss = random.randint(1,2)
          if toss == 1:
               print(f" 💔hehe you are cooked 😂, will take twice the damage now..")
               dodge = "success"
          elif toss == 2:
               print("Nice luck, saved from next attack😜")
               dodge = "failed"
     def check_winner(self):
          if not self.player.is_alive():
               
               print("😞 You Lost")
               
          elif not self.bot.is_alive():
               print()
               time.sleep(2)
               print("🏆 You Won")
               

     def is_alive(self):
          return self.health > 0
     def show_health(self):
          # We want a bar of 20 blocks. 100 HP / 5 = 20 blocks.
          num_blocks = self.health // 5
          bar = "█" * num_blocks
          spaces = " " * (20 - num_blocks)
          print(f"{self.name} [{bar}{spaces}] {self.health}/100 HP")

class Game:
     def __init__(self, player, bot):
          self.player = player
          self.bot = bot
          self.dodge_state = None # Our "Post-it Note"

     def player_turn(self):
          print(f"\n--- {self.player.name}'s TURN ({self.player.character}) ---")
          print("1. Attack  |  2. Heal  |  3. Dodge")
        
          try:
               choice = input("Select Action: ")
               print()
               if choice == "1":
                    self.player.attack(self.bot)
                    self.bot.show_health()

               elif choice == "2":
                    self.player.use_heal()
                    self.player.show_health()
               elif choice == "3":
                    # This sets the state for the Bot's turn!
                    toss = random.randint(1, 2)
                    if toss == 1:
                         print("💨 SUCCESS! You'll dodge the next hit.")
                         self.dodge_state = "SUCCESS"
                    else:
                         print("😰 OOPS! You tripped. Double damage incoming!")
                         self.dodge_state = "FAIL"
               else:
                    print("Invalid choice, you wasted a turn!")
          except ValueError:
               print("Enter a number!")

     def bot_turn(self):
          if not self.bot.is_alive(): return
          print(f"\n--- {self.bot.name}'s TURN ({self.bot.character}) ---")
          print()
          time.sleep(1)

          # The Referee (Game) checks the Dodge State
          if self.dodge_state == "SUCCESS":
               print(f"🛡️ {self.player.name} dodged the attack! 0 Damage.")
               self.dodge_state = None # Reset the note!
        
          elif self.dodge_state == "FAIL":
               print(f"💥 CRITICAL! The Bot hits you while you're down!")
               # We manually call take_damage with double power
               double_dmg = self.bot.dmg * 2
               self.player.health -= double_dmg # Direct hit!
               print(f"Health: {self.player.health}")
               self.dodge_state = None # Reset the note!
        
          else:
               # Normal attack
               if self.bot.health <= 40:
                    ch = random.randint(1,3)
                    if ch == 1:
                         self.bot.use_heal()
                         print("Bot HEALED itself..")
                         self.bot.show_health()
                    elif ch == 2:
                         self.bot.use_heal()
                         print("Bot HEALED itself..")
                         self.bot.show_health()
                    elif ch == 3:
                         self.bot.attack(self.player)
                         self.player.show_health()
               else:
                    self.bot.attack(self.player)
                    self.player.show_health()

          

     def start(self,user_detail,filename):
          print()
          while self.player.is_alive() and self.bot.is_alive():
               self.player_turn()
               if self.bot.is_alive():
                    self.bot_turn()
        
          # End of game
          if self.player.is_alive():
               print("\n🏆 YOU WON!")
               user_detail['wins'] += 1
               user_detail['streak'] += 1
               time.sleep(2)
               print("-"*35,"GAME SUMMARY","-"*35)
               print(f"            Winner         :  {self.player.name}")
               print(f"            Remaining HP   :  {self.player.health}")
               print(f"            Character Used :  {self.player.character}")
               print("-"*85)
          else:
               print()
               print("\n💀 YOU DIED!")
               user_detail['losses'] += 1
               user_detail['streak']  = 0
               time.sleep(2)
               print("-"*35,"GAME SUMMARY","-"*35)
               print(f"            Winner         :  {self.bot.name}")
               print(f"            Remaining HP   :  {self.bot.health}")
               print(f"            Character Used :  {self.bot.character}")
               print("-"*85)
          print("Storing your data....")
          with open(filename,"w") as file:
               json.dump(user_detail,file)

     def clash_start(self,round):
          print()
          while  self.player.is_alive() and self.bot.is_alive():
               self.player_turn()
               if self.bot.is_alive():
                    self.bot_turn()
          # End of the Game... 
          if self.player.is_alive():
               print()
               print(f" 🏆 YOU WON ROUND : {round}") 
               print()
               input("Round Over!! press Enter to move ahead... ")
               return True, self.player.name, self.player.character

          else :
               print()
               print(f" 💀 YOU LOST ROUND : {round}")
               print()
               return False , self.bot.name, self.bot.character
          


          
               
def main():
     #---- EXECUTION ----
     try:
          print()
          name = input("Please enter your Name : ")
          user_menu, filename = load_stats(name)
          print()
          print("-"*25,"Welcome to RPG Battle Ground","-"*25)
          print()
          print(f"\nWelcome, {user_menu['name'].upper()}!")
          print(f"🏆 Wins: {user_menu['wins']} | 💀 Losses: {user_menu['losses']} | 🔥 Streak: {user_menu['streak']}")          
          while True:
               print()
               time.sleep(1)
               print("1. Play Game 🤖 ")
               print("2. See Leaderboard  🥇")
               print("3. Clash Battle 🛡️")
               print("4.quit")
               ch = get_valid_choice()
               if ch == 1:
                    time.sleep(1)
                    print("Let's go 🎮...")
                    character_detail = [
                    {"name": "DJ Alok", "role": "Healer", "dmg": "⬆⬆⬆", "heal": "⬆⬆⬆", "def": "⬆⬆"},
                    {"name": "Chrono", "role": "Tank", "dmg": "⬇", "heal": "⬇", "def": "⬆⬆⬆"},
                    {"name": "Hayato", "role": "Damage", "dmg": "⬆⬆⬆", "heal": "⬇", "def": "⬇"},
                    {"name": "K (Booyah)", "role": "Sustain", "dmg": "⬆", "heal": "⬆⬆⬆", "def": "⬆"},
                    {"name": "Skyler", "role": "Tank", "dmg": "⬆⬆", "heal": "⬆⬆", "def": "⬆⬆"},
               
                    ]
                    print(f"{'CHARACTER':<12}     |    {'ROLE':<10}   |    {'DMG':<5}     |    {'HEAL':<5}    |    {'DEF':<5}")
                    print("-"*80)
                    for index, c in enumerate(character_detail, start=1):
                         print(f"{index}. {c['name']:<12}     |    {c['role']:<10}   |    {c['dmg']:<5}     |    {c['heal']:<5}    |    {c['def']:<5}")
                    user_choice = int(input("Enter character number(1-5) : "))
               

                    # Setup player 1
                    selected_box = characters[str(user_choice)]
                    player1 = Player(user_menu['name'], selected_box)

                    # Setup Bot (Random)
                    bot_choice = random.choice(list(characters.keys()))
                    player2 = Player("BOT", characters[bot_choice])
                    print(f"Bot chose {player2.character}")

                    # --- Step 2: Create Game system --- 
                    # We pass the two players into the game machine
                    my_battle = Game(player1,player2)

                    # --- Step 3: Turn the key! ---
                    my_battle.start(user_menu,filename)
               elif ch == 2:
                    time.sleep(1)
                    print()
                    print("Here is the leaderboard ..... \n")
                    show_leaderboard()
                    input("press enter to go to menu...")
               elif ch == 3:
                    clash_battle(user_menu,filename)
               elif ch == 4:
                    print("Goodbye 😔, please come back soon 🥺..")
                    break

               else:
                   print("Invalid choice yrr. you can only choose from (1-3)")
     except ValueError:
          print("Invalid choice...")


def load_stats(name):
    # Keep your original path logic
    filename = f"players/{name.strip().lower()}.json"      
    
    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                # If file is NOT empty, it returns here
                return json.load(file), filename
        except (json.JSONDecodeError, ValueError):
            # If file IS empty or corrupted, it prints this and moves to the 'else' logic
            print(f"⚠️ Warning: {filename} was empty/corrupted. Resetting...")
               
    # This part handles both 'New User' and 'Corrupted/Empty File'
    print()
    print("It seems like you are new here. So let's sign you up ! 🫡")
    
    # Ensure folder exists so it doesn't crash on 'open'
    if not os.path.exists("players"):
        os.makedirs("players")

    new_player = {"name": name, "wins": 0, "losses": 0, "streak": 0}     
    with open(filename, "w") as file:
        json.dump(new_player, file, indent=4)
        
    # Directly return the dictionary and filename
    return new_player, filename
     
def show_leaderboard():
     try:

          if not os.path.exists("players"):
             print("\n--- 🏆 Leaderboard ---")
             print("No players have registered yet! 📭")
             return # This stops the function safely
          all_players = []

          # 1. Get a list of all files in the 'players' folder
          files = os.listdir("players")

          for file in files:
               if file.endswith(".json"): # Only read json file
                    with open(f"players/{file}","r") as f:
                         data = json.load(f)
                         all_players.append(data)

          # 2. The sort by 'wins' (highest first) and then 'streak' (tie-breaker)
          all_players.sort(key=lambda x: (x['wins'], x['streak']), reverse=True)

          # 3. UI display
          print("\n"+"-"*35)
          print()
          print("        🏆 LEADERBOARD 🏆")
          print("\n"+"-"*35)
          print(f" {'Rank':<5} {'Name':<12} {'Wins':<5} {'Streak':<5}")
          print("-"*35)

          for i, p in enumerate(all_players, start=1):
               print(f"{i:<5}  {p['name']:<12} {p['wins']:<5} {p['streak']:<5}")
          print("="*35)
     except json.JSONDecodeError:
          print("   It SEEMS LIKE there is some PROBLEM in database....")
          print("YOU ENJOY YOUR GAME, LET ME CHECK 🫸")
def get_valid_choice():
    while True:
        ch = input("Enter your choice : ")
        
        if ch.isdigit() and int(ch) in [1,2,3,4]:
            return int(ch)
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")

def clash_battle(user_detail,filename):
     player_win = 0
     bot_win = 0
     round = 1
     print()
     print("SELECT YOUR CHARACTER BELOW 👇")
     print()
     character_detail = [
     {"name": "DJ Alok", "role": "Healer", "dmg": "⬆⬆", "heal": "⬆⬆⬆", "def": "⬆⬆"},
     {"name": "Chrono", "role": "Tank", "dmg": "⬇", "heal": "⬇", "def": "⬆⬆⬆"},
     {"name": "Hayato", "role": "Damage", "dmg": "⬆⬆⬆", "heal": "⬇", "def": "⬇"},
     {"name": "K (Booyah)", "role": "Sustain", "dmg": "⬆", "heal": "⬆⬆⬆", "def": "⬆"},
     {"name": "Skyler", "role": "Tank", "dmg": "⬆⬆", "heal": "⬆⬆", "def": "⬆⬆"},
               
     ]
     print(f"{'CHARACTER':<12}     |    {'ROLE':<10}   |    {'DMG':<5}     |    {'HEAL':<5}    |    {'DEF':<5}")
     print("-"*80)
     for index, c in enumerate(character_detail, start=1):
          print(f"{index}. {c['name']:<12}     |    {c['role']:<10}   |    {c['dmg']:<5}     |    {c['heal']:<5}    |    {c['def']:<5}")
     user_choice = int(input("Enter character number(1-5) : "))
     selected_box = characters[str(user_choice)]
     player1 = Player(user_detail['name'], selected_box)
     # Setup Bot (Random)
     bot_choice = random.choice(list(characters.keys()))
     player2 = Player("BOT", characters[bot_choice])
     print(f"Bot chose {player2.character}")
     my_battle = Game(player1,player2)
     while bot_win < 2 and player_win < 2:
          player1.health = 100     # health resetting of both players
          player2.health = 100
          print("-"*80)
          print(f"                           Round : {round}")
          print("-"*80)
          status, winner_name, winner_character = my_battle.clash_start(round)   # this handles the battle part and names of player, player's character, bot, and bot' character 
          if status is True:       # status is returned from clash_start function in Glass class
               player_win += 1
          else:
               bot_win += 1
          round += 1
     # End of game
     if player_win > bot_win :  # This checks who won and prints the game summary accordingly.
          print()
          
          user_detail['wins'] += 1
          user_detail['streak'] += 1
          time.sleep(2)
          print("-"*35,"GAME SUMMARY","-"*35)
          print(f"            Winner         :🏆{winner_name}")
          print(f"            Rounds Won     :  { player_win}")
          print(f"            Character Used :  {winner_character}")
          print("-"*85)
     else:
          print()
          
          user_detail['losses'] += 1
          user_detail['streak']  = 0
          time.sleep(2)
          print("-"*35,"GAME SUMMARY","-"*35)
          print(f"            Winner         :🏆{winner_name}")
          print(f"            Rounds Won     :  { bot_win}")
          print(f"            Character Used :  {winner_character}")
          print("-"*85)
     print()
     print("Storing your data....")
     with open(filename,"w") as file:
          json.dump(user_detail,file)
     

          

          
if __name__ == "__main__":
     main()