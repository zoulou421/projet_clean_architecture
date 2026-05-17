from abc import ABC, abstractmethod
from use_cases.request_models.employee_request_model import EmployeeRequestModel


class IEmployeeInputBoundary(ABC):
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 2 — INPUT BOUNDARY                    ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  L'input boundary est la FRONTIÈRE entre le          ║
    ║  cercle 3 (Interface Adapters) et le cercle 2        ║
    ║  (Use Cases).                                        ║
    ║                                                      ║
    ║  C'est le contrat que le CONTROLLER (cercle 3)       ║
    ║  utilise pour parler au USE CASE (cercle 2).         ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  Hexagonale → IEmployeeUseCase (port entrant)        ║
    ║  Clean Arch → IEmployeeInputBoundary                 ║
    ║  Le mot "boundary" insiste sur la notion de          ║
    ║  FRONTIÈRE entre deux cercles.                       ║
    ║                                                      ║
    ║  RÈGLE : défini dans le cercle 2, utilisé par        ║
    ║  le cercle 3, implémenté par l'interactor.           ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    @abstractmethod
    def create_employee(self, request: EmployeeRequestModel) -> dict:
        """Créer un nouvel employé"""
        pass

    @abstractmethod
    def get_employee_by_id(self, id: int) -> dict:
        """Obtenir un employé par son id"""
        pass

    @abstractmethod
    def get_all_employees(self) -> list:
        """Obtenir tous les employés"""
        pass

    @abstractmethod
    def update_employee(self, id: int, request: EmployeeRequestModel) -> dict:
        """Mettre à jour un employé"""
        pass

    @abstractmethod
    def delete_employee(self, id: int) -> None:
        """Supprimer un employé"""
        pass
