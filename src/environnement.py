import numpy as np

class Connect4Env:
    def __init__(self):
        # Grille de 6 lignes et 7 colonnes
        self.rows = 6
        self.cols = 7
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1  # Joueur 1 (Jaune) ou Joueur 2 (Rouge)
        self.done = False

    def reset(self):
        """Réinitialise la grille pour une nouvelle partie."""
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1
        self.done = False
        return self.get_state()

    def get_state(self):
        """Convertit la grille en tuple pour servir de clé à la Q-Table."""
        return tuple(self.board.flatten())

    def legal_actions(self):
        """Retourne la liste des colonnes non pleines (0 à 6)."""
        return [c for c in range(self.cols) if self.board[0][c] == 0]

    def step(self, col):
        """Applique un jeton dans la colonne choisie (gestion de la gravité)."""
        # 1. Faire tomber le pion dans la colonne
        for row in reversed(range(self.rows)):
            if self.board[row][col] == 0:
                self.board[row][col] = self.current_player
                break
        
        # 2. Vérifier si ce coup est gagnant
        if self._check_winner(self.current_player):
            self.done = True
            return self.get_state(), 1, True
        
        # 3. Vérifier le match nul (grille pleine)
        if len(self.legal_actions()) == 0:
            
            self.done = True
            return self.get_state(), 0, True
        
        # 4. Changer de joueur
        self.current_player = 3 - self.current_player
        return self.get_state(), 0, False

    def _check_winner(self, p):
        """Vérifie si le joueur 'p' a aligné 4 jetons."""
        # Horizontal
        for r in range(self.rows):
            for c in range(self.cols - 3):
                if all(self.board[r, c+i] == p for i in range(4)): return True
        
        # Vertical
        for r in range(self.rows - 3):
            for c in range(self.cols):
                if all(self.board[r+i, c] == p for i in range(4)): return True
        
        # Diagonale descendante (\)
        for r in range(self.rows - 3):
            for c in range(self.cols - 3):
                if all(self.board[r+i, c+i] == p for i in range(4)): return True
                
        # Diagonale montante (/)
        for r in range(3, self.rows):
            for c in range(self.cols - 3):
                if all(self.board[r-i, c+i] == p for i in range(4)): return True
        
        return False