from src.game import Game

# Mainloop
#########

game = Game()
while True:

    print("==== Pytho ====\n===============")

    command = input("> ")
    
    if command == "quit":
        print("Till next time :)")
        break

    game.handle_command(command)

    game.update()
