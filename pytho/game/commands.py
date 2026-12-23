from game.game import show_help, show_status, quit_game 

def ask_command():
  return(input("Input:"))


commands = {"help": show_help,
            "status": show_status,
            "quit": quit_game
           }
