# Identity_Theft_System
test
Zetech University Identity Theft Reporting Platform
This is a lightweight, responsive web-based prototype built for my system 
proposal project. The platform is designed to provide a fast and direct 
way for cyber fraud victims in Kenya to log incidents, focusing 
specifically on mobile money scams and identity theft.

Current Project Scope (Working Features)
The application is fully functional across the following core areas:
Incident Reporting Form:
 A clean user interface designed with blue and white theme. It captures the victim's name, ID/Passport number, contact phone number, the specific category of fraud, and a detailed description of the event.
M-Pesa & Local Fraud Focus:
 The reporting options are customized to handle modern local threats, including M-Pesa/Mobile Money Scams, SIM Swap Fraud, and Document Theft.
SQLite Database Integration: 
 Form submissions are hooked directly to a backend relational database. Every reported case is instantly saved into a local reports.db file.
Live Case Tracking Dashboard:
 A public tracking ledger that queries the database in real-time and 
displays all submitted reports with a default status of "Pending 
Review".

Technology Stack Used
Backend: Flask (Python 3)
Database: SQLite3
Frontend: HTML5 and Custom CSS

Local Setup and Testing Instructions
To run and verify this project on a local machine, follow these steps:
Clone or Download the Repository:
Download the source files and ensure the directory structure looks like this:
text
├── app.py
└── templates/
    ├── base.html
    ├── index.html
    ├── report.html
    └── dashboard.html


Install Dependencies:
Ensure Python 3 is installed, then open your terminal inside the project directory and run:
bash
pip install flask


(On Ubuntu/Linux systems, use: sudo apt install python3-flask)
Launch the Server:
Start the Flask application by running:
bash
python3 app.py


Access the Interface:
Open your web browser and navigate to: http://127.0.0.1:5000
