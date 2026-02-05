import matplotlib.pyplot as plt
from src.environnement import Connect4Env
from src.agent import QLearningAgent

def evaluate_self_play(episodes=200):
    """
    Évalue l'agent en le faisant jouer contre lui-même (Self-Play).
    Permet d'analyser si l'IA a développé une stratégie dominante en tant que 
    premier joueur (X) ou deuxième joueur (O).
    """
    env = Connect4Env()
    agent = QLearningAgent()
    
    # Chargement de la Q-table entraînée
    agent.load("p4_qtable_final.pkl")
    
    # Désactivation de l'exploration pour utiliser uniquement les meilleures actions apprises
    agent.epsilon = 0

    # Initialisation des compteurs de résultats
    results = {'Victoires X': 0, 'Victoires O': 0, 'Nuls': 0}

    print(f"Démarrage du Self-Play : IA vs IA ({episodes} épisodes)...")

    for _ in range(episodes):
        state = env.reset()
        done = False
        
        while not done:
            # Récupération du joueur actuel et des coups possibles
            curr_p = env.current_player
            actions = env.legal_actions()
            
            # L'agent joue contre lui-même : il décide pour les deux camps
            action = agent.act(state, actions)
            
            # Application de l'action dans l'environnement
            state, reward, done = env.step(action)
            
            if done:
                # reward == 1 indique que le dernier joueur à avoir agi a gagné
                if reward == 1:
                    if curr_p == 1:
                        results['Victoires X'] += 1
                    else:
                        results['Victoires O'] += 1
                else:
                    # Cas où la grille est pleine sans vainqueur
                    results['Nuls'] += 1

    # --- GÉNÉRATION DU DIAGRAMME AVEC ÉTIQUETTES ---
    plt.figure(figsize=(9, 7))
    # Couleurs : Bleu pour X, Mauve pour O, Gris pour les Nuls
    couleurs = ['#3498db', '#9b59b6', '#7f8c8d']
    bars = plt.bar(results.keys(), results.values(), color=couleurs)
    
    plt.title(f"Résultats Self-Play P4 : IA vs IA ({episodes} parties)", fontsize=14)
    plt.ylabel("Nombre de parties", fontsize=12)
    
    # Ajustement de la limite Y pour éviter que les chiffres ne sortent du cadre
    plt.ylim(0, episodes + (episodes * 0.1)) 

    # Ajout automatique des chiffres au-dessus de chaque barre
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 1,
                 f'{int(height)}', 
                 ha='center', va='bottom', fontweight='bold', fontsize=12)

    # Sauvegarde de l'image avec ton nom de fichier spécifique
    plt.savefig("images/eval_p4_selfplay.png")
    plt.show()
    
    return results

if __name__ == "__main__":
    evaluate_self_play()