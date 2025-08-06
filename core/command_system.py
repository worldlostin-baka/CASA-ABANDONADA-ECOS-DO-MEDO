from colorama import Style
from core.colors import GameColors as C

class CommandSystem:
    """Sistema avançado de interpretação de comandos"""
    
    VERBS = {
        # Comandos de movimento
        'mover': 'move', 'ir': 'move', 'andar': 'move', 'navegar': 'move',
        # Comandos de inspeção
        'inspecionar': 'examine', 'ver': 'look', 'olhar': 'look', 'examinar': 'examine',
        # Comandos de item
        'pegar': 'take', 'coletar': 'take', 'usar': 'use',
        # Comandos especiais
        'combinar': 'combine', 'juntar': 'combine',
        # Comandos do sistema
        'inventario': 'inventory', 'inv': 'inventory',
        'sair': 'quit', 'terminar': 'quit',
        'ajuda': 'help'
    }

    @staticmethod
    def parse(cmd):
        """Interpreta o comando do jogador"""
        cmd = cmd.lower().strip()
        if not cmd:
            return None
            
        parts = cmd.split()
        
        # Verifica se é um comando conhecido
        action = CommandSystem.VERBS.get(parts[0], parts[0])
        
        # Comandos sem argumentos
        if action in {'inventory', 'quit', 'help'}:
            return {'action': action}
            
        # Comandos com alvo
        elif len(parts) > 1 and action in {'move', 'examine', 'look', 'take', 'use'}:
            return {'action': action, 'target': ' '.join(parts[1:])}
            
        # Comandos de combinação
        elif len(parts) > 3 and action == 'combine':
            sep = next((word for word in parts if word in {'com', 'e'}), None)
            if sep:
                idx = parts.index(sep)
                return {
                    'action': 'combine',
                    'items': [' '.join(parts[1:idx]), ' '.join(parts[idx+1:])]
                }
                
        return {'action': 'unknown', 'original': cmd}
