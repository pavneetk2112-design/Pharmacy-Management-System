# Pharmacy Management System

A menu-driven Pharmacy Management System built with **Python** and **CSV files**. It is a learning/demo project that demonstrates file handling, functions, classes, validation, and basic inventory workflows.

## Features
- Add, view, search, update, and delete medicine records
- Track medicine prices, stock quantities, and expiry dates
- Generate a simple bill when recording a sale
- Automatically reduce inventory after a sale
- View sales summaries and recent transactions
- Identify low-stock, expired, and medicines expiring within 30 days
- Store records locally in CSV files (no database server required)

## Requirements
- Python 3.8 or later
- No third-party packages required

## Run the project
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## Project structure
```text
Pharmacy_Management_System/
├── main.py
├── pharmacy.py
├── README.md
├── requirements.txt
└── data/
    ├── medicines.csv
    └── sales.csv
```

## CSV data
`medicines.csv` stores medicine ID, name, category, manufacturer, price, quantity, and expiry date. `sales.csv` stores each recorded sale and its total.

The application creates the CSV files if they do not exist. Sample medicine rows are included for demonstration; replace them with fictional test data as needed.

## Important note
This is an educational project, not production pharmacy software. It does not provide clinical advice, verify prescriptions, calculate taxes, or meet regulatory requirements. Use fictional sample data only. A real pharmacy system needs appropriate security, audit trails, backups, and compliance review.

## Author
Add your name and contact/profile links here.
