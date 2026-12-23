from game/commands import ask_command

def main():
  running = True
  while running == True:
    match ask_command():
      case "quit":
        running = False
      case _:
        print("Unknown Command")
