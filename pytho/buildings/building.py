class Building():
  def __init__(self, name, tiles_needed, build_cost = None, consumes = None, produces = None):
    self.name = name
    self.tiles_needed = tiles_needed

    self.build_cost = build_cost or {}

    self.consumes = consumes or {}
    self.produces = produces or {}

    self.is_built = False
    self.is_active = False

    def build(self):
        self.is_built = True
        self.is_active = True

    def destroy(self):
        self.is_built = False
        self.is_active = False
    
    def deactivate(self):
        if self.is_built == True and self.is_active == True:
          self.is_active = False
        else:
          print(f"{self.name} is either already inactive or not built yet.")
    
    def activate(self):
          if self.is_built == True and self.is_active == False:
          self.is_active = True
        else:
          print(f"{self.name} is either already active or not built yet.")
    
    def update(self, delta_time):
        pass
