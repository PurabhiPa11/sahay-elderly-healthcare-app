#  SAHAY - Elderly Healthcare Monitoring System

##  Overview

SAHAY is a web-based healthcare monitoring system designed to assist elderly individuals and their guardians. The application helps in tracking medicines, managing appointments, and ensuring safety through emergency alerts and wellbeing monitoring.

---

##  Features

###  Elderly Dashboard

* View scheduled appointments
* Track daily medicines
* Mark medicine as taken
* "I Am Okay" feature for wellbeing updates
* Emergency alert button

###  Guardian Dashboard

* Add medicines and dosage
* Schedule appointments
* Monitor elderly status
* Receive alerts for emergencies or inactivity

---

##  Key Functionalities

* Role-based login system (Guardian & Elderly)
* Emergency alert system
* Wellbeing tracking ("I Am Okay" feature)
* Medicine and appointment management
* Real-time database interaction

---

##  Tech Stack

* **Frontend:** HTML, CSS
* **Backend:** Python (Flask)
* **Database:** MySQL

---

##  Project Structure

```
sahaay-elderly-healthcare-app/
│
├── app.py
├── requirements.txt
├── README.md
│
├── database/
│   ├── sahaymain.sql
│   └── setup_users.py
│
├── templates/
│   ├── login.html
│   ├── signup.html
│   ├── guardian_dashboard.html
│   └── patient_dashboard.html
```

---

##  How to Run

###  Install Dependencies

```
pip install -r requirements.txt
```

###  Setup Database

* Open MySQL Workbench
* Run: `database/sahaymain.sql`

###  (Optional) Insert Sample Data

```
python database/setup_users.py
```

###  Run the App

```
python app.py
```

---

##  Future Enhancements

* Mobile application version
* Integration with wearable devices
* GPS tracking for emergency situations
* AI-based health insights

---

##  Authors

* Purabhi Patil
* Team Members
* Richal Ambre
* Nimisha Sant
* Atharva Kale

---

##  Note

This project was developed as part of a DBMS mini project to demonstrate real-world application of database concepts.
