import numpy as np
import random
import pickle

class QLearningAgent:
    def __init__(self, alpha=0.2, gamma=0.99, epsilon_max=1.0, epsilon_min=0.01, decay=0.99999):
        # Paramètres d'apprentissage
        self.alpha = alpha      # Taux d'apprentissage
        self.gamma = gamma      # Facteur de remise (très important pour P4)
        self.epsilon = epsilon_max
        self.epsilon_min = epsilon_min
        self.decay = decay      # Décroissance plus lente car le jeu est complexe
        
        # La Q-Table : un dictionnaire {état: [score_col0, score_col1, ..., score_col6]}
        self.q_table = {}

    def get_q_values(self, state):
        """Récupère les scores pour un état donné, ou initialise à 0 si inconnu."""
        if state not in self.q_table:
            # On initialise avec 7 zéros (un pour chaque colonne/action possible)
            self.q_table[state] = np.zeros(7)
        return self.q_table[state]

    def act(self, state, legal_actions):
        """Choisit une colonne à jouer (Epsilon-Greedy)."""
        # Exploration : on choisit au hasard
        if random.random() < self.epsilon:
            return random.choice(legal_actions)
        
        # Exploitation : on choisit la colonne avec le meilleur score Q
        q_values = self.get_q_values(state)
        # On filtre pour ne garder que les colonnes autorisées (non pleines)
        legal_q_values = {a: q_values[a] for a in legal_actions}
        max_q = max(legal_q_values.values())
        
        # En cas d'égalité, on choisit au hasard parmi les meilleurs
        best_actions = [a for a, q in legal_q_values.items() if q == max_q]
        return random.choice(best_actions)

    def learn(self, state, action, reward, next_state, done, next_legal_actions):
        """Met à jour la Q-Table selon l'équation de Bellman."""
        old_q = self.get_q_values(state)[action]
        
        if done:
            target = reward
        else:
            # On anticipe le gain futur maximum
            next_q_values = self.get_q_values(next_state)
            # On ne regarde que les colonnes jouables au tour suivant
            future_q = max([next_q_values[a] for a in next_legal_actions]) if next_legal_actions else 0
            target = reward + self.gamma * future_q
        
        # Mise à jour de la valeur Q
        self.q_table[state][action] = old_q + self.alpha * (target - old_q)

    def decay_epsilon(self):
        """Réduit progressivement le hasard pour devenir expert."""
        self.epsilon = max(self.epsilon_min, self.epsilon * self.decay)

    def save(self, filename):
        with open(filename, 'wb') as f:
            pickle.dump(self.q_table, f)

    def load(self, filename):
        import os
        if os.path.exists(filename) and os.path.getsize(filename) > 0:
            with open(filename, 'rb') as f:
                self.q_table = pickle.load(f)
            print(f"✅ Q-Table chargée depuis {filename}")
        else:
            print(f"⚠️ {filename} est introuvable ou vide. Initialisation d'une table neuve.")
            self.q_table = {}