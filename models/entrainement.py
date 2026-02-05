import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm
import pickle
import gc

from src.environnement import Connect4Env
from src.agent import QLearningAgent

def train_p4(num_episodes=150_000):
    """
    Boucle d'entraînement conforme aux spécifications du TP.
    Intègre le Self-Play et la gestion optimisée de la mémoire.
    """
    env = Connect4Env()
    # Initialisation de l'agent selon les hyperparamètres recommandés 
    agent = QLearningAgent(alpha=0.1, gamma=0.99, decay=0.99997)
    
    win_history = []
    epsilon_history = []
    window = 1000

    print(f"Lancement de l'entraînement : {num_episodes} épisodes")

    for episode in tqdm(range(num_episodes)):
        # Reset de l'environnement au début de chaque épisode 
        state = env.reset()
        done = False
        agent_won = 0

        # Choix de l'adversaire : 80% Self-Play, 20% Aléatoire 
        # Le Self-Play améliore grandement le niveau final du modèle.
        is_self_play = np.random.rand() < 0.8


        while not done:
            # --- TOUR DE L'AGENT (Joueur 1) ---
            if env.current_player == 1:
                legal_actions = env.legal_actions() # Récupération des coups légaux 
                action = agent.act(state, legal_actions) # Politique epsilon-greedy 

                old_state = state
                next_state, reward, done = env.step(action)

                # Définition des récompenses selon le sujet 
                if done:
                    if reward == 1:      # Victoire de l'agent 
                        r = 1.0
                        agent_won = 1
                    elif reward == -7:   # Défaite (l'adversaire a aligné 4) , 
                        r = -1.0
                    else:                # Match nul
                        r = 0.3      # On valorise le nul pour encourager la défense ,
                else:
                    r = -0.03       # Petite pénalité par coup pour parties courtes , 

                # Mise à jour de la Q-table (Règle de Bellman) 
                agent.learn(
                    old_state, 
                    action, 
                    r, 
                    next_state, 
                    done, 
                    env.legal_actions() if not done else []
                )
                state = next_state

            # --- TOUR DE L'ADVERSAIRE ---
            else:
                actions = env.legal_actions()
                if is_self_play:
                    # L'agent joue contre sa propre version actuelle
                    action = agent.act(state, actions)
                else:
                    # L'agent joue contre un adversaire aléatoire 
                    action = np.random.choice(actions)
                
                state, _, done = env.step(action)

        # Suivi des statistiques et décroissance d'epsilon 
        win_history.append(agent_won)
        epsilon_history.append(agent.epsilon)
        agent.decay_epsilon()

        # Gestion de la RAM : Garbage collection périodique
        if (episode + 1) % 25_000 == 0:
            gc.collect()

    # ================== SAUVEGARDE OPTIMISÉE ==================
    # Conformément au besoin de gérer la mémoire vive
    print("\nNettoyage et sauvegarde de la Q-table...")
    
    # On convertit les valeurs en float16 et on filtre les états non visités
    optimized_q_table = {
        state: values.astype(np.float16) 
        for state, values in agent.q_table.items() 
        if np.any(values != 0)
    }

    with open("p4_qtable_final.pkl", "wb") as f:
        pickle.dump(optimized_q_table, f, protocol=pickle.HIGHEST_PROTOCOL)
    
    print(f"Sauvegarde terminée : {len(optimized_q_table)} états en mémoire.")

    # ================== AFFICHAGE DES RÉSULTATS ==================
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    avg_wins = [np.mean(win_history[i:i+window]) for i in range(0, len(win_history)-window, window)]
    plt.plot(range(0, len(avg_wins)*window, window), avg_wins)
    plt.title("Taux de victoire (Moyenne mobile)")
    plt.xlabel("Épisodes")
    plt.ylabel("Taux")

    plt.subplot(1, 2, 2)
    plt.plot(epsilon_history)
    plt.title("Décroissance de l'Epsilon (Exploration)")
    plt.xlabel("Épisodes")

    plt.tight_layout()
    plt.savefig("images/performance_p4.png")
    plt.show()

if __name__ == "__main__":
    train_p4()