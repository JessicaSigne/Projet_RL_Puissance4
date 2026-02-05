import numpy as np
import matplotlib.pyplot as plt
from src.environnement import Connect4Env
from src.agent import QLearningAgent

def evaluate_vs_random(episodes=200):
    """
    Évaluation de l'IA contre un adversaire qui joue aléatoirement.
    L'IA alterne entre le rôle de Joueur 1 (X) et Joueur 2 (O).
    """
    env = Connect4Env()
    agent = QLearningAgent()
    
    # Chargement de la Q-table finale générée par l'entraînement
    agent.load("p4_qtable_final.pkl")
    
    # Désactivation de l'exploration pour mesurer la performance réelle
    agent.epsilon = 0 

    # Initialisation des compteurs de résultats
    results = {'Victoires': 0, 'Défaites': 0, 'Nuls': 0}

    print(f"Lancement de l'évaluation : IA contre Aléatoire ({episodes} épisodes)")

    for i in range(episodes):
        state = env.reset()
        done = False
        
        # L'IA joue le Joueur 1 sur les épisodes pairs, le Joueur 2 sur les impairs
        ia_player = 1 if i % 2 == 0 else 2
        
        while not done:
            curr_p = env.current_player
            actions = env.legal_actions()
            
            # --- LOGIQUE DE TOUR ---
            if curr_p == ia_player:
                # L'IA choisit le meilleur coup selon sa Q-table
                action = agent.act(state, actions)
            else:
                # L'adversaire choisit un coup au hasard
                action = np.random.choice(actions)
            
            # Application du coup
            state, reward, done = env.step(action)
            
            # --- FIN DE PARTIE ---
            if done:
                if reward == 1:
                    # Le joueur qui vient de jouer a gagné
                    if curr_p == ia_player:
                        results['Victoires'] += 1
                    else:
                        results['Défaites'] += 1
                else:
                    # Match nul (grille pleine)
                    results['Nuls'] += 1

    # --- GÉNÉRATION DU DIAGRAMME ---
    plt.figure(figsize=(8, 6))
    # Couleurs : Vert pour victoires, Rouge pour défaites, Gris pour nuls
    couleurs = ['#2ecc71', '#e74c3c', '#95a5a6']
    bars = plt.bar(results.keys(), results.values(), color=couleurs)
    
    plt.title(f"Performance de l'IA P4 contre Aléatoire ({episodes} parties)", fontsize=13)
    plt.ylabel("Nombre de parties", fontsize=11)
    
    # Ajustement de la limite Y pour laisser de la place aux étiquettes texte
    plt.ylim(0, episodes + (episodes * 0.1))

    # Ajout des étiquettes de score au-dessus de chaque barre
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, 
                 int(yval), ha='center', fontweight='bold', fontsize=12)
    
    # Sauvegarde dans le dossier images sous le nom spécifié
    plt.savefig("images/eval_p4_aleatoire.png")
    plt.show()
    
    return results

if __name__ == "__main__":
    evaluate_vs_random()