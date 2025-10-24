## 🏥 Hospital Management System (Python + MySQL)

A command-line-based Hospital Management System built using Python and MySQL.
It allows Admins, Doctors, and Patients to log in and manage hospital operations such as appointments, treatments, and staff records with secure authentication (bcrypt encryption).

##🚀 Features
#👨‍⚕️ Admin

Add or remove doctors

View doctor and patient details

View treatment history of any doctor

Automatically remove doctor login credentials when a doctor is deleted

Secure password update functionality

#🧑‍⚕️ Doctor

Login securely with bcrypt authentication

View assigned appointments

View patient details

Record and manage treatment details for patients

Change password securely

#🧍 Patient

Register and login securely

Book, view, or cancel appointments

View assigned doctor details

View completed treatment details

Change password securely

# 🧩 Database Schema

This project uses MySQL as the database.

Tables:

authentication → stores username, encrypted password, and role

doctor → stores doctor details like name, specialization, and contact info

patient → stores patient records and demographics

appoinment → stores appointment details and links patients with doctors

treatment → stores treatment details for completed appointments

doctor_queue → handles doctor availability and active appointments

Example: Appointment Table
CREATE TABLE Appoinment(
  Appoinment_id INT AUTO_INCREMENT PRIMARY KEY,
  Appoinment_date DATE NOT NULL,
  Status VARCHAR(40) DEFAULT 'Pending' CHECK (Status IN ('Pending','Completed','Cancelled')),
  Disease VARCHAR(150),
  Patient_id INT,
  Doctor_id INT,
  username VARCHAR(50),
  FOREIGN KEY(username) REFERENCES authentication(username) ON DELETE CASCADE,
  FOREIGN KEY(Patient_id) REFERENCES Patient(Patient_id) ON DELETE CASCADE,
  FOREIGN KEY(Doctor_id) REFERENCES Doctor(Doctor_id) ON DELETE CASCADE
);

#🔐 Authentication & Security

All passwords are encrypted using bcrypt before storage.

The system supports secure password changes with verification.

Uses role-based access control (Admin, Doctor, Patient).

#⚙️ Setup Instructions
1. Prerequisites

Python 3.x

MySQL Server

mysql-connector-python and bcrypt libraries

2. Install Dependencies
pip install mysql-connector-python bcrypt

3. Create MySQL Database
CREATE DATABASE hospital;
USE hospital;

4. Create Tables

Run your table creation scripts (for authentication, doctor, patient, appoinment, etc.)
Ensure the same column names are used as in the hospital.py file.

5. Run the Project
python hospital.py

#🧭 User Roles Flow
Role	Actions
Admin	Add/Delete doctors, view details, manage users
Doctor	View appointments, view patients, record treatments
Patient	Book/View/Cancel appointments, view treatments
🛠️ Technologies Used

Language: Python

Database: MySQL

Encryption: bcrypt

Modules: mysql.connector, bcrypt

📸 Example Usage
1. Patient
2. Doctor
3. Admin
4. Exit
Enter an Option (1/2/3/4): 1

1. Login
2. Register
3. Exit
Enter a Option(1/2/3): 2

#🧑‍💻 Author

Mohan Avudayappan
Python Developer | AI & Data Science Graduate
📍 Chennai, India
