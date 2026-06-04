# SQLAlchemy Analysis & OOP Architecture

> An In-Depth Review of Professional OOP Design Patterns and Real-World Metadata & Column Inheritance

**Authors:** Iqra Perveen (f25bdats1m02081) · Afsheen Muavia (f25bdats1m02048)

---

## Table of Contents

1. [Library Overview](#library-overview)
2. [Class Hierarchy Diagram](#class-hierarchy-diagram)
3. [OOP Principle Analysis](#oop-principle-analysis)
4. [Design Decision Critique](#design-decision-critique)
5. [Comparison with Django ORM](#comparison-with-django-orm)
6. [Custom Extension](#custom-extension)

---

## Library Overview

### What is SQLAlchemy?

SQLAlchemy is Python's leading SQL Toolkit and Object-Relational Mapper (ORM), providing unified relational structural components for enterprise database persistence.

| Feature | Description |
|---|---|
| **Schema Management** | Abstracts raw SQL syntax into native, modular Python components |
| **Dialect Abstraction** | Writes pure Python queries compiled into native SQL (PostgreSQL, MySQL, SQLite, Oracle) |
| **Performance** | Standardized, high-performance execution architecture for complex pipelines |
| **ACID Compliance** | Translates object operations into optimized ACID-compliant relational transactions |

### Installation

```bash
pip install sqlalchemy
```

### Enterprise Adoption

SQLAlchemy is the go-to backend database toolkit for high-traffic, data-intensive companies:

- **Reddit** — Powering dynamic community and post-tracking data relationships
- **Dropbox** — Managing massive distributed metadata storage
- **Netflix & Yelp** — Driving real-time recommendations and robust analytics pipelines

---

## Class Hierarchy Diagram

### Relational Structural Analysis

| Relationship | Notation | Implementation in Code |
|---|---|---|
| Inheritance | Hollow Triangle | `class AutoAuditedColumn(Column)` |
| Aggregation | Hollow Diamond | Table containing a list of Column objects |
| Association | Plain Line | MetaData tracking Table registration |

### Detailed Component Breakdown

- **SQLBase** — Acts as the "Abstract Interface" hiding implementation details
- **TypeEngine** — The parent class for all data types (Integer, String, Boolean)
- **MetaData** — A central registry tracking the lifecycle of all tables

---

## OOP Principle Analysis

### 1. Abstraction

Explains how the system hides complex rendering and database details behind simple interfaces.

- **System Abstraction:** SQLAlchemy abstracts database schema generation (`Table`, `Integer`, `String`) away from raw SQL statements.
- **Interface Abstraction:** `TablePrinter` exposes a simple public interface method `print_structure()`.
- **Hiding Details:** The client does not need to know how formatting borders, text alignment, or padding are computed internally.

```python
# Abstraction: Client only calls printer.print_structure()
# Hides detailed border calculations, loops, and string padding
printer = TablePrinter(user_profiles)
printer.print_structure()
```

---

### 2. Encapsulation

Demonstrates how classes bundle states and operations securely.

- **State & Behavior Packaging:** `AutoAuditedColumn` encapsulates audit data state (`self.is_sensitive`) inside its object boundary.
- **Separation of Concerns:** `TablePrinter` encapsulates all printing and formatting algorithms internally, preventing layout commands from cluttering `Table` or `Column` classes.

```python
# Encapsulation: Bundling is_sensitive state and constructor logic
class AutoAuditedColumn(Column):
    def __init__(self, name, type_, is_sensitive=False, *args, **kwargs):
        self.is_sensitive = is_sensitive  # Encapsulate state property
        super().__init__(name, type_, *args, **kwargs)
```

> *"Encapsulation is about bundling state and behavior together. In our code, `AutoAuditedColumn` encapsulates the `is_sensitive` parameter inside its class wrapper. Furthermore, `TablePrinter` encapsulates all formatting and presentation logic. This isolates database representations from visual logging behaviors, keeping our software architecture clean and cohesive."*

---

### 3. Inheritance

Demonstrates generalization and constructor reuse directly from code.

- **Class Generalization:** `AutoAuditedColumn` inherits structural mapping features and parent properties from the base `Column` class.
- **Super Constructor Delegation:** Uses `super().__init__(name, type_, *args, **kwargs)` to delegate core attribute configuration to the parent class.

```python
# Inheritance: AutoAuditedColumn inherits directly from Column class
class AutoAuditedColumn(Column):
    def __init__(self, name, type_, is_sensitive=False, *args, **kwargs):
        self.is_sensitive = is_sensitive
        # Correctly call the parent constructor using super()
        super().__init__(name, type_, *args, **kwargs)
```

> *"Inheritance allows us to extend existing classes without rewriting core behaviors. Our custom class `AutoAuditedColumn` inherits directly from SQLAlchemy's base `Column` class. By calling `super().__init__()`, we reuse the parent's robust column setup logic while cleanly adding our custom `is_sensitive` parameter."*

---

### 4. Polymorphism

Demonstrates dynamic constructor overriding and runtime attribute queries.

- **Constructor Overriding:** `AutoAuditedColumn` overrides the parent `Column.__init__` constructor signature to accept custom security parameters.
- **Dynamic Attribute Inspection:** `TablePrinter` queries database columns dynamically at runtime using `getattr(col, 'is_sensitive', False)`.
- **Duck Typing Resolution:** Prevents crashes and dynamically handles both standard `Column` and `AutoAuditedColumn` types.

```python
# Polymorphism: Dynamic attribute lookup handles different column types safely
for col in self.table.columns:
    # If the column does not have 'is_sensitive' attribute, defaults to False
    sensitive_status = "YES (Encrypt This)" if getattr(col, 'is_sensitive', False) else "NO"
    print(f"{col.name:<15} | {str(col.type):<15} | {sensitive_status:<25}")
```

> *"Polymorphism is beautifully demonstrated in our `TablePrinter`. When rendering columns, we iterate over all columns dynamically using the `getattr` statement. If a column is a standard `Column`, it defaults to NO. If it is an `AutoAuditedColumn`, it correctly resolves to YES. This dynamic dispatch allows our table printer to handle diverse column types polymorphically without crashing."*

---

## Design Decision Critique

**Focus:** Why SQLAlchemy utilizes Fowler's **Data Mapper** pattern instead of **Active Record**.

| Trade-off | Description |
|---|---|
| **Decoupling (Benefit)** | Keeps business models completely isolated from database operations; models are pure Python data structures |
| **Complexity (Cost)** | High learning curve — unlike `model.save()`, you must explicitly pass entities to a `Session` (e.g., `session.add(model)`) |
| **Alternative Scenario** | For small scripts or rapid prototypes, an Active Record library like **Peewee** is preferred due to lower setup overhead |

> *"The main architectural trade-off in SQLAlchemy is its Data Mapper design. This keeps database schemas and business logic separate, but it requires more boilerplate and introduces a steeper learning curve compared to Active Record models."*

---

## Comparison with Django ORM

| Dimension | SQLAlchemy | Django ORM |
|---|---|---|
| **Design Pattern** | Data Mapper (complete separation of models and connections) | Active Record (models carry active database states) |
| **Transaction Boundaries** | Scoped and controlled explicitly via a `Session` object | Implicitly bound to the active request/response thread |
| **Best Suited For** | Complex databases, microservices, custom mapping requirements | Rapid prototyping and standard CRUD-heavy applications |

> *"Comparing SQLAlchemy to Django's ORM highlights these differences. While Django is excellent for rapid web development, SQLAlchemy's explicit session boundaries offer much more control for complex background tasks."*

---

## Custom Extension

### Execution & Custom Implementation

The entry point initializes metadata, sets up `user_profiles` using the custom `AutoAuditedColumn` class, marks `password_hash` and `credit_card_no` columns as sensitive, and passes the schema to `TablePrinter` for visualization output.

**Key sensitive columns flagged:**
- `password_hash` → `is_sensitive=True`
- `credit_card_no` → `is_sensitive=True`

---

## Conclusion

- SQLAlchemy uses robust OOP principles to bridge the **Object-Relational Impedance Mismatch**.
- The **Data Mapper** pattern offers maximum flexibility for complex database models.
- Custom mixins and column extensions demonstrate how easily developers can extend the library's lifecycle.

> *"SQLAlchemy's Object-Oriented design is exceptionally modular, allowing developers to extend core components with custom auditing classes."*

---

## References

1. Martin Fowler (2002) — *Patterns of Enterprise Application Architecture*
2. Official SQLAlchemy Documentation — Mapping Trees and Core Engines
