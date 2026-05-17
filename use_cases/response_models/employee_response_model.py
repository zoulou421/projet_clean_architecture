from dataclasses import dataclass, field


@dataclass
class EmployeeResponseModel:
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 2 — RESPONSE MODEL                    ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  Structure de données SORTANTE du use case           ║
    ║  vers le presenter (cercle 3).                       ║
    ║                                                      ║
    ║  IMPORTANT :                                         ║
    ║  L'interactor PRODUIT ce model.                      ║
    ║  Le presenter le CONSOMME pour l'affichage.          ║
    ║  Le controller ne le touche jamais directement.      ║
    ║                                                      ║
    ║  C'est une nouveauté par rapport à l'hexagonale :    ║
    ║  le response model est produit par le use case       ║
    ║  et envoyé au presenter via l'output boundary.       ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    id:         int
    first_name: str
    last_name:  str
    email:      str = None
    full_name:  str = field(default=None, init=False)

    def __post_init__(self):
        self.full_name = f"{self.first_name} {self.last_name}"

    def to_dict(self) -> dict:
        return {
            "id":         self.id,
            "first_name": self.first_name,
            "last_name":  self.last_name,
            "email":      self.email,
            "full_name":  self.full_name,
        }

    def __repr__(self):
        return (
            f"EmployeeResponseModel("
            f"id={self.id}, "
            f"full_name={self.full_name}, "
            f"email={self.email})"
        )
