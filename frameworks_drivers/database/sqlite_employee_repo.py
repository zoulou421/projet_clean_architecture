from interface_adapters.gateways.employee_gateway import IEmployeeGateway
from entities                                     import Employee
from exceptions                                   import EmployeeNotFoundException


class SQLiteEmployeeRepo(IEmployeeGateway):
    """
    ╔══════════════════════════════════════════════════════╗
    ║        CERCLE 4 — SQLITE REPOSITORY                 ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  DÉFINITION :                                        ║
    ║  Implémentation CONCRÈTE du gateway (cercle 3).      ║
    ║  Seul endroit du projet qui écrit du SQL.            ║
    ║                                                      ║
    ║  DIFFÉRENCE AVEC L'HEXAGONALE :                      ║
    ║  Hexagonale → SQLiteAdapter implémente               ║
    ║               IEmployeeRepository (port sortant      ║
    ║               défini dans domain/ports/outbound/)    ║
    ║                                                      ║
    ║  Clean Arch → SQLiteEmployeeRepo implémente          ║
    ║               IEmployeeGateway (gateway défini       ║
    ║               dans interface_adapters/gateways/)     ║
    ║                                                      ║
    ║  La frontière est tracée différemment :              ║
    ║  En hexagonale → le domaine possède le contrat       ║
    ║  En Clean Arch → le cercle 3 possède le contrat      ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """

    def __init__(self, db):
        self._db = db

    # -------------------------------------------------------- #
    #  CREATE                                                   #
    # -------------------------------------------------------- #
    def save(self, employee: Employee) -> Employee:
        with self._db.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO employees (first_name, last_name, email)
                VALUES (:first_name, :last_name, :email)
                """,
                {
                    "first_name": employee.first_name,
                    "last_name":  employee.last_name,
                    "email":      employee.email,
                }
            )
            conn.commit()
            employee.id = cursor.lastrowid
            return employee

    # -------------------------------------------------------- #
    #  READ                                                     #
    # -------------------------------------------------------- #
    def find_by_id(self, id: int) -> Employee:
        with self._db.get_connection() as conn:
            cursor = conn.execute(
                "SELECT * FROM employees WHERE id = :id",
                {"id": id}
            )
            row = cursor.fetchone()
            if not row:
                raise EmployeeNotFoundException(id)
            return self._from_row(row)

    def find_all(self) -> list[Employee]:
        with self._db.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM employees")
            return [self._from_row(row) for row in cursor.fetchall()]

    # -------------------------------------------------------- #
    #  UPDATE                                                   #
    # -------------------------------------------------------- #
    def update(self, employee: Employee) -> Employee:
        with self._db.get_connection() as conn:
            conn.execute(
                """
                UPDATE employees
                SET first_name = :first_name,
                    last_name  = :last_name,
                    email      = :email
                WHERE id = :id
                """,
                {
                    "first_name": employee.first_name,
                    "last_name":  employee.last_name,
                    "email":      employee.email,
                    "id":         employee.id,
                }
            )
            conn.commit()
            return employee

    # -------------------------------------------------------- #
    #  DELETE                                                   #
    # -------------------------------------------------------- #
    def delete(self, id: int) -> None:
        with self._db.get_connection() as conn:
            conn.execute(
                "DELETE FROM employees WHERE id = :id",
                {"id": id}
            )
            conn.commit()

    # -------------------------------------------------------- #
    #  MAPPER INTERNE                                           #
    # -------------------------------------------------------- #
    def _from_row(self, row: tuple) -> Employee:
        """Convertit une ligne SQLite en entité Employee"""
        return Employee(
            id=row[0],
            first_name=row[1],
            last_name=row[2],
            email=row[3] if len(row) > 3 else None
        )
