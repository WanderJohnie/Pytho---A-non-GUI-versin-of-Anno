from game.commands import ask_command, commands

def main():
  running = True
  while running:
    command = ask_command()
    if command in commands:
      inpt = commands[command]()
      if inpt == False:
        running = False
    else:
      print("Unknown Command.")

main()
