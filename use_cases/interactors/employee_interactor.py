from entities                                          import Employee
from use_cases.boundaries.input_boundary               import IEmployeeInputBoundary
from use_cases.boundaries.output_boundary              import IEmployeeOutputBoundary
from use_cases.request_models.employee_request_model   import EmployeeRequestModel
from use_cases.response_models.employee_response_model import EmployeeResponseModel
from interface_adapters.gateways.employee_gateway      import IEmployeeGateway
from exceptions                                        import EmployeeValidationException


class EmployeeInteractor(IEmployeeInputBoundary):
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 2 — INTERACTOR                        ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  L'interactor est le NOM EXACT qu'Uncle Bob donne    ║
    ║  au use case concret dans la Clean Architecture.     ║
    ║                                                      ║
    ║  Il implémente l'INPUT BOUNDARY (contrat entrant)    ║
    ║  et utilise l'OUTPUT BOUNDARY (contrat sortant)      ║
    ║  pour envoyer le résultat au presenter.              ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  Hexagonale → EmployeeUseCase RETOURNE un dict       ║
    ║  Clean Arch → EmployeeInteractor APPELLE             ║
    ║               output_boundary.present_employee()     ║
    ║                                                      ║
    ║  DÉPENDANCES :                                       ║
    ║  ✅ IEmployeeInputBoundary  (cercle 2 — contrat)    ║
    ║  ✅ IEmployeeOutputBoundary (cercle 2 — contrat)    ║
    ║  ✅ IEmployeeGateway        (cercle 3 — contrat)    ║
    ║  ✅ Employee                (cercle 1 — entité)     ║
    ║  ❌ SQLite, CLI, frameworks                         ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    def __init__(
        self,
        gateway: IEmployeeGateway,
        output_boundary: IEmployeeOutputBoundary
    ):
        self._gateway         = gateway          # cercle 3 — persistance
        self._output_boundary = output_boundary  # cercle 3 — presenter

    # -------------------------------------------------------- #
    #  CREATE                                                   #
    # -------------------------------------------------------- #
    def create_employee(self, request: EmployeeRequestModel) -> dict:
        # 1. Valider le format
        request.validate()

        # 2. Créer l'entité (cercle 1)
        employee = Employee(
            first_name=request.first_name,
            last_name=request.last_name,
            email=request.email
        )

        # 3. Vérifier les règles métier (cercle 1)
        if not employee.is_valid():
            raise EmployeeValidationException("Données employé invalides")

        # 4. Persister via le gateway (cercle 3)
        saved = self._gateway.save(employee)

        # 5. Construire le response model
        response = self._to_response_model(saved)

        # 6. Envoyer au presenter via l'output boundary
        return self._output_boundary.present_employee(response)

    # -------------------------------------------------------- #
    #  READ                                                     #
    # -------------------------------------------------------- #
    def get_employee_by_id(self, id: int) -> dict:
        employee = self._gateway.find_by_id(id)
        response = self._to_response_model(employee)
        return self._output_boundary.present_employee(response)

    def get_all_employees(self) -> list:
        employees = self._gateway.find_all()
        responses = [self._to_response_model(e) for e in employees]
        return self._output_boundary.present_employees(responses)

    # -------------------------------------------------------- #
    #  UPDATE                                                   #
    # -------------------------------------------------------- #
    def update_employee(self, id: int, request: EmployeeRequestModel) -> dict:
        request.validate()
        employee            = self._gateway.find_by_id(id)
        employee.first_name = request.first_name
        employee.last_name  = request.last_name
        employee.email      = request.email
        updated             = self._gateway.update(employee)
        response            = self._to_response_model(updated)
        return self._output_boundary.present_employee(response)

    # -------------------------------------------------------- #
    #  DELETE                                                   #
    # -------------------------------------------------------- #
    def delete_employee(self, id: int) -> None:
        self._gateway.find_by_id(id)  # vérifie existence
        self._gateway.delete(id)
        return self._output_boundary.present_success(
            f"Employé id={id} supprimé avec succès")

    # -------------------------------------------------------- #
    #  MÉTHODE PRIVÉE                                           #
    # -------------------------------------------------------- #
    def _to_response_model(self, employee: Employee) -> EmployeeResponseModel:
        """Convertit une entité Employee en ResponseModel"""
        return EmployeeResponseModel(
            id=employee.id,
            first_name=employee.first_name,
            last_name=employee.last_name,
            email=employee.email
        )
