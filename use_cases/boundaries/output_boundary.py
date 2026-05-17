from abc import ABC, abstractmethod
from use_cases.response_models.employee_response_model import EmployeeResponseModel


class IEmployeeOutputBoundary(ABC):
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 2 — OUTPUT BOUNDARY                   ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  L'output boundary est la FRONTIÈRE entre le         ║
    ║  cercle 2 (Use Cases) et le cercle 3 (Presenters).   ║
    ║                                                      ║
    ║  L'INTERACTOR (use case) appelle ce contrat pour     ║
    ║  envoyer le résultat au PRESENTER (cercle 3).        ║
    ║                                                      ║
    ║  NOUVEAUTÉ MAJEURE par rapport à l'hexagonale :      ║
    ║  En hexagonale → le use case RETOURNE un dict        ║
    ║  En Clean Arch → le use case APPELLE le presenter    ║
    ║  via l'output boundary (inversion de contrôle)       ║
    ║                                                      ║
    ║  C'est le pattern "Observer" ou "Callback" :         ║
    ║  l'interactor ne sait pas QUI reçoit le résultat,   ║
    ║  il appelle juste le contrat.                        ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    @abstractmethod
    def present_employee(self, response: EmployeeResponseModel) -> dict:
        """Présenter un employé unique"""
        pass

    @abstractmethod
    def present_employees(self, responses: list) -> list:
        """Présenter une liste d'employés"""
        pass

    @abstractmethod
    def present_success(self, message: str) -> dict:
        """Présenter un message de succès"""
        pass
