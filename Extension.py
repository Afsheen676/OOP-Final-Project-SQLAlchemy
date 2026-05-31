import datetime
from sqlalchemy import Table, MetaData, Integer, String
from sqlalchemy.sql.schema import Column
# 1. THE CUSTOM EXTENSION for SQLAlchemy's Column
class AutoAuditedColumn(Column):
# A custom subclass of SQLAlchemy's Column that automatically flags important security, timestamp, or data-science auditing properties.
    def __init__(self, name, type_, is_sensitive=False, *args, **kwargs):
# Store a custom attribute specific to our new extension
        self.is_sensitive = is_sensitive
# Correctly call the parent constructor using super()
        super().__init__(name, type_, *args, **kwargs)
# 2. THE PRINTER UTILITY for VISUALIZATION
class TablePrinter:
# Encapsulates the presentation logic to inspect our custom columns.
    def __init__(self, table: Table):
        self.table = table

    def print_structure(self):
        border = "=" * 65
        print(border)
        print(f"  SQLALCHEMY ARCHITECTURE REPORT: '{self.table.name.upper()}'")
        print(border)
        print(f"{'COLUMN NAME':<15} | {'DATA TYPE':<15} | {'IS SENSITIVE? (Extension)':<25}")
        print("-" * 65)
        
        for col in self.table.columns:
            # Check if the column is our custom extended subclass
            sensitive_status = "YES (Encrypt This)" if getattr(col, 'is_sensitive', False) else "NO"
            print(f"{col.name:<15} | {str(col.type):<15} | {sensitive_status:<25}")
        print(border + "\n")
# 3. THE DEMO EXECUTION for SHOWCASING THE EXTENSION
if __name__ == "__main__":
    metadata = MetaData()

    # We build a table using our custom extended 'AutoAuditedColumn'
    user_profiles = Table('user_profiles', metadata,
        AutoAuditedColumn('user_id', Integer, primary_key=True),
        AutoAuditedColumn('username', String(50)),
        # Setting our custom parameter on these columns!
        AutoAuditedColumn('password_hash', String(128), is_sensitive=True),
        AutoAuditedColumn('credit_card_no', String(16), is_sensitive=True)
    )

    # Run the visualization tool
    printer = TablePrinter(user_profiles)
    printer.print_structure()