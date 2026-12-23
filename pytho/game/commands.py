def ask_command():
  command = input("Input:")
  match command:
    case "quit"
      return("quit")
    case _:
      print("Unknown command.")
