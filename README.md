# Projet_Puissance4_Complet

=======
# 🎮 Entraînement d'un agent autonome à maîtriser le Puissance 4 (grille $6 \times 7$).

## 👤 Auteur : 
**Jessica SIGNE**  
📧 Email : jessicasigne44@gmail.com  
📅 Date : Janvier 2026 

GitHub : https://github.com/JessicaSigne/Projet_RL_Puissance4.git

---

## 📋 Description du Projet

Ce projet implémente un jeu de Puissance 4 (Connect 4) intégrant trois modes de jeu interactifs et un agent autonome entraîné par apprentissage par renforcement (Q-Learning). Contrairement au Morpion, ce projet relève le défi de la gestion de la gravité et d'un espace d'états massivement plus complexe ($4,5 \times 10^{12}$ combinaisons possibles). L'objectif est de maintenir une architecture modulaire stricte pour permettre à l'IA d'apprendre des stratégies d'alignement et de blocage avancées sur une grille de $6 \times 7$. Le système vise à démontrer la capacité d'un agent tabulaire à converger vers des tactiques gagnantes malgré l'explosion combinatoire du jeu.


## 🎯 Objectifs Pédagogiques

1. **Apprentissage par renforcement** : implémenter le Q-Learning Tabulaire sur un environnement à haute combinatoire. Ce travail confronte la théorie à un espace de $4,5 \times 10^{12}$ états pour tester les limites de stockage de la Q-Table.

2. **Optimisation des hyperparamètres** : La performance repose sur le réglage précis de $\alpha$ (apprentissage) et $\gamma$ (remise). Le Reward Shaping, avec des pénalités de défaite à $-7$, force l'IA à développer une stratégie défensive rapide.

3. **Architecture logicielle** : Le projet utilise une structure modulaire séparant le moteur de jeu, l'agent, l'évaluation et l'interface. Cette séparation assure la propreté du code et facilite la sauvegarde incrémentale des modèles.

4. **Évaluation rigoureuse** : Le pilotage s'appuie sur des KPIs comme le taux de victoire glissant et la stabilité en self-play. Cette approche valide la convergence de l'IA et met en évidence l'avantage mathématique du premier joueur.

## 🎯 Architecture du Code

```src/``` : Cœur du programme (Environnement, Agent IA, Interface Pygame).
```models/``` : Scripts d'entraînement et protocoles d'évaluation.
```images/``` : Visualisations de données et preuves de performance.
```p4_qtable_final.pkl``` : Cerveau de l'IA (sauvegarde de la Q-Table).


## 🏗️ Architecture du Projet

Le projet est structuré en programmes modulaires pour gérer la complexité du plateau $6 \times 7$ :

```
PROJET_PUISSANCE4_COMPLET/
├── models/
│   ├── entrainement.py         # Boucle d'entraînement + plots performance
│   ├── eval_agentvsagent.py    # Évaluation Self-Play (IA vs IA)
│   └── eval_agentvsaleatoire.py # Évaluation vs Joueur Aléatoire
├── src/
│   ├── agent.py                # Logique Q-Learning (Q-Table)
│   ├── environnement.py        # Règles du jeu et gestion de la gravité
│   └── interface.py            # GUI Pygame (Menu & Plateau Violet)
├── main.py                     # Point d'entrée (Lancement du jeu)
├── requirements.txt            # Liste des dépendances (Numpy, Pygame...)
└── README.md                   # Documentation du projet
```

---
#### Création
```python -m venv venv```

#### Activation

##### Windows : ```venv\Scripts\activate```

##### Mac/Linux : ```source venv/bin/activate```

### ⚙️ Installation

### Prérequis
- ***Python 3.8+***
- ***Système d'exploitation*** : Windows, macOS, Linux

### Installer les Dépendances
```bash
pip install -r requirements.txt
```

## 🎮 Utilisation 📈 Entraînement

Pour entraîner l'agent et générer les graphiques de performance :```python -m models.entrainement```

**Paramètres optimaux :** 150 000 épisodes, $\alpha=0.2$, $\gamma=0.99$
Résultat : Génère le fichier ```p4_qtable_final.pkl``` et le graphique ```performance_p4.png```.

## 📊 Évaluation (Modes automatiques)

*VS Aléatoire :* ```python -m models.eval_agentvsaleatoire``` (Mesure de la robustesse). 

*VS Agent (Self-Play) :* ```python -m models.eval_agentvsagent``` (Analyse de l'équilibre).

## 🎮 Interface Pygame
Pour lancer le jeu avec le menu interactif : ```python main.py```


**Mode 1 : Humain vs Humain**

**Mode 2 : Humain vs Agent IA** (Défiez la machine)

**Mode 3 : Agent vs Agent (Self-Play), Visualisation accélérée** (Démonstration de l'IA)


## 📈 Résultats et analyse des KPIs

### 🧠 Apprentissage et Convergence
**Progression du Taux de Victoire :**  La moyenne mobile montre une montée en compétence constante, stabilisant l'agent au-dessus de ```60%``` de victoires en fin d'entraînement.

**Gestion de l'Exploration :**  La décroissance de l'Epsilon ($\epsilon$) a été configurée avec un facteur de  ```0.99997```, permettant une transition fluide de la découverte totale à l'exploitation pure vers le ```120 000ème``` épisode.

### ⚔️ Évaluation vs Joueur Aléatoire (200 parties)
**Domination tactique :** L'agent surclasse l'adversaire aléatoire avec ```111``` victoires contre ```89``` défaites.

**Efficacité offensive :** L'IA parvient à conclure des alignements dès que l'adversaire laisse une colonne critique ouverte. 

### 🤖 Évaluation en Self-Play (IA vs IA)
**Avantage du premier joueur :** Les tests confirment la théorie mathématique du Puissance 4 : le Joueur X (1er) l'emporte ```120``` fois contre ```80``` victoires pour le Joueur O.

**Absence de nuls :** À ce stade, l'agent privilégie encore l'attaque directe plutôt que le blocage systématique, menant à une absence de matchs nuls lors des évaluations.

## 🛠️ Configuration Technique & Optimisations

### 💰 Système de Récompenses (Reward Shaping)
Le système a été stabilisé avec des valeurs équilibrées pour favoriser la défense sans paralyser l'attaque :

**Victoire :** $+1.0$

**Défaite :** $-7.0$ force l'IA à développer une stratégie défensive rapide.

**Match Nul :** $+0.3$ (Bonus pour encourager l'IA à bloquer l'adversaire plutôt que de perdre)

**Pénalité de temps :** $-0.03$ par coup joué pour inciter l'IA à gagner le plus rapidement possible.


### 💾 Gestion de la Mémoire (Explosion Combinatoire)
Pour manipuler un espace d'états de $4,5 \times 10^{12}$ combinaisons en mode tabulaire, deux optimisations critiques ont été implémentées :

**Typage des données :** Conversion de la Q-Table en ```float16``` lors de la sauvegarde pour diviser par deux l'occupation en mémoire vive.

**Nettoyage préventif :** Utilisation de ```gc.collect()``` (Garbage Collector) tous les 25 000 épisodes pour éviter les crashs système lors des phases d'entraînement intensives.


## 📈 Visualisations et Analyse des Performances

Le projet génère automatiquement une série de graphiques permettant de valider l'apprentissage de l'IA.

### 🧠 Suivi de l'Entraînement
**Progression de l'IA :** Le graphique ```performance_p4.png``` (Win Rate) illustre la montée en compétence de l'agent.   

**Transition stratégique :** La courbe  ```eval_p4_aleatoire.png``` montre sur la courbe epsilon le passage de la découverte à l'exploitation des colonnes centrales. 


### 📊 Évaluation contre un joueur Aléatoire
**Domination tactique :** L'histogramme ```eval_p4_aleatoire.png``` confirme que l'IA punit les coups incohérents du joueur aléatoire.

**Robustesse défensive :** Visualisation de la capacité de l'IA à gagner rapidement dès qu'une ouverture se présente.

### ⚔️ Évaluation en Self-Play (Agent vs Agent)
**Atteinte de l'optimum :** Le graphique ```eval_p4_selfplay.png``` met en évidence l'avantage mathématique du premier joueur (X).



## 🧠 Difficultés rencontrés et solutions

**Explosion d'états :** La complexité du plateau $6 \times 7$ rend la convergence lente. L'agent a été entraîné en Self-Play (80%) et contre un Aléatoire (20%) pour diversifier les situations rencontrées.

**Sauvegarde incrémentale :** Implémentation d'un dictionnaire optimisé ne sauvegardant que les états réellement visités (```np.any(values != 0)```) pour garantir la portabilité du fichier ```.pkl```.


## 🚀 Améliorations Futures: Deep Q-Learning (IA Avancée)


**Deep Q-Learning (DQN) :** Remplacer la Q-Table par un réseau de neurones pour une mémoire illimitée.

**MCTS :** Implémenter la recherche arborescente Monte Carlo pour une vision de jeu à long terme (AlphaZero style).




## 📄 Licence

Ce projet est réalisé dans un cadre pédagogique.  
Tous droits réservés © 2026 Jessica SIGNE


## 📞 Contact

**Jessica SIGNE**  
📧 jessicasigne44@gmail.com

Pour toute question sur le projet, l'implémentation ou les résultats, n'hésitez pas à me contacter !


