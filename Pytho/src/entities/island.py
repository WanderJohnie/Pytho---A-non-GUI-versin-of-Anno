class Island:
    def __init__(self, name, woods):
        self.name = name
        self.woods = woods

        self.resources = {"wood": 0,
                          "stone": 0,
                          "fish": 0}
        self.buildings = []
