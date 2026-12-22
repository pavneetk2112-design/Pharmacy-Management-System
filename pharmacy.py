import csv
from datetime import datetime, date, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
MEDICINES_FILE = DATA_DIR / "medicines.csv"
SALES_FILE = DATA_DIR / "sales.csv"

MEDICINE_FIELDS = [
    "medicine_id", "name", "category", "manufacturer",
    "price", "quantity", "expiry_date"
]
SALE_FIELDS = [
    "sale_id", "sale_date", "medicine_id", "medicine_name",
    "quantity", "unit_price", "total"
]

def read_rows(path):
    with path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def write_rows(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

class Pharmacy:
    def __init__(self):
        DATA_DIR.mkdir(exist_ok=True)
        if not MEDICINES_FILE.exists():
            write_rows(MEDICINES_FILE, MEDICINE_FIELDS, [])
        if not SALES_FILE.exists():
            write_rows(SALES_FILE, SALE_FIELDS, [])

    def medicines(self):
        return read_rows(MEDICINES_FILE)

    def save_medicines(self, rows):
        write_rows(MEDICINES_FILE, MEDICINE_FIELDS, rows)

    def _find(self, medicine_id, rows=None):
        rows = self.medicines() if rows is None else rows
        return next((m for m in rows if m["medicine_id"].lower() == medicine_id.lower()), None)

    @staticmethod
    def _valid_date(value):
        return datetime.strptime(value, "%Y-%m-%d").date()

    def add_medicine(self):
        rows = self.medicines()
        medicine_id = input("Medicine ID: ").strip()
        if not medicine_id or self._find(medicine_id, rows):
            print("ID is empty or already exists.")
            return
        name = input("Medicine name: ").strip()
        category = input("Category: ").strip()
        manufacturer = input("Manufacturer: ").strip()
        price = float(input("Price per unit: "))
        quantity = int(input("Opening quantity: "))
        expiry = input("Expiry date (YYYY-MM-DD): ").strip()
        self._valid_date(expiry)
        if not name or price < 0 or quantity < 0:
            print("Enter a name and non-negative price/quantity.")
            return
        rows.append({
            "medicine_id": medicine_id, "name": name, "category": category,
            "manufacturer": manufacturer, "price": f"{price:.2f}",
            "quantity": str(quantity), "expiry_date": expiry
        })
        self.save_medicines(rows)
        print("Medicine added successfully.")

    def view_medicines(self, rows=None):
        rows = self.medicines() if rows is None else rows
        if not rows:
            print("No medicine records found.")
            return
        print("\n{:<10} {:<22} {:<15} {:>9} {:>8} {:<12}".format(
            "ID", "NAME", "CATEGORY", "PRICE", "STOCK", "EXPIRY"))
        print("-" * 82)
        for m in rows:
            print("{:<10} {:<22} {:<15} {:>9} {:>8} {:<12}".format(
                m["medicine_id"], m["name"][:21], m["category"][:14],
                m["price"], m["quantity"], m["expiry_date"]))

    def search_medicine(self):
        term = input("Enter medicine name or ID: ").strip().lower()
        matches = [m for m in self.medicines()
                   if term in m["name"].lower() or term in m["medicine_id"].lower()]
        self.view_medicines(matches)

    def update_medicine(self):
        rows = self.medicines()
        medicine_id = input("Medicine ID to update: ").strip()
        medicine = self._find(medicine_id, rows)
        if not medicine:
            print("Medicine not found.")
            return
        print("Press Enter to keep the existing value.")
        for field, label in [
            ("name", "Name"), ("category", "Category"),
            ("manufacturer", "Manufacturer"), ("price", "Price"),
            ("quantity", "Quantity"), ("expiry_date", "Expiry date (YYYY-MM-DD)")
        ]:
            value = input(f"{label} [{medicine[field]}]: ").strip()
            if not value:
                continue
            if field == "price":
                if float(value) < 0: raise ValueError("Price cannot be negative.")
                value = f"{float(value):.2f}"
            elif field == "quantity":
                if int(value) < 0: raise ValueError("Quantity cannot be negative.")
                value = str(int(value))
            elif field == "expiry_date":
                self._valid_date(value)
            medicine[field] = value
        self.save_medicines(rows)
        print("Medicine updated successfully.")

    def delete_medicine(self):
        rows = self.medicines()
        medicine_id = input("Medicine ID to delete: ").strip()
        medicine = self._find(medicine_id, rows)
        if not medicine:
            print("Medicine not found.")
            return
        confirm = input(f"Delete {medicine['name']}? (y/n): ").strip().lower()
        if confirm == "y":
            rows.remove(medicine)
            self.save_medicines(rows)
            print("Medicine deleted.")

    def sell_medicine(self):
        rows = self.medicines()
        medicine_id = input("Medicine ID to sell: ").strip()
        medicine = self._find(medicine_id, rows)
        if not medicine:
            print("Medicine not found.")
            return
        if self._valid_date(medicine["expiry_date"]) < date.today():
            print("This medicine is expired and cannot be sold.")
            return
        quantity = int(input("Quantity to sell: "))
        available = int(medicine["quantity"])
        if quantity <= 0 or quantity > available:
            print(f"Enter a quantity between 1 and {available}.")
            return
        unit_price = float(medicine["price"])
        total = quantity * unit_price
        medicine["quantity"] = str(available - quantity)
        self.save_medicines(rows)

        sales = read_rows(SALES_FILE)
        sale_id = f"S{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        sales.append({
            "sale_id": sale_id, "sale_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "medicine_id": medicine["medicine_id"], "medicine_name": medicine["name"],
            "quantity": str(quantity), "unit_price": f"{unit_price:.2f}",
            "total": f"{total:.2f}"
        })
        write_rows(SALES_FILE, SALE_FIELDS, sales)
        print("\n" + "=" * 34)
        print("              PHARMACY BILL")
        print("=" * 34)
        print(f"Bill ID : {sale_id}")
        print(f"Medicine: {medicine['name']}")
        print(f"Quantity: {quantity}")
        print(f"Rate    : Rs. {unit_price:.2f}")
        print(f"TOTAL   : Rs. {total:.2f}")
        print("=" * 34)

    def sales_report(self):
        sales = read_rows(SALES_FILE)
        if not sales:
            print("No sales recorded yet.")
            return
        total_revenue = sum(float(s["total"]) for s in sales)
        total_units = sum(int(s["quantity"]) for s in sales)
        print(f"\nTotal transactions: {len(sales)}")
        print(f"Units sold: {total_units}")
        print(f"Total revenue: Rs. {total_revenue:.2f}")
        print("\nRecent sales:")
        for sale in sales[-10:]:
            print(f"{sale['sale_date']} | {sale['medicine_name']} | "
                  f"{sale['quantity']} units | Rs. {sale['total']}")

    def low_stock_report(self):
        threshold = int(input("Low-stock threshold (default 10): ") or "10")
        matches = [m for m in self.medicines() if int(m["quantity"]) <= threshold]
        self.view_medicines(matches)

    def expiry_report(self):
        today = date.today()
        cutoff = today + timedelta(days=30)
        expired, soon = [], []
        for m in self.medicines():
            expiry = self._valid_date(m["expiry_date"])
            if expiry < today:
                expired.append(m)
            elif expiry <= cutoff:
                soon.append(m)
        print("\nEXPIRED MEDICINES")
        self.view_medicines(expired)
        print("\nEXPIRING WITHIN 30 DAYS")
        self.view_medicines(soon)
