from abc import ABC, abstractmethod
from entities import Employee


class IEmployeeGateway(ABC):
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 3 — GATEWAY (interface)               ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  Le gateway est l'ABSTRACTION de persistance         ║
    ║  définie dans le cercle 3.                           ║
    ║                                                      ║
    ║  L'INTERACTOR (cercle 2) l'utilise pour accéder      ║
    ║  aux données sans savoir si c'est SQLite ou          ║
    ║  PostgreSQL derrière.                                ║
    ║                                                      ║
    ║  L'IMPLÉMENTATION concrète vit dans le cercle 4      ║
    ║  (frameworks_drivers/database/sqlite_employee_repo)  ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  Hexagonale → IEmployeeRepository (port sortant)     ║
    ║               défini dans domain/ports/outbound/     ║
    ║  Clean Arch → IEmployeeGateway                       ║
    ║               défini dans interface_adapters/        ║
    ║               (cercle 3, pas le domaine)             ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    @abstractmethod
    def save(self, employee: Employee) -> Employee:
        pass

    @abstractmethod
    def find_by_id(self, id: int) -> Employee:
        pass

    @abstractmethod
    def find_all(self) -> list[Employee]:
        pass

    @abstractmethod
    def update(self, employee: Employee) -> Employee:
        pass

    @abstractmethod
    def delete(self, id: int) -> None:
        pass
