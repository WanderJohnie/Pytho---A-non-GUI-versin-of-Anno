def ask_command():
  input = input("Input:")
  match input:
    case "quit"
      running = False
    case _:
      print("Unknown command.")
