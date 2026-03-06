# Gestionnaire de Tâches Python

Un gestionnaire de tâches robuste en ligne de commande (CLI) avec persistance des données au format JSON, gestion des priorités et statistiques intégrées.

##Fonctionnalités

- **Gestion complète des tâches** : Ajout, modification, suppression, marquage comme terminé/actif.
- **Priorisation** : 3 niveaux de priorité (Haute, Moyenne, Basse).
- **Persistance** : Sauvegarde automatique dans un fichier `taches.json`.


## Structure du Projet

```bash
GestionTaches/
├── app/
│   ├── main.py                # Point d'entrée de l'application
│   └── src/
│       ├── gestionnaire_taches.py # Logique métier de gestion
│       └── tache.py           # Modèle de données Tache
├── data/
│   └── taches.json            # Base de données (JSON)
├── utils/
│   └── color.py               # Utilitaires de couleurs CLI
└── README.md                  # Documentation
```

## Installation & Lancement

### Prérequis
- Python 3.6 ou supérieur.

### Lancement
Pour lancer l'application, exécutez la commande suivante depuis la racine du projet :

```bash
export PYTHONPATH=$PYTHONPATH:.
python3 app/main.py
```
*(Ou utilisez simplement `python3 -m app.main`)*
