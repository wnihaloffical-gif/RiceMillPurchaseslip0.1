# 🌾 Rice Mill Purchase Slip Manager

A complete offline desktop application for managing purchase slips with automatic calculations and direct printing.

## ✨ Features

- **Modern Web UI** - Clean, responsive interface using Bootstrap
- **Offline Operation** - Works completely offline with SQLite database
- **Auto Calculations** - Real-time calculation of totals and deductions
- **Direct Printing** - Opens system print dialog for half A4 layout
- **Reports Dashboard** - View, search, and manage all purchase slips
- **Auto Bill Numbers** - Automatically increments bill numbers

## 📋 Requirements

- Python 3.8 or higher
- Windows OS (recommended)

## 🚀 Installation & Setup

### Step 1: Install Python

1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
4. Complete the installation

### Step 2: Install Dependencies

Open Command Prompt in the project folder and run:

```bash
pip install flask
```

### Step 3: Run the Application

**Option A: Using the batch file (Easy)**
- Double-click `run.bat`

**Option B: Using Command Prompt**
```bash
python backend/app.py
```

### Step 4: Access the Application

1. Open your web browser
2. Go to: `http://127.0.0.1:5000`
3. Start creating purchase slips!

## 📁 Project Structure

```
purchase_slip_app/
│
├── backend/
│   ├── app.py                  # Flask application
│   ├── database.py             # Database operations
│   ├── routes/
│   │   └── slips.py           # API endpoints
│   └── templates/
│       └── print_template.html # Print layout
│
├── frontend/
│   ├── index.html             # Main form page
│   ├── reports.html           # Reports page
│   └── static/
│       ├── css/style.css      # Styling
│       └── js/script.js       # Form logic
│
├── purchase_slips.db          # SQLite database (created automatically)
├── run.bat                    # Windows launcher
└── requirements.txt           # Python dependencies
```

## 🎯 Usage Guide

### Creating a Purchase Slip

1. Fill in the supplier details
2. Enter material description
3. Add quantity and rate (subtotal calculates automatically)
4. Add any deductions (freight, loading, etc.)
5. Review the net payable amount
6. Click "Save & Print"
7. The print dialog will open automatically

### Viewing Reports

1. Click "View Reports" in the top navigation
2. Browse all saved purchase slips
3. Use the search box to filter by supplier or material
4. Click "Print" to reprint any slip
5. Click "Delete" to remove a slip

## 💡 Key Features Explained

### Auto-Calculation Logic

- **Subtotal** = Quantity × Rate
- **Total Deductions** = Sum of all deduction fields
- **Net Total** = Subtotal - Total Deductions

All calculations happen in real-time as you type.

### Print Layout

- Half A4 size (landscape orientation)
- Professional structured format
- Includes all slip details
- Ready for immediate printing

### Database

- All data stored in `purchase_slips.db`
- SQLite format (no server required)
- Automatic table creation on first run
- Backs up easily by copying the .db file

## 🔧 Troubleshooting

**"python is not recognized"**
- Reinstall Python and check "Add Python to PATH"

**"No module named flask"**
- Run: `pip install flask`

**Port already in use**
- Close any other application using port 5000
- Or change the port in `backend/app.py`

**Database locked**
- Close all running instances of the application
- Delete `purchase_slips.db` if corrupted (you'll lose data)

## 🛡️ Data Backup

To backup your data:
1. Copy the `purchase_slips.db` file
2. Store it in a safe location
3. To restore, replace the .db file with your backup

## 📝 Notes

- This application runs entirely offline
- No internet connection required
- All data stored locally
- Print directly from browser print dialog
- Compatible with all modern web browsers

## 🤝 Support

For issues or questions, please refer to the troubleshooting section above.

---

**Made for offline desktop use on Windows**
