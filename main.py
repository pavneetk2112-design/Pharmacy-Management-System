from pharmacy import Pharmacy

def main():
    app = Pharmacy()
    while True:
        print("\n" + "=" * 48)
        print("       PHARMACY MANAGEMENT SYSTEM")
        print("=" * 48)
        print("1. Add medicine")
        print("2. View all medicines")
        print("3. Search medicine")
        print("4. Update medicine")
        print("5. Delete medicine")
        print("6. Sell medicine / Generate bill")
        print("7. View sales report")
        print("8. View low-stock medicines")
        print("9. View expired / near-expiry medicines")
        print("0. Exit")
        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                app.add_medicine()
            elif choice == "2":
                app.view_medicines()
            elif choice == "3":
                app.search_medicine()
            elif choice == "4":
                app.update_medicine()
            elif choice == "5":
                app.delete_medicine()
            elif choice == "6":
                app.sell_medicine()
            elif choice == "7":
                app.sales_report()
            elif choice == "8":
                app.low_stock_report()
            elif choice == "9":
                app.expiry_report()
            elif choice == "0":
                print("Thank you for using the Pharmacy Management System.")
                break
            else:
                print("Invalid choice. Please select from the menu.")
        except (ValueError, OSError) as exc:
            print(f"Could not complete the operation: {exc}")

if __name__ == "__main__":
    main()
