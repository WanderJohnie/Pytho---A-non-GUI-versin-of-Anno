from .entities.player import Player
from .entities.island import Island
from .buildings.woodcutter import WoodCutter

class Game:
    def __init__(self):
        self.player = Player(5000)
        self.islands = [Island("StartIsland", 10)]
        self.current_island = self.islands[0]

        self.commands = {
                "help": self.command_help,        
                "build": self.command_build,
                "status": self.command_status
                }

    def handle_command(self,command):
        parts = command.lower().split()
        
        if len(parts) == 0:
            return
        
        cmd = parts[0]
        if cmd in self.commands:
            self.commands[cmd](parts)
        else:
            print("Unknown command :(")

    def command_help(self, parts):
        print("""
                status: show resources 
                build wood: build wood cutter 
              """)

    def command_status(self, parts):
        for island in self.islands:
            print(f"==== {island.name} ==== \n")
            print(f"Wood: {island.resources['wood']} \n")
            print(f"Free woods: {island.woods}")
            print(f"Wood cutters: {len(island.buildings)} \n")


    def command_build(self, parts):
    
        if len(parts) < 2:
            print("Which building?")
            return

        building = parts[1]
        if building == "wood":
            if self.player.gold < WoodCutter.cost:
                print("Not enough gold.")
                return
            if self.current_island.woods <= 0:
                print("No free woods available.")
                return
            self.player.gold -= WoodCutter.cost
            self.current_island.woods -= 1
            woodcutter = WoodCutter(self.current_island)
            self.current_island.buildings.append(woodcutter)
            print("Wood cutter has been built.")
            return
        else:
            print("Unknown Building.")
            return

    def update(self):
        for island in self.islands:
            for building in island.buildings:
                building.update()
