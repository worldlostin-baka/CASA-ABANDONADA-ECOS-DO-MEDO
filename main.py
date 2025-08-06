import os
from interface.game_interface import GameInterface
from interface.menu import MainMenu

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        menu = MainMenu()
        menu.show()
        
        choice = input("\nSelecione uma opção: ").strip().lower()
        
        if choice == '1':
            game = GameInterface()
            game.game_loop()
        elif choice == '4':
            menu.show_credits()
            input("\nPressione ENTER para continuar...")
        elif choice == '5':
            break

if __name__ == "__main__":
    main()
