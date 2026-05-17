from use_cases.boundaries.input_boundary             import IEmployeeInputBoundary
from use_cases.request_models.employee_request_model import EmployeeRequestModel
from exceptions                                      import (
    EmployeeNotFoundException,
    EmployeeValidationException,
)


class EmployeeController:
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 3 — CONTROLLER                        ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  Le controller reçoit les commandes du monde         ║
    ║  extérieur (CLI, HTTP, etc.) et les traduit en       ║
    ║  REQUEST MODELS pour l'interactor.                   ║
    ║                                                      ║
    ║  Il utilise l'INPUT BOUNDARY pour appeler            ║
    ║  l'interactor — jamais directement.                  ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  Hexagonale → CLIAdapter fait TOUT :                 ║
    ║               reçoit + construit request + affiche   ║
    ║                                                      ║
    ║  Clean Arch → Controller reçoit et construit         ║
    ║               le request model uniquement.           ║
    ║               Le presenter gère l'affichage.         ║
    ║                                                      ║
    ║  RÈGLE : ne connaît que l'INPUT BOUNDARY (cercle 2) ║
    ║  Jamais l'interactor concret, jamais SQLite.         ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    def __init__(self, input_boundary: IEmployeeInputBoundary):
        self._input_boundary = input_boundary

    # -------------------------------------------------------- #
    #  ACTIONS                                                  #
    # -------------------------------------------------------- #

    def create(self, first_name: str, last_name: str, email: str = None):
        try:
            request = EmployeeRequestModel(
                first_name=first_name,
                last_name=last_name,
                email=email
            )
            result = self._input_boundary.create_employee(request)
            print(f"✅ Créé : {result}")
            return result
        except EmployeeValidationException as e:
            print(f"{e}")

    def get(self, id: int):
        try:
            result = self._input_boundary.get_employee_by_id(id)
            print(f"🔍 Trouvé : {result}")
            return result
        except EmployeeNotFoundException as e:
            print(f"{e}")

    def list_all(self):
        results = self._input_boundary.get_all_employees()
        if not results:
            print("📋 Aucun employé trouvé")
            return results
        for emp in results:
            print(f"📋 {emp}")
        return results

    def update(self, id: int, first_name: str, last_name: str, email: str = None):
        try:
            request = EmployeeRequestModel(
                first_name=first_name,
                last_name=last_name,
                email=email
            )
            result = self._input_boundary.update_employee(id, request)
            print(f"✏️  Mis à jour : {result}")
            return result
        except (EmployeeNotFoundException, EmployeeValidationException) as e:
            print(f"{e}")

    def delete(self, id: int):
        try:
            result = self._input_boundary.delete_employee(id)
            print(f"🗑️  {result['message']}")
        except EmployeeNotFoundException as e:
            print(f"{e}")
