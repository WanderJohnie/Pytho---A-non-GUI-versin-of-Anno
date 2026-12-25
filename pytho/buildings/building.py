class Building():
  def __init__(self, name, size, tiles_needed, build_cost = None, consumes = None, produces = None):
    self.name = name
    self.size = size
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
        self.is_active = True
    
    def update(self, delta_time):
        pass
