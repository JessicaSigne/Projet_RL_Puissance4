import pygame
import sys
from src.environnement import Connect4Env
from src.agent import QLearningAgent

# --- CONFIGURATION ESTHÉTIQUE ---
C_FOND = (30, 10, 50)      # Violet très sombre
C_GRILLE = (60, 20, 100)    # Violet structure
C_VIDE = (20, 20, 20)       # Trous noirs
C_JAUNE = (255, 215, 0)     # Joueur 1 (IA) - Jaune
C_ROUGE = (220, 20, 60)     # Joueur 2 (Humain) - Rouge
C_BOUTON = (80, 30, 120)    # Couleur boutons
C_TEXTE = (240, 240, 240)
C_GAGNANT = (46, 204, 113)  # Vert pour l'annonce de victoire

TAILLE_CASE = 100
LARGEUR = 7 * TAILLE_CASE
HAUTEUR = 8 * TAILLE_CASE  # Augmenté pour laisser de la place aux boutons en bas

class P4Interface:
    def __init__(self, agent_path="p4_qtable_final.pkl"):
        pygame.init()
        self.screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
        pygame.display.set_caption("Puissance 4 - M2 Data Science (Jessica)")
        self.font_titre = pygame.font.SysFont("Arial", 50, bold=True)
        self.font_button = pygame.font.SysFont("Arial", 25, bold=True)
        
        self.env = Connect4Env()
        self.agent = QLearningAgent()
        
        try:
            self.agent.load(agent_path)
            self.agent.epsilon = 0 
        except:
            print("IA en mode aléatoire (Q-table absente)")

        self.state = "MENU"
        self.mode = 0       
        self.result_msg = ""

    def draw_menu(self):
        self.screen.fill(C_FOND)
        titre = self.font_titre.render("PUISSANCE 4", True, C_JAUNE)
        self.screen.blit(titre, (LARGEUR//2 - titre.get_width()//2, 80))

        # Boutons du Menu
        self.menu_buttons = [
            {"txt": "1. Humain vs Humain", "rect": pygame.Rect(LARGEUR//4, 220, LARGEUR//2, 50), "action": "MODE_1"},
            {"txt": "2. Humain vs IA", "rect": pygame.Rect(LARGEUR//4, 300, LARGEUR//2, 50), "action": "MODE_2"},
            {"txt": "3. IA vs IA (Démo)", "rect": pygame.Rect(LARGEUR//4, 380, LARGEUR//2, 50), "action": "MODE_3"},
            {"txt": "QUITTER", "rect": pygame.Rect(LARGEUR//4, 500, LARGEUR//2, 50), "action": "QUIT"}
        ]

        for btn in self.menu_buttons:
            pygame.draw.rect(self.screen, C_BOUTON, btn["rect"], border_radius=10)
            txt_surf = self.font_button.render(btn["txt"], True, C_TEXTE)
            self.screen.blit(txt_surf, (btn["rect"].centerx - txt_surf.get_width()//2, btn["rect"].centery - txt_surf.get_height()//2))
        
        pygame.display.update()

    def draw_board(self):
        self.screen.fill(C_FOND)
        
        # Zone de jeu (Grille violette)
        pygame.draw.rect(self.screen, C_GRILLE, (0, TAILLE_CASE, LARGEUR, 6 * TAILLE_CASE))
        
        for r in range(self.env.rows):
            for c in range(self.env.cols):
                pos = (int(c * TAILLE_CASE + TAILLE_CASE/2), int((r+1) * TAILLE_CASE + TAILLE_CASE/2))
                val = self.env.board[r][c]
                color = C_VIDE if val == 0 else (C_JAUNE if val == 1 else C_ROUGE)
                pygame.draw.circle(self.screen, color, pos, int(TAILLE_CASE/2 - 8))

        # Boutons de contrôle en bas
        self.game_buttons = [
            {"txt": "RETOUR MENU", "rect": pygame.Rect(50, HAUTEUR - 70, 200, 40), "action": "MENU"},
            {"txt": "REJOUER", "rect": pygame.Rect(LARGEUR - 250, HAUTEUR - 70, 200, 40), "action": "RESET"}
        ]

        for btn in self.game_buttons:
            pygame.draw.rect(self.screen, C_BOUTON, btn["rect"], border_radius=5)
            txt_surf = self.font_button.render(btn["txt"], True, C_TEXTE)
            self.screen.blit(txt_surf, (btn["rect"].centerx - txt_surf.get_width()//2, btn["rect"].centery - txt_surf.get_height()//2))

        # Affichage du gagnant si la partie est finie
        if self.env.done:
            overlay = pygame.Surface((LARGEUR, 60))
            overlay.set_alpha(200)
            overlay.fill((0, 0, 0))
            self.screen.blit(overlay, (0, 0))
            res_txt = self.font_button.render(self.result_msg, True, C_GAGNANT)
            self.screen.blit(res_txt, (LARGEUR//2 - res_txt.get_width()//2, 15))

        pygame.display.update()

    def check_end_game(self, reward):
        if self.env.done:
            if reward == 1:
                nom = "JAUNE" if self.env.current_player == 1 else "ROUGE"
                self.result_msg = f"JOUEUR {nom} A GAGNÉ !"
            else:
                self.result_msg = "MATCH NUL !"

    def run(self):
        clock = pygame.time.Clock()
        while True:
            if self.state == "MENU":
                self.draw_menu()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT: pygame.quit(); sys.exit()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        for btn in self.menu_buttons:
                            if btn["rect"].collidepoint(event.pos):
                                if btn["action"] == "QUIT": pygame.quit(); sys.exit()
                                self.mode = int(btn["action"].split("_")[1])
                                self.env.reset()
                                self.result_msg = ""
                                self.state = "JEU"
            
            elif self.state == "JEU":
                self.draw_board()
                
                if self.mode == 3 and not self.env.done:
                    pygame.time.wait(600)
                    action = self.agent.act(self.env.get_state(), self.env.legal_actions())
                    _, rew, _ = self.env.step(action)
                    self.check_end_game(rew)
                    continue

                for event in pygame.event.get():
                    if event.type == pygame.QUIT: pygame.quit(); sys.exit()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        # Clic sur les boutons de navigation
                        for btn in self.game_buttons:
                            if btn["rect"].collidepoint(event.pos):
                                if btn["action"] == "MENU": self.state = "MENU"
                                if btn["action"] == "RESET": 
                                    self.env.reset()
                                    self.result_msg = ""
                        
                        # Clic sur la grille pour jouer
                        if not self.env.done and event.pos[1] < HAUTEUR - 100:
                            col = event.pos[0] // TAILLE_CASE
                            if col in self.env.legal_actions():
                                state, rew, done = self.env.step(col)
                                self.check_end_game(rew)
                                
                                if self.mode == 2 and not done:
                                    self.draw_board()
                                    pygame.time.wait(500)
                                    action = self.agent.act(state, self.env.legal_actions())
                                    _, rew_ia, _ = self.env.step(action)
                                    self.check_end_game(rew_ia)
            
            clock.tick(30)

if __name__ == "__main__":
    P4Interface().run()