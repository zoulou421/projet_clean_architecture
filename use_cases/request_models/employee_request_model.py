from dataclasses import dataclass
from exceptions   import EmployeeValidationException


@dataclass
class EmployeeRequestModel:
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 2 — REQUEST MODEL                     ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  Structure de données ENTRANTE vers le use case.     ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC LE DTO :                            ║
    ║  En hexagonale → EmployeeRequestDTO                  ║
    ║  En Clean Arch → EmployeeRequestModel                ║
    ║  Le nom "model" insiste sur le fait que c'est        ║
    ║  une structure de données pure du cercle 2,          ║
    ║  pas un objet de transfert générique.                ║
    ║                                                      ║
    ║  APPARTIENT au cercle 2 car c'est le use case        ║
    ║  qui définit ce dont il a besoin en entrée.          ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    first_name: str
    last_name:  str
    email:      str = None

    def validate(self):
        """Validation du FORMAT — pas du métier"""
        if not self.first_name or not self.first_name.strip():
            raise EmployeeValidationException("Le prénom est obligatoire")
        if not self.last_name or not self.last_name.strip():
            raise EmployeeValidationException("Le nom est obligatoire")
        if self.email and "@" not in self.email:
            raise EmployeeValidationException(
                f"Email invalide : {self.email}")
