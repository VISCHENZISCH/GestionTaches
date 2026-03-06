from datetime import datetime
from utils.color import Couleur
""" Tâche """
class Tache:
    def __init__(self, nom_tache, description, priorite=3):
        self.id = None
        self.nom_tache = nom_tache
        self.description =  description
        self.priorite = priorite # 1: haute, 2: Moyenne, 3: Basse
        self.terminee = False
        self.date_creation  = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.date_echeance = None

    def to_dict(self):
        """Convertit la tâche en dictionnaire pour la sauvegarde """
        return {
            'id': self.id,
            'nom_tache': self.nom_tache,
            'description': self.description,
            'priorite': self.priorite,
            'terminee': self.terminee,
            'date_creation': self.date_creation,
            'date_echeance': self.date_echeance
        }

    @classmethod
    def from_dict(cls, data):
        """Créer une tâche à partir d'un dictionnaire"""
        tache = cls(data['nom_tache'], data['description'], data['priorite'])
        tache.id = data['id']
        tache.terminee = data['terminee']
        tache.date_creation = data['date_creation']
        tache.date_echeance = data['date_echeance']
        return tache
    def __str__(self):
        etat = "[*]" if self.terminee else "[::]"
        priorite_str = ["Haute", "Moyenne", "Basse"][self.priorite-1]
        echeance = f" | Echéance: {self.date_echeance}" if self.date_echeance else ""
        return f"{etat} #{self.id:03d} {self.nom_tache} ({priorite_str}){echeance}"
