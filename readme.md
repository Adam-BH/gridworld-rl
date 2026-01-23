# Gestion Pharma - Pharmacy Management System

A Java-based pharmacy management application built with JavaFX and MySQL. Provides complete inventory, sales, supplier, and reporting functionality.

## Technology Stack

| Component     | Technology | Version   |
| ------------- | ---------- | --------- |
| GUI Framework | JavaFX     | 21.0.9    |
| Database      | MySQL      | 9.5.0     |
| Build Tool    | Maven      | Latest    |
| Java Version  | Java SE    | 21        |
| UI Layout     | FXML       | XML-based |

## Project Structure

```
gestion-pharma/
├── src/application/
│   ├── Main.java
│   ├── views/
│   │   ├── LoginController.java
│   │   ├── AdminController.java
│   │   ├── StockController.java
│   │   ├── VenteController.java
│   │   ├── FournisseursController.java
│   │   └── HistoriqueController.java
│   ├── modeles/
│   │   ├── Produit.java
│   │   ├── Client.java
│   │   ├── Employe.java
│   │   ├── Fournisseur.java
│   │   ├── CommandeFournisseur.java
│   │   ├── Vente.java
│   │   ├── Stock.java
│   │   ├── LigneVente.java
│   │   ├── LigneCommandeFournisseur.java
│   │   ├── StatutCommande.java
│   │   └── AlerteStock.java
│   ├── dao/
│   │   ├── ProduitDAO.java
│   │   ├── ClientDAO.java
│   │   ├── EmployeeDAO.java
│   │   ├── FournisseurDAO.java
│   │   ├── StockDAO.java
│   │   ├── VenteDAO.java
│   │   ├── CommandeFournisseurDAO.java
│   │   └── LigneCommandeFournisseurDAO.java
│   ├── services/
│   │   ├── AuthService.java
│   │   ├── DataService.java
│   │   ├── SecurityUtils.java
│   │   ├── StockMoniteur.java
│   │   └── reports/
│   │       ├── ChiffreAffaires.java
│   │       ├── EtatStock.java
│   │       └── PerformanceFournissuers.java
│   ├── exceptions/
│   │   ├── AccesRefuseException.java
│   │   ├── CommandeInvalideException.java
│   │   └── StockInsuffisantException.java
│   ├── resources/
│   │   └── DatabaseConnection.java
│   └── database/
│       └── console.sql
└── pom.xml
```

## Features

### Authentication

- Login system with password hashing
- Role-based access control (Admin, Employee)

### Stock Management

- Real-time inventory tracking
- Low-stock alerts
- Stock validation to prevent overselling

### Sales

- Sales transactions with line items
- Customer tracking
- Sales history

### Supplier Management

- Supplier information and contact details
- Purchase orders with status tracking (CREATED, MODIFIED, CANCELED, RECEIVED)
- Automatic stock updates when orders are received

### Reporting

- Revenue analysis
- Stock status reports
- Supplier performance metrics

### Concurrency Control

- Semaphore-based mutex for thread-safe transactions
- FCFS fair access policy

## Requirements

- Java 21 or higher
- MySQL Server
- Maven

## Installation

1. Configure database connection in `src/application/resources/DatabaseConnection.java`
2. Create database schema from `src/application/database/console.sql`
3. Build: `mvn clean install`
4. Run: `mvn javafx:run`

## Architecture

The application follows MVC architecture with three distinct layers:

- Presentation Layer: JavaFX UI Controllers and FXML layouts
- Business Logic Layer: Services (AuthService, DataService, etc.)
- Data Access Layer: DAOs for all entities
- Database Layer: MySQL

## Database Tables

- employe - Staff members
- client - Customer information
- produit - Medicine/product catalog
- stock - Current inventory levels
- fournisseur - Supplier information
- commande_fournisseur - Purchase orders
- vente - Sales transactions
- ligne_vente - Sales line items
- ligne_commande_fournisseur - Order line items
### Class diagram
```mermaid
classDiagram
direction LR

%% =========================
%% USERS & AUTHENTICATION
%% =========================
class Employe {
  int id
  String nom
  String prenom
  String username
  String password
  Role role
}

class Role {
  <<enumeration>>
  ADMIN
  EMPLOYE
}

Employe --> Role

%% =========================
%% PRODUCTS & STOCK
%% =========================
class Produit {
  int id
  String nom
  double prixVente
  int seuilMinimal
}

class Stock {
  int quantiteDisponible
}

class AlerteStock {
  int id
  Date date
  String message
  String etat
}

Produit "1" --> "1" Stock
Stock "1" --> "0..*" AlerteStock

%% =========================
%% SUPPLIERS & SUPPLIER ORDERS
%% =========================
class Fournisseur {
  int id
  String nom
  String telephone
  String email
  String adresse
}

class CommandeFournisseur {
  int id
  Date date
  StatutCommande statut
}

class LigneCommandeFournisseur {
  int id
  int quantite
  double prixAchat
}

class StatutCommande {
  <<enumeration>>
  CREATED
  MODIFIED
  CANCELED
  RECEIVED
}

Fournisseur "1" --> "0..*" CommandeFournisseur
CommandeFournisseur --> StatutCommande
CommandeFournisseur "1" --> "1..*" LigneCommandeFournisseur
Produit "1" --> "0..*" LigneCommandeFournisseur

%% =========================
%% CLIENTS & SALES
%% =========================
class Client {
  int id
  String nom
  String telephone
}

class Vente {
  int id
  Date date
  double total
}

class LigneVente {
  int id
  int quantite
  double prixUnitaire
}

Client "1" --> "0..*" Vente
Employe "1" --> "0..*" Vente
Vente "1" --> "1..*" LigneVente
Produit "1" --> "0..*" LigneVente
```

## Security

- Password hashing via SecurityUtils
- Prepared statements in all DAOs to prevent SQL injection
- Role-based access control
- Custom exception handling for error management

## Exception Handling

- AccesRefuseException - Invalid login credentials
- CommandeInvalideException - Invalid order operations
- StockInsuffisantException - Insufficient stock for sale
