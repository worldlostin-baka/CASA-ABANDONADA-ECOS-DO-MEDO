import random  # Adicione esta linha para importar o módulo random
from core.colors import GameColors as C

class GameState:
    def __init__(self):
        self.health = 100
        self.fear = 0
        self.luck = random.randint(1, 100)  # Agora funciona corretamente
        self.current_room = "hall"
        self.inventory = []
        
    def move(self, new_room):
        if new_room in self.valid_rooms():
            self.current_room = new_room
            return True
        return False
        
    def valid_rooms(self):
        return ["hall", "corredor", "sotao", "porao"]
        
    def get_current_room(self):
        rooms = {
            "hall": f"{C.LOCATION}Hall Principal\n{C.DESCRIPTION}Você está no hall de entrada...",
            "corredor": f"{C.DARK_AREA}Corredor Escuro\n{C.DESCRIPTION}Um corredor sombrio se estende à sua frente...",
            "sotao": f"{C.DESCRIPTION}Sótão\nUm espaço empoeirado com caixas antigas...",
            "porao": f"{C.DANGER}Porão\n{C.DESCRIPTION}Um local úmido e escuro..."
        }
        return rooms.get(self.current_room, "Local desconhecido.")
