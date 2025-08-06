from typing import List, Dict

class Item:
    def __init__(self, name, description):
        self.name = name
        self.description = description

class Inventory:
    def __init__(self, limit=5):
        self.items = []
        self.limit = limit
    
    def add_item(self, item):
        if len(self.items) < self.limit:
            self.items.append(item)
            return True
        return False
    
    def combine(self, item1, item2):
        """Lógica de combinação de itens"""
        pass
