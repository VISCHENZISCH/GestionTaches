import os
from utils.color import Couleur
from app.src.gestionnaire_taches import GestionnaireTaches


def effacer_console():
    """Efface le contenu de la console selon l'OS"""
    os.system('cls' if os.name == 'nt' else 'clear')


def menu():
    """Interface utilisateur principale"""
    # ICI on instancie la classe APRES qu'elle a été définie
    gestionnaire = GestionnaireTaches()

    while True:
        effacer_console()
        print(Couleur.BLEU + "\n" + ":" * 60)
        print(Couleur.ROUGE + "GESTIONNAIRE DE TÂCHES".center(60))
        print(Couleur.BLEU + ":" * 60 + Couleur.FIN)
        print("\n")
        print("     1. Afficher toutes les tâches")
        print("     2. Afficher les tâches actives")
        print("     3. Afficher les tâches terminées")
        print("     4. Afficher les tâches haute priorité")
        print("     5. Ajouter une tâche")
        print("     6. Marquer une tâche comme terminée")
        print("     7. Réactiver une tâche")
        print("     8. Modifier une tâche")
        print("     9. Supprimer une tâche")
        print("     10. Statistiques")
        print("     0. Quitter")
        print("\n")
        print(Couleur.BLEU + f"{':' * 60}" + Couleur.FIN)

        choix = input(Couleur.FIN + "\nVotre choix (0-10): ").strip()

        if choix != "0":
            effacer_console()

        if choix == "0":
            print("Au revoir! Les tâches ont été sauvegardées.")
            break

        elif choix == "1":
            gestionnaire.afficher()

        elif choix == "2":
            gestionnaire.afficher("actives")

        elif choix == "3":
            gestionnaire.afficher("terminees")

        elif choix == "4":
            gestionnaire.afficher("haute")

        elif choix == "5":
            print("\n--- Ajouter une tâche ---")
            nom_tache = input("Nom de la tâche: ").strip()
            description = input("Description: ").strip()


            while True:
                priorite_str = input("Priorité (1:haute, 2:moyenne, 3:basse) [3]: ").strip()
                if not priorite_str:
                    priorite = 3
                    break
                if priorite_str in ["1", "2", "3"]:
                    priorite = int(priorite_str)
                    break
                print("Erreur : Priorité doit être 1, 2 ou 3.")

            date_echeance = input("Date d'échéance (YYYY-MM-DD) [facultatif]: ").strip()
            if not date_echeance:
                date_echeance = None

            gestionnaire.ajouter(nom_tache, description, priorite, date_echeance)

        elif choix == "6":
            if gestionnaire.taches:
                gestionnaire.afficher("actives")
                try:
                    id_tache = int(input("\nID de la tâche à terminer: "))
                    gestionnaire.terminer(id_tache)
                except ValueError:
                    print("Erreur : ID doit être un nombre.")
            else:
                print("Aucune tâche à marquer comme terminée.")

        elif choix == "7":
            if gestionnaire.taches:
                gestionnaire.afficher("terminees")
                try:
                    id_tache = int(input("\nID de la tâche à réactiver: "))
                    gestionnaire.reactiver(id_tache)
                except ValueError:
                    print("Erreur : ID doit être un nombre.")
            else:
                print("Aucune tâche à réactiver.")

        elif choix == "8":
            if gestionnaire.taches:
                gestionnaire.afficher()
                try:
                    id_tache = int(input("\nID de la tâche à modifier: "))

                    nouveau_nom = input("Nouveau nom [laisser vide pour ne pas modifier]: ").strip()
                    if not nouveau_nom:
                        nouveau_nom = None

                    nouvelle_description = input("Nouvelle description [laisser vide pour ne pas modifier]: ").strip()
                    if not nouvelle_description:
                        nouvelle_description = None

                    nouvelle_priorite = input("Nouvelle priorité (1/2/3) [laisser vide pour ne pas modifier]: ").strip()
                    if nouvelle_priorite in ["1", "2", "3"]:
                        nouvelle_priorite = int(nouvelle_priorite)
                    else:
                        nouvelle_priorite = None

                    gestionnaire.modifier(id_tache, nouveau_nom, nouvelle_description, nouvelle_priorite)
                except ValueError:
                    print("Erreur : ID doit être un nombre.")
            else:
                print("Aucune tâche à modifier.")

        elif choix == "9":
            if gestionnaire.taches:
                gestionnaire.afficher()
                try:
                    id_tache = int(input("\nID de la tâche à supprimer: "))
                    confirmation = input(f"Êtes-vous sûr de vouloir supprimer la tâche #{id_tache}? (o/n): ").lower()
                    if confirmation == 'o':
                        gestionnaire.supprimer(id_tache)
                    else:
                        print("Suppression annulée.")
                except ValueError:
                    print("Erreur : ID doit être un nombre.")
            else:
                print("Aucune tâche à supprimer.")

        elif choix == "10":
            gestionnaire.statistique()

        else:
            print("Choix invalide. Veuillez entrer un nombre entre 0 et 10.")

        input("\nAppuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    # Le programme
    menu()