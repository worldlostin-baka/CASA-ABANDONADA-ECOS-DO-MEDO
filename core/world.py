from typing import Dict

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.connections = {}
        self.events = []

class World:
    def __init__(self):
        self.rooms: Dict[str, Room] = {}
        
        # Initialize world
        self.rooms["hall"] = Room(
            "Hall Principal",
            "Um grande hall empoeirado com escadas que levam ao segundo andar"
        )
