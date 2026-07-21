import time

class WoodCutter:
    cost = 750
    production_time = 20
    def __init__ (self, island):
        self.island = island
        self.last_production_time = time.time()
    def update(self):
        now = time.time()
        while now - self.last_production_time >= self.production_time:
            self.island.resources["wood"] += 1
            self.last_production_time += self.production_time
