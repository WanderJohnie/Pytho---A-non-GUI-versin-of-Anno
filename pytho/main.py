from game.commands import ask_command, commands

def main():
  running = True
  while running:
    command = ask_command()
    if command in commands:
      commands[command]()
      if commands[command]() == False:
        running = False
      else:
        print("Unknown Command.")

main()
