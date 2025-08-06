from core.colors import GameColors as C

class MainMenu:
    @staticmethod
    def show():
        print(C.format("\n=== CASA ABANDONADA: ECOS DO MEDO ===", C.TITLE))
        print(C.format("1. Novo Jogo", C.INFO))
        print(C.format("2. Carregar Jogo", C.INFO))
        print(C.format("3. Configurações", C.WARNING))
        print(C.format("4. Créditos", C.SUCCESS))
        print(C.format("5. Sair", C.DANGER))

    @staticmethod
    def show_credits():
        print(C.format("\n=== CRÉDITOS ===", C.TITLE))
        print(C.format("Desenvolvido por: Philipe Enggist", C.INFO))
        print(C.format("Terror Design: Philipe Enggist", C.INFO))
        print(C.format("Efeitos Sonoros: Freesound.org", C.INFO))
