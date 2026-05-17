# 🏛️ Employee Management — Clean Architecture (Robert C. Martin)

> Projet Python implémentant la **Clean Architecture** d'Uncle Bob (Robert C. Martin, 2012).  
> Quatre cercles concentriques stricts. Les dépendances pointent toujours vers le centre.

---

## 📋 Table des matières

- [Origine de l'architecture](#-origine-de-larchitecture)
- [La règle absolue](#-la-règle-absolue--the-dependency-rule)
- [Vocabulaire essentiel](#-vocabulaire-essentiel)
- [Les 4 cercles expliqués](#-les-4-cercles-expliqués)
- [Structure du projet](#-structure-du-projet)
- [Flux des données](#-flux-des-données)
- [Différence avec l'hexagonale](#-différence-avec-larchitecture-hexagonale)
- [Différence avec les couches](#-différence-avec-larchitecture-en-couches)
- [Prérequis et installation](#-prérequis-et-installation)
- [Utilisation](#-utilisation)
- [Résultat attendu](#-résultat-attendu)
- [Principes SOLID appliqués](#-principes-solid-appliqués)
- [Remplacer SQLite par PostgreSQL](#-remplacer-sqlite-par-postgresql)
- [Remplacer CLI par REST API](#-remplacer-cli-par-une-api-rest)
- [Améliorations possibles](#-améliorations-possibles)

---

## 🎯 Origine de l'architecture

En **2012**, Robert C. Martin (surnommé **"Uncle Bob"**) publie la Clean Architecture après avoir observé que toutes les bonnes architectures partagent une même idée fondamentale :

> **Séparer ce qui change souvent de ce qui ne change jamais.**

Les règles métier d'une entreprise changent rarement. Les frameworks, les bases de données, les interfaces changent tout le temps. Donc le code métier ne doit jamais dépendre des détails techniques.

Uncle Bob synthétise plusieurs architectures existantes (Hexagonale d'Alistair Cockburn, Onion d'Jeffrey Palermo, DCI de James Coplien) en un modèle unifié : **4 cercles concentriques**.

> Le nom vient du dessin original d'Uncle Bob : quatre cercles concentriques de couleurs différentes, avec les Entities au centre et les Frameworks à l'extérieur.

---

## 📐 La règle absolue : The Dependency Rule

```
"Source code dependencies must point only inward,
toward higher-level policies."
— Robert C. Martin, Clean Architecture (2012)
```

Traduit : **les dépendances dans le code source ne peuvent pointer que vers l'intérieur**, vers les politiques de plus haut niveau.

```
Cercle 4 (Frameworks)      → peut dépendre de → Cercle 3
Cercle 3 (Adapters)        → peut dépendre de → Cercle 2
Cercle 2 (Use Cases)       → peut dépendre de → Cercle 1
Cercle 1 (Entities)        → ne dépend de RIEN

Jamais l'inverse.
```

---

## 📖 Vocabulaire essentiel

| Terme | Définition | Dans ce projet |
|---|---|---|
| **Entity** | Règle métier fondamentale de l'entreprise | `Employee` |
| **Interactor** | Nom exact d'Uncle Bob pour le use case concret | `EmployeeInteractor` |
| **Input Boundary** | Frontière entre cercle 3 et cercle 2 (contrat entrant) | `IEmployeeInputBoundary` |
| **Output Boundary** | Frontière entre cercle 2 et cercle 3 (contrat sortant) | `IEmployeeOutputBoundary` |
| **Request Model** | Données entrantes vers le use case (= RequestDTO) | `EmployeeRequestModel` |
| **Response Model** | Données sortantes du use case (= ResponseDTO) | `EmployeeResponseModel` |
| **Controller** | Reçoit les commandes et construit le request model | `EmployeeController` |
| **Presenter** | Reçoit le response model et formate l'affichage | `EmployeePresenter` |
| **Gateway** | Abstraction de persistance (= port sortant) | `IEmployeeGateway` |
| **Driver** | Composant qui pilote le système depuis l'extérieur | `CLIDriver` |
| **Boundary** | Frontière entre deux cercles — interface ABC | tous les `I...Boundary` |

> **Pourquoi "Interactor" et pas "UseCase" ?**  
> Uncle Bob réserve "Use Case" au concept métier (le scénario).  
> "Interactor" désigne la classe concrète qui l'implémente — la distinction est volontaire.

> **Pourquoi "Request Model" et pas "DTO" ?**  
> "DTO" vient de Fowler (2002) et désigne un transport réseau.  
> "Request Model" désigne un contrat de frontière entre cercles — notion différente.

---

## 🔵 Les 4 cercles expliqués

```
┌─────────────────────────────────────────────────────┐
│  Cercle 4 — Frameworks & Drivers                    │
│  ┌───────────────────────────────────────────────┐  │
│  │  Cercle 3 — Interface Adapters                │  │
│  │  ┌─────────────────────────────────────────┐  │  │
│  │  │  Cercle 2 — Use Cases                   │  │  │
│  │  │  ┌───────────────────────────────────┐  │  │  │
│  │  │  │  Cercle 1 — Entities              │  │  │  │
│  │  │  │  Règles métier fondamentales      │  │  │  │
│  │  │  └───────────────────────────────────┘  │  │  │
│  │  └─────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
         ←←←←←← Dépendances ←←←←←←
```

### Cercle 1 — Entities

Les règles métier les plus fondamentales de l'entreprise. Elles existeraient même sans ordinateur — c'est le directeur RH qui les décide, pas le développeur.

```python
class Employee:
    def is_valid(self) -> bool:    # règle RH : prénom + nom obligatoires
    def full_name(self) -> str:    # règle présentation
    def has_email(self) -> bool:   # règle communication
```

**Ne change que si les règles fondamentales de l'entreprise changent.**  
**Zéro import externe. Zéro dépendance.**

---

### Cercle 2 — Use Cases

La logique applicative spécifique à cette application. Orchestre les entités pour accomplir des scénarios utilisateurs.

Contient : `Interactor`, `InputBoundary`, `OutputBoundary`, `RequestModel`, `ResponseModel`.

```python
class EmployeeInteractor(IEmployeeInputBoundary):
    def create_employee(self, request: EmployeeRequestModel) -> dict:
        request.validate()                          # format
        employee = Employee(...)                    # entité
        employee.is_valid()                         # règle métier
        saved = self._gateway.save(employee)        # persistance
        response = self._to_response_model(saved)   # response model
        return self._output_boundary.present_employee(response)  # presenter
```

**Ne change que si les besoins fonctionnels de l'application changent.**  
**Ne connaît pas SQLite, pas la CLI, pas FastAPI.**

---

### Cercle 3 — Interface Adapters

Les traducteurs entre le monde extérieur et les use cases. Trois composants distincts :

**Controller** — reçoit les commandes et construit le Request Model.  
**Presenter** — reçoit le Response Model et formate l'affichage.  
**Gateway** — abstraction de persistance utilisée par l'interactor.

```
Monde extérieur → Controller → InputBoundary → Interactor
                                                    ↓
Monde extérieur ← Presenter ← OutputBoundary ←────┘
```

---

### Cercle 4 — Frameworks & Drivers

Tous les détails techniques : SQLite, CLI, FastAPI. Ce cercle change souvent et ne doit jamais influencer les cercles intérieurs.

**SQLiteEmployeeRepo** — implémente `IEmployeeGateway`.  
**CLIDriver** — pilote le système depuis le terminal.

---

## 📁 Structure du projet

```
projet_clean_architecture/
│
├── app.py                                      → Assemblage des 4 cercles
│
├── .env                                        → Variables d'environnement
├── .env.example                                → Modèle
├── .gitignore
│
├── config/                                     → Configuration
│   ├── __init__.py
│   └── database_config.py
│
├── entities/                                   → CERCLE 1 — Métier pur
│   ├── __init__.py
│   └── employee.py                             → Règles métier fondamentales
│
├── use_cases/                                  → CERCLE 2 — Logique applicative
│   ├── __init__.py
│   ├── boundaries/
│   │   ├── __init__.py
│   │   ├── input_boundary.py                   → Contrat entrant (cercle 3 → cercle 2)
│   │   └── output_boundary.py                  → Contrat sortant (cercle 2 → cercle 3)
│   ├── request_models/
│   │   ├── __init__.py
│   │   └── employee_request_model.py           → Données entrantes + validation
│   ├── response_models/
│   │   ├── __init__.py
│   │   └── employee_response_model.py          → Données sortantes formatées
│   └── interactors/
│       ├── __init__.py
│       └── employee_interactor.py              → Implémentation du use case
│
├── interface_adapters/                         → CERCLE 3 — Traducteurs
│   ├── __init__.py
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── employee_controller.py              → Reçoit commandes → Request Model
│   ├── presenters/
│   │   ├── __init__.py
│   │   └── employee_presenter.py              → Response Model → affichage
│   └── gateways/
│       ├── __init__.py
│       └── employee_gateway.py                → Abstraction de persistance
│
├── frameworks_drivers/                         → CERCLE 4 — Détails techniques
│   ├── __init__.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py                       → Connexion SQLite
│   │   └── sqlite_employee_repo.py             → Implémente IEmployeeGateway
│   └── cli/
│       ├── __init__.py
│       └── cli_driver.py                       → Pilote le système depuis le terminal
│
└── exceptions/                                 → Exceptions transversales
    ├── __init__.py
    └── employee_exception.py
```

---

## 🔄 Flux des données

### CREATE — Créer un employé

```
Utilisateur (terminal)
        │ run_create("Bonevy", "BEBY", "bonevy@email.com")
        ▼
CLIDriver                               ← cercle 4 — pilote
        │ délègue au controller
        ▼
EmployeeController                      ← cercle 3 — reçoit
        │ construit EmployeeRequestModel
        ▼
IEmployeeInputBoundary.create_employee  ← frontière cercle 3 → cercle 2
        │
        ▼
EmployeeInteractor                      ← cercle 2 — orchestre
        │
        ├── request.validate()          ← validation format
        ├── Employee(...)               ← entité cercle 1 créée
        ├── employee.is_valid()         ← règle métier cercle 1
        ├── gateway.save(employee)      ← cercle 3 gateway
        └── _to_response_model(saved)  ← response model
                │
                ▼
        IEmployeeOutputBoundary.present_employee  ← frontière cercle 2 → cercle 3
                │
                ▼
        EmployeePresenter               ← cercle 3 — formate
                │ response.to_dict()
                ▼
        EmployeeController              ← reçoit le dict
                │ print(f"✅ Créé : {result}")
                ▼
        Utilisateur voit le résultat
```

---

## ⚖️ Différence avec l'architecture hexagonale

| | Hexagonale | Clean Architecture |
|---|---|---|
| **Modèle** | 2 niveaux (domaine + extérieur) | 4 cercles stricts |
| **Use Case** | `EmployeeUseCase` — retourne un dict | `EmployeeInteractor` — appelle le presenter |
| **Résultat** | Use case RETOURNE la réponse | Interactor APPELLE l'output boundary |
| **Port entrant** | `IEmployeeUseCase` dans `domain/ports/inbound/` | `IEmployeeInputBoundary` dans `use_cases/boundaries/` |
| **Port sortant** | `IEmployeeRepository` dans `domain/ports/outbound/` | `IEmployeeGateway` dans `interface_adapters/gateways/` |
| **Adapter inbound** | `CLIAdapter` fait TOUT (reçoit + affiche) | `Controller` reçoit / `Presenter` affiche |
| **Mapper** | Classe séparée `EmployeeMapper` | Méthode privée `_from_row()` dans le repo |
| **DTO** | `EmployeeRequestDTO` / `EmployeeResponseDTO` | `EmployeeRequestModel` / `EmployeeResponseModel` |

---

## ⚖️ Différence avec l'architecture en couches

| | En couches | Clean Architecture |
|---|---|---|
| **Logique métier** | Dans `models/` (passive) | Dans `entities/` (active — méthodes métier) |
| **Service** | `EmployeeService` (classe normale) | `EmployeeInteractor` (implémente un boundary) |
| **Interfaces** | Dans `interfaces/` séparées | Boundaries entre chaque cercle |
| **Repository** | `EmployeeRepository` | `SQLiteEmployeeRepo` (cercle 4) |
| **Présentation** | Dans le service ou app.py | `EmployeePresenter` dédié (cercle 3) |
| **Testabilité** | Moyenne | Maximale — chaque cercle testable seul |

---

## 🚀 Prérequis et installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/votre-username/projet_clean_architecture.git
cd projet_clean_architecture
```

### 2. Créer un environnement virtuel

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install python-dotenv
```

### 4. Configurer `.env`

```bash
cp .env.example .env
```

Contenu du fichier `.env` :

```env
DB_PATH=clean.db
DB_TIMEOUT=30
```

### 5. Lancer le projet

```bash
python app.py
```

---

## 🖥️ Utilisation

```python
# app.py — assemblage des 4 cercles par injection de dépendances

from frameworks_drivers.database.connection            import Database
from frameworks_drivers.database.sqlite_employee_repo  import SQLiteEmployeeRepo
from frameworks_drivers.cli.cli_driver                 import CLIDriver
from interface_adapters.controllers.employee_controller import EmployeeController
from interface_adapters.presenters.employee_presenter   import EmployeePresenter
from use_cases.interactors.employee_interactor          import EmployeeInteractor

# Cercle 4 — Infrastructure
db        = Database()
repo      = SQLiteEmployeeRepo(db)

# Cercle 3 — Presenter
presenter = EmployeePresenter()

# Cercle 2 — Interactor
interactor = EmployeeInteractor(gateway=repo, output_boundary=presenter)

# Cercle 3 — Controller
controller = EmployeeController(input_boundary=interactor)

# Cercle 4 — Driver
cli = CLIDriver(controller=controller)

# Utilisation
cli.run_create("Bonevy", "BEBY", "bonevy@email.com")
cli.run_get(1)
cli.run_list()
cli.run_update(1, "Bonevy", "UPDATED", "new@email.com")
cli.run_delete(1)
```

---

## ✅ Résultat attendu

```
=======================================================
  CLEAN ARCHITECTURE — 4 cercles concentriques
=======================================================

── CREATE ──────────────────────────────────────────
✅ Créé : {'id': 1, 'first_name': 'Bonevy', 'full_name': 'Bonevy BEBY', ...}
✅ Créé : {'id': 2, 'first_name': 'Alice',  'full_name': 'Alice SMITH',  ...}
✅ Créé : {'id': 3, 'first_name': 'Bob',    'full_name': 'Bob JONES',    ...}

── READ ONE ────────────────────────────────────────
🔍 Trouvé : {'id': 1, 'full_name': 'Bonevy BEBY', ...}

── READ ALL ────────────────────────────────────────
📋 {'id': 1, 'full_name': 'Bonevy BEBY', ...}
📋 {'id': 2, 'full_name': 'Alice SMITH', ...}
📋 {'id': 3, 'full_name': 'Bob JONES',   ...}

── UPDATE ──────────────────────────────────────────
✏️  Mis à jour : {'id': 1, 'full_name': 'Bonevy UPDATED', ...}

── DELETE ──────────────────────────────────────────
🗑️  Employé id=2 supprimé avec succès

── EXCEPTIONS ──────────────────────────────────────
❌ Employé avec l'id '999' introuvable
❌ Erreur de validation : Le prénom est obligatoire

── ÉTAT FINAL ──────────────────────────────────────
📋 {'id': 1, 'full_name': 'Bonevy UPDATED', ...}
📋 {'id': 3, 'full_name': 'Bob JONES',      ...}
```

---

## 🧱 Principes SOLID appliqués

| Principe | Application dans ce projet |
|---|---|
| **S** — Single Responsibility | `Controller` reçoit, `Presenter` affiche, `Interactor` orchestre — rôles stricts |
| **O** — Open/Closed | Nouveau presenter HTML = nouveau fichier, interactor inchangé |
| **L** — Liskov Substitution | `SQLiteEmployeeRepo` remplace `IEmployeeGateway` sans casser l'interactor |
| **I** — Interface Segregation | `IEmployeeInputBoundary` et `IEmployeeOutputBoundary` sont des contrats séparés et précis |
| **D** — Dependency Inversion | `EmployeeInteractor` dépend de `IEmployeeGateway` (abstraction), jamais de `SQLiteEmployeeRepo` (concret) |

---

## 🔄 Remplacer SQLite par PostgreSQL

Un seul fichier change dans le cercle 4 :

```python
# Créer PostgreSQLEmployeeRepo qui implémente IEmployeeGateway
class PostgreSQLEmployeeRepo(IEmployeeGateway):
    def save(self, employee): ...
    def find_by_id(self, id): ...
    def find_all(self): ...
    def update(self, employee): ...
    def delete(self, id): ...

# app.py — UNE SEULE LIGNE change
repo = PostgreSQLEmployeeRepo(pg_connection)  # ← ici
# Tout le reste est inchangé
```

Les 3 autres cercles — Entities, Use Cases, Interface Adapters — **ne changent pas**.

---

## 🌐 Remplacer CLI par une API REST

On crée un nouveau Driver et un nouveau Controller dans le cercle 4 et 3 :

```python
# frameworks_drivers/api/fastapi_driver.py
class FastAPIDriver:
    def __init__(self, controller: EmployeeController):
        self._controller = controller
        self.app = FastAPI()
        self._register_routes()

    def _register_routes(self):
        @self.app.post("/employees")
        def create(request: EmployeeRequest):
            return self._controller.create(
                request.first_name, request.last_name, request.email)

# app.py — deux lignes changent
api = FastAPIDriver(controller=controller)
uvicorn.run(api.app, host="0.0.0.0", port=8000)
```

L'Interactor, les Entities, le Presenter, le Gateway — **rien ne change**.

---

## 🚀 Améliorations possibles

- [ ] Ajouter un `FastAPIDriver` avec **FastAPI**
- [ ] Créer un `HTMLPresenter` pour l'affichage web
- [ ] Remplacer SQLite par **PostgreSQL**
- [ ] Ajouter des **tests unitaires** avec `pytest`
- [ ] Tester chaque cercle **indépendamment** avec des mocks
- [ ] Ajouter un système de **logging**
- [ ] Implémenter la **pagination** dans `get_all_employees()`
- [ ] Ajouter **Docker** pour la conteneurisation
- [ ] Mettre en place une **CI/CD** avec GitHub Actions
- [ ] Passer au **CQRS** comme prochaine architecture

---

## 👤 Professeur

**Bonevy BEBY**  
📧 bonevybeby@gmail.com  
🔗 [GitHub](https://github.com/zoulou421)  
🔗 [LinkedIn](https://linkedin.com/in/bonevybeby)

---

## 📄 Licence

Ce projet est sous licence **MIT**.

---

> 💡 **Note** : Ce projet a été réalisé dans le cadre de travaux pratiques à **SWISS UMEF University**.  
> Il illustre la **Clean Architecture** de Robert C. Martin en Python,  
> après maîtrise de l'**architecture en couches** et de l'**architecture hexagonale**.  
>  
> Progression complète :  
> ✅ Architecture en couches → ✅ Hexagonale (Ports & Adapters) → ✅ Clean Architecture
