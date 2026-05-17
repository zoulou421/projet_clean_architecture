from interface_adapters.controllers.employee_controller import EmployeeController


class CLIDriver:
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 4 — CLI DRIVER                        ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  Le driver est le point d'entrée du cercle 4.        ║
    ║  Il reçoit les commandes de l'utilisateur            ║
    ║  et les délègue au CONTROLLER (cercle 3).            ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  Hexagonale → CLIAdapter fait TOUT                   ║
    ║  Clean Arch → CLIDriver délègue au Controller        ║
    ║               qui délègue à l'Interactor             ║
    ║               qui appelle le Presenter               ║
    ║                                                      ║
    ║  Pourquoi "Driver" ?                                 ║
    ║  Uncle Bob appelle "drivers" les composants          ║
    ║  qui PILOTENT le système depuis l'extérieur.         ║
    ║  Un driver conduit — il ne décide pas.               ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    def __init__(self, controller: EmployeeController):
        self._controller = controller

    def run_create(self, first_name: str, last_name: str, email: str = None):
        return self._controller.create(first_name, last_name, email)

    def run_get(self, id: int):
        return self._controller.get(id)

    def run_list(self):
        return self._controller.list_all()

    def run_update(self, id: int, first_name: str, last_name: str, email: str = None):
        return self._controller.update(id, first_name, last_name, email)

    def run_delete(self, id: int):
        return self._controller.delete(id)
