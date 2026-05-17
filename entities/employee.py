from dataclasses import dataclass, field


@dataclass
class Employee:
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 1 — ENTITY                            ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  C'est le cercle le plus intérieur.                  ║
    ║  Il contient les règles métier FONDAMENTALES         ║
    ║  qui s'appliquent à toute l'entreprise.              ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  En hexagonale → Employee est une entité domaine     ║
    ║  En Clean Arch → Employee est une ENTITY qui         ║
    ║  encapsule les règles critiques de l'entreprise,     ║
    ║  pas seulement d'une application.                    ║
    ║                                                      ║
    ║  RÈGLE ABSOLUE :                                     ║
    ║  Ce cercle ne connaît aucun autre cercle.            ║
    ║  Zéro import externe. Zéro dépendance.               ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    first_name: str
    last_name:  str
    email:      str = None
    id:         int = field(default=None)

    # -------------------------------------------------------- #
    #  RÈGLES MÉTIER FONDAMENTALES                              #
    #  Ces règles existent indépendamment de toute application #
    # -------------------------------------------------------- #

    def full_name(self) -> str:
        """Règle d'entreprise : le nom complet d'un employé"""
        return f"{self.first_name} {self.last_name}"

    def has_email(self) -> bool:
        """Règle d'entreprise : un email valide contient @"""
        return self.email is not None and "@" in self.email

    def is_valid(self) -> bool:
        """
        Règle d'entreprise : un employé doit avoir
        un prénom et un nom non vides.
        Cette règle s'applique partout dans l'entreprise,
        quelle que soit l'application.
        """
        return (
            bool(self.first_name and self.first_name.strip()) and
            bool(self.last_name  and self.last_name.strip())
        )

    def __repr__(self):
        return (
            f"Employee("
            f"id={self.id}, "
            f"full_name={self.full_name()}, "
            f"email={self.email})"
        )
