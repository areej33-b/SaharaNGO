# SaharaNGO - Complete NGO Tracking System

A complete, responsive, and secure NGO tracking system built with Python, Flask, and MySQL. It features complete authentication, separated dashboards for Admins, Donors, Volunteers, and Beneficiaries.

## Features Included
1. **Authentication:** Sign Up, Login, Logout, Dynamic Registration, Secure Bcrypt Hashing.
2. **Registration Fields:** Full Name, Email, Phone Number, CNIC, Password, Role.
3. **Database:** Normalized MySQL tables (Users, Projects, Donations, Beneficiary Records, Volunteer Tasks, Verifications). ORM used to prevent SQL Injection.
4. **Dashboards:** Dedicated dashboards for all 4 roles with specific stats and actions.
5. **Security:** Form validations, duplicate email checks, secure session handling.
6. **UI/UX:** Fully responsive using Bootstrap 5.

## Requirements
- Python 3.8+
- XAMPP (for MySQL & phpMyAdmin)
- VS Code

## Setup Instructions

1. **Database Setup**
   - Open XAMPP and start the **Apache** and **MySQL** modules.
   - Open your browser and go to `http://localhost/phpmyadmin`.
   - Click "New" to create a database.
   - Enter `saharango3` as the database name and click **Create**.
   - Select the `saharango3` database on the left sidebar.
   - Go to the **Import** tab on the top menu.
   - Click "Choose File" and select `saharango3.sql` provided in this folder.
   - Click **Import** (or "Go") to create the necessary tables.

2. **Project Setup in VS Code**
   - Open this complete `SaharaNGO` folder in VS Code.
   - Open the terminal in VS Code (`Ctrl + ~`).
   - Create a virtual environment (recommended):
     ```bash
     python -m venv venv
     ```
   - Activate the virtual environment:
     - On Windows: `venv\Scripts\activate`
     - On Mac/Linux: `source venv/bin/activate`

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   python run.py
   ```
   - *Note: If you encounter an error related to `MySQLdb`, the app is already configured to use `PyMySQL`. Ensure `PyMySQL` is correctly installed.*

5. **Access the Project**
   - Open your browser and navigate to: `http://127.0.0.1:5000`
   - You can create an Admin, Donor, Volunteer, or Beneficiary account to test different dashboards.

## Structure
- `app/`: Main application package (Blueprints, Models, Templates, Static files).
- `config.py`: Environment configurations including the Database URI.
- `run.py`: Application entry point.
- `requirements.txt`: Python package dependencies.
- `saharango3.sql`: Full SQL script to set up the database in phpMyAdmin.
