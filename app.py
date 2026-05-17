"""
╔══════════════════════════════════════════════════════════════╗
║         APP.PY — ASSEMBLAGE CLEAN ARCHITECTURE              ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  C'est ici que les 4 cercles sont connectés.                 ║
║  On instancie de l'extérieur vers l'intérieur,               ║
║  puis on injecte de l'intérieur vers l'extérieur.            ║
║                                                              ║
║  ORDRE D'ASSEMBLAGE :                                        ║
║                                                              ║
║  1. Database          (cercle 4 — infrastructure)            ║
║  2. SQLiteEmployeeRepo (cercle 4 — implémente gateway)       ║
║  3. EmployeePresenter  (cercle 3 — implémente output boundary)║
║  4. EmployeeInteractor (cercle 2 — reçoit gateway + presenter)║
║  5. EmployeeController (cercle 3 — reçoit l'interactor)      ║
║  6. CLIDriver          (cercle 4 — reçoit le controller)     ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""

from frameworks_drivers.database.connection            import Database
from frameworks_drivers.database.sqlite_employee_repo  import SQLiteEmployeeRepo
from frameworks_drivers.cli.cli_driver                 import CLIDriver
from interface_adapters.controllers.employee_controller import EmployeeController
from interface_adapters.presenters.employee_presenter   import EmployeePresenter
from use_cases.interactors.employee_interactor          import EmployeeInteractor

# ------------------------------------------------------------ #
#  ASSEMBLAGE DES 4 CERCLES                                    #
# ------------------------------------------------------------ #

# Cercle 4 — Infrastructure
db   = Database()
repo = SQLiteEmployeeRepo(db)

# Cercle 3 — Presenter (implémente output boundary)
presenter = EmployeePresenter()

# Cercle 2 — Interactor (reçoit gateway + presenter)
interactor = EmployeeInteractor(
    gateway=repo,
    output_boundary=presenter
)

# Cercle 3 — Controller (reçoit l'input boundary)
controller = EmployeeController(input_boundary=interactor)

# Cercle 4 — Driver CLI (reçoit le controller)
cli = CLIDriver(controller=controller)

# ------------------------------------------------------------ #
#  DÉMONSTRATION                                               #
# ------------------------------------------------------------ #

print("=" * 55)
print("  CLEAN ARCHITECTURE — 4 cercles concentriques")
print("=" * 55)

print("\n── CREATE ──────────────────────────────────────────")
cli.run_create("Bonevy",  "BEBY",  "bonevy@email.com")
cli.run_create("Alice",   "SMITH", "alice@email.com")
cli.run_create("Bob",     "JONES", "bob@email.com")

print("\n── READ ONE ────────────────────────────────────────")
cli.run_get(1)

print("\n── READ ALL ────────────────────────────────────────")
cli.run_list()

print("\n── UPDATE ──────────────────────────────────────────")
cli.run_update(1, "Bonevy", "UPDATED", "updated@email.com")

print("\n── DELETE ──────────────────────────────────────────")
cli.run_delete(2)

print("\n── EXCEPTIONS ──────────────────────────────────────")
cli.run_get(999)
cli.run_create("", "TEST", "mauvais")

print("\n── ÉTAT FINAL ──────────────────────────────────────")
cli.run_list()
