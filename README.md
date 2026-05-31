# OOP Project - SQLAlchemy Architecture Analysis

This repository contains our final project for the Object-Oriented Programming course. We analyzed the design patterns of the SQLAlchemy library and built a custom extension for it.

## Group Details
- **Course:** Object-Oriented Programming (CS)
- **Submitted To:** Sir Akmal
- **Group Members:** Iqra Perveen (f25bdats1m02081)
                     Afsheen Muavia (f25bdats1m02048)

---

## Project Structure
* **/src/Extension.py**: Our Python script containing the `AutoAuditedColumn` and `TablePrinter` classes.
* **/report/OOP_Project_Report.pdf**: Our final 15-page project report document (PDF).
* **/slides/SQLAlchemy_Slides.pptx**: Presentation slides for the project defense.
* **Class_Hierarchy_Diagram.drawio**: The UML class diagram showing inheritance and aggregation.

---

## Key Features Implemented
1. **TablePrinter (Abstraction):** A class that handles formatting and printing database tables clearly so the main code doesn't have to deal with messy print loops.
2. **AutoAuditedColumn (Encapsulation & Inheritance):** Extends SQLAlchemy's basic Column class using constructor inheritance (`__init__`) to automatically handle tracking and data security fields.
3. **OOP Concepts:** The project demonstrates core principles like inheritance, method overriding, and polymorphism by extending a real-world library.

## How to Run
Run the Python script directly from your terminal:
```bash
python src/Extension.py