from use_cases.boundaries.output_boundary              import IEmployeeOutputBoundary
from use_cases.response_models.employee_response_model import EmployeeResponseModel


class EmployeePresenter(IEmployeeOutputBoundary):
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 3 — PRESENTER                         ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  Le presenter REÇOIT le response model de            ║
    ║  l'interactor et le FORMATE pour l'affichage.        ║
    ║                                                      ║
    ║  Il implémente l'OUTPUT BOUNDARY (cercle 2).         ║
    ║                                                      ║
    ║  NOUVEAUTÉ MAJEURE :                                 ║
    ║  En hexagonale → le CLIAdapter fait TOUT :           ║
    ║  reçoit la commande ET affiche le résultat.          ║
    ║                                                      ║
    ║  En Clean Arch → séparation stricte :                ║
    ║  Controller   → reçoit la commande                   ║
    ║  Presenter    → formate et affiche le résultat       ║
    ║                                                      ║
    ║  Pourquoi ? Parce que la PRÉSENTATION est une        ║
    ║  responsabilité distincte de la RÉCEPTION.           ║
    ║  Demain, pour afficher en HTML au lieu du terminal,  ║
    ║  on crée HtmlPresenter — le controller ne change pas.║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    def present_employee(self, response: EmployeeResponseModel) -> dict:
        """Formate un employé unique pour l'affichage"""
        return response.to_dict()

    def present_employees(self, responses: list) -> list:
        """Formate une liste d'employés pour l'affichage"""
        return [r.to_dict() for r in responses]

    def present_success(self, message: str) -> dict:
        """Formate un message de succès"""
        return {"status": "success", "message": message}
