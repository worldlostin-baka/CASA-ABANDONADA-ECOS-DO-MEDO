import os
from core.game_state import GameState
from interface.hud import HUD
from core.colors import GameColors as C

class GameInterface:
    def __init__(self):
        self.game = GameState()
        self.running = True

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_help(self):
        """Exibe o sistema de ajuda completo"""
        help_text = f"""
{C.format("=== SISTEMA DE AJUDA ===", C.TITLE)}

{C.format("COMANDOS PRINCIPAIS:", C.WARNING)}

{C.format("Navegação:", C.ITEM)}
  mover [norte/sul/leste/oeste] - Movimentar-se
  ir para [local] - Navegar para local específico

{C.format("Interação:", C.ITEM)}
  inspecionar [objeto] - Examinar detalhadamente
  pegar [item] - Coletar item do ambiente
  usar [item] - Utilizar item do inventário
  combinar [item1] com [item2] - Juntar itens

{C.format("Sistema:", C.ITEM)}
  inventario - Ver itens possuídos
  status - Ver condição atual
  ajuda - Mostrar esta ajuda
  sair - Volgar ao menu principal

{C.format("EXEMPLOS:", C.INFO)}
  mover norte
  pegar chave
  usar lanterna
  combinar papel com caneta
"""
        print(help_text)
        input(C.format("\nPressione ENTER para continuar...", C.DIM))

    def process_command(self, cmd):
        """Processa os comandos do jogador"""
        if cmd.lower() in ["ajuda", "help", "?"]:
            self.show_help()
            return True
            
        elif cmd.lower().startswith("mover"):
            print("Movendo...")  # Implementação real aqui
            return True
            
        elif cmd.lower() == "inventario":
            HUD.show_inventory(self.game.inventory)
            return True
            
        elif cmd.lower() == "sair":
            self.running = False
            return False
            
        else:
            print(C.format("Comando não reconhecido. Digite 'ajuda' para ver os comandos disponíveis.", C.WARNING))
            return True

    def game_loop(self):
        """Loop principal do jogo"""
        while self.running:
            self.clear_screen()
            
            # Exibir status
            HUD.show_status(self.game)
            
            # Exibir sala atual
            print(self.game.get_current_room())
            
            # Obter comando do jogador
            cmd = input(C.format("\n> ", C.ITEM)).strip()
            
            # Processar comando
            if not self.process_command(cmd):
                break
                
            # Pausa para leitura
            input(C.format("\nPressione ENTER para continuar...", C.DIM))
