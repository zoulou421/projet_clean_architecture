class EmployeeNotFoundException(Exception):
    """
    Levée quand un employé est introuvable.
    Cercle 4 (gateway) la lève.
    Cercle 3 (controller/presenter) l'attrape.
    """
    def __init__(self, id: int):
        super().__init__(f"❌ Employé avec l'id '{id}' introuvable")
        self.id = id


class EmployeeAlreadyExistsException(Exception):
    """Levée si un doublon est détecté."""
    def __init__(self, name: str):
        super().__init__(f"❌ L'employé '{name}' existe déjà")
        self.name = name


class EmployeeValidationException(Exception):
    """
    Levée lors d'une erreur de validation.
    Request model ou interactor la lève.
    Controller l'attrape.
    """
    def __init__(self, message: str):
        super().__init__(f"❌ Erreur de validation : {message}")
        self.message = message
