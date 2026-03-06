import json
import os
from datetime import datetime
from utils.color import Couleur
from app.src.tache import Tache
"""Gestionnaire des Tâches"""

class GestionnaireTaches:
    def __init__(self, fichier=None):
        if fichier is None:
            BASE_DIR = os.path.dirname(os.path.abspath(__file__))
            fichier = os.path.join(BASE_DIR, "..", "..", "data", "taches.json")
        self.fichier = fichier
        self.taches = []
        self.prochain_id = 1
        self.charger()

    def ajouter(self, nom_tache, description, priorite=3, date_echeance=None):
        """ Ajout de nouvelle tâche """
        if not description.strip():
            print(Couleur.ROUGE + "Erreur : La description ne peut pas être vide.")
            return False

        if priorite not in [1, 2, 3]:
            print(Couleur.ROUGE + "Erreur: Priorité doit être 1 (haute), 2 moyenne ou 3 (basse")
            return False
        tache = Tache(nom_tache, description, priorite)
        tache.id = self.prochain_id
        tache.date_echeance = date_echeance
        self.taches.append(tache)
        self.prochain_id +=1
        self.sauvegarder()
        print(Couleur.VERT + f"[*] Tâche '{tache.nom_tache}' ajoutée avec succès!")
        return True
    def afficher(self, filtre=None):
        """ Affiche toutes les tâches ou les tâches filtrées"""
        if not self.taches:
            print(Couleur.ORANGE + "[!] Aucune tâche pour le moment.")
            return

        taches_a_afficher =  self.taches

        #Application des filtres

        if filtre == "terminees":
            taches_a_afficher = [t for t in self.taches if t.terminee]
            titre = "TÂCHES TERMINÉES"
            c = Couleur.BLEU
        elif filtre == "actives":
            taches_a_afficher = [t for t in self.taches if not t.terminee]
            titre = "TÂCHES ACTIVES"
            c = Couleur.BLEU
        elif filtre == "haute":
            taches_a_afficher = [t for t in self.taches if t.priorite == 1]
            titre = "TÂCHES HAUTE PRIORITÉ"
            c = Couleur.BLEU
        else:
            titre = "TOUTES LES TÂCHES"
            c = Couleur.ORANGE

        if not taches_a_afficher:
            print(Couleur.JAUNE + f"Aucune tâche correspond au filtre '{filtre}'.")
            return

        print(f"\n{':' * 60}")
        titre_final = f"{titre} ({len(taches_a_afficher)} tâches)"
        print(c + titre_final.center(60) + Couleur.FIN)
        print(':' * 60)

        # Tri par priorité (haute en premier) et par état (actives en premier)

        taches_a_afficher.sort(key=lambda x: (x.priorite, x.terminee))
        for tache in taches_a_afficher:

            print(f"  {tache}")
            print(Couleur.ORANGE + f"{'-' * 60}" + Couleur.FIN)

    def terminer(self, id_tache ):
        """ Marque une tâche comme terminée """
        tache = self._trouver_tache(id_tache)
        if tache:
            if tache.terminee:
                print(Couleur.VERT + f"La tâche ID =  {id_tache} est déjà terminée.")
            else:
                tache.terminee = True
                self.sauvegarder()
                print(Couleur.ORANGE + f"[*] Tâche ID = {id_tache}  marquée comme terminée!" + Couleur.FIN)
            return True
        return  False

    def reactiver(self, id_tache):
        """ Remet la tâche en cours """
        tache = self._trouver_tache(id_tache)
        if tache:
            if not tache.terminee:
                print(f"La tâche ID = {id_tache} est déjà active.")
            else:
                tache.terminee = False
                self.sauvegarder()
                print(Couleur.VERT + f"[*] Tâche ID =  {id_tache}  réactivée!" + Couleur.FIN)
            return  True
        return  False

    def supprimer(self, id_tache):
        """ Supprimer une tâche"""
        tache = self._trouver_tache(id_tache)
        if tache:
            self.taches.remove(tache)
            self.sauvegarder()
            print(Couleur.VERT +   f"[-] Tâche ID = {id_tache}  supprimée!" +Couleur.FIN)
            return True
        return False

    def modifier(self, id_tache, nouveau_nom_tache, nouvelle_description=None, nouvelle_priorite=None):
        """def modifier(self, id_tache, nouvelle_description=None, nouvelle_priorite=None): """
        tache = self._trouver_tache(id_tache)
        if not tache:
            return False

        modifications = []

        if nouveau_nom_tache:
            tache.nom_tache = nouveau_nom_tache
            modifications.append("nom_tache")
        if nouvelle_description:
            tache.description = nouvelle_description
            modifications.append("description")

        if nouvelle_priorite in [1, 2, 3]:
            tache.priorite = nouvelle_priorite
            modifications.append("priorité")

        if modifications:
            self.sauvegarder()
            print(f"[*] Tâche ID = '{id_tache}' modifiée ({', '.join(modifications)})!")
            return True

        print("Aucune modification effectuée.")
        return False

    def _trouver_tache(self, id_tache):
        """Trouve une tâche par son ID"""
        for tache in self.taches:
            if tache.id == id_tache:
                return tache
        print(f"Erreur : Tâche ID = '{id_tache}' introuvable.")
        return None

    def sauvegarder(self):
        """Sauvegarde toutes les tâches dans un fichier JSON"""

        try:
            data = {
                'prochain_id': self.prochain_id,
                'taches': [tache.to_dict() for tache in self.taches]
            }
            with open(self.fichier, 'w', encoding='utf-8')  as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Erreur lors de la sauvegarde : {e}")

    def charger(self):
        """Charge les tâhes un fichier json"""
        if not os.path.exists(self.fichier):
            return
        try:
            with open(self.fichier, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.prochain_id = data['prochain_id']
            self.taches = [Tache.from_dict(t) for t in data['taches']]
            print(Couleur.JAUNE  + f"[*] {len(self.taches)} tâches chargées depuis '{self.fichier}'")
        except Exception as e:
            print(Couleur.ROUGE  +   f"Erreur lors du chargement : {e}")
            #Réinitialer en cas d'erreur
            self.taches = []
            self.prochain_id = 1

    def statistique(self):
        """Affiche des statistiques sur les tâches"""
        if not self.taches:
            print("Aucune tâche pour les statistiques.")
            return

        total =len(self.taches)
        terminees = sum(1 for t in self.taches if t.terminee)
        actives = total - terminees
        haute_priorite = sum(1 for t in self.taches if t.priorite == 1)

        print("\n" + ":"*60)
        print(Couleur.BLEU + "STATISTIQUES".center(60) + Couleur.FIN)
        print(":" * 60)
        print(f"Total des tâches : {total}")
        print(f"Tâches terminées : {terminees} ({terminees / total * 100:.1f}%)")
        print(f"Tâches actives : {actives} ({actives / total * 100:.1f}%)")
        print(f"Tâches haute priorité : {haute_priorite}")

        # Tâches les plus anciennes encore actives
        taches_actives = [t for t in self.taches if not t.terminee]
        if taches_actives:
            plus_ancienne = min(taches_actives, key=lambda x: x.date_creation)
            jours = (datetime.now() - datetime.strptime(plus_ancienne.date_creation, "%Y-%m-%d %H:%M")).days
            print(f"Tâche active la plus ancienne : #{plus_ancienne.id} ({jours} jours)")
