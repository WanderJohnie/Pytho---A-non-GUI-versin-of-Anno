from game/commands import ask_command

def main():
  running = True
  while running == True:
    match ask_command():
      case "quit":
        running = False
      case "help":
        print("quit: quit the game. \n help: show this menu. \n \n status: show the recources. \n")
    
      case _:
        print("Unknown Command")
