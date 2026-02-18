# Blood Bank Application (Flask + OOP)

A role-based web application built using Flask to manage blood donations, requests, and inventory tracking.  
The system follows a modular object-oriented design where business logic, routing, and presentation layers are clearly separated.

It supports donors, receivers, and administrators with session-based access control and structured data handling using file-based persistence.



## Features

- Role-based login (Admin, Donor, Receiver)
- Donor registration and donation tracking
- Donation history view
- Blood request management
- Session-based access control
- Basic frontend and backend validation
- File-based data storage using `.txt` files



## Tech Stack

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- File handling for data persistence



## Project Structure

```
Blood Bank Flask/
│
├── ROOT LEVEL FILES
│   ├── app.py                    (Main Flask application)
│   ├── bloodBank.py              (BloodBank class)
│   ├── person.py                 (Person, Donor, Receiver classes)
│   └── helperMain.py             (Utility functions)
│
├── templates/
│   ├── base.html                 (Base template - extends all pages)
│   ├── login.html                (Login page)
│   │
│   ├── admin/
│   │   ├── dashboard.html        (Admin dashboard)
│   │   ├── stock.html            (Blood stock view)
│   │   ├── donors.html           (Donor search & history)
│   │   ├── receivers.html        (Receiver search & history)
│   │   └── requests.html         (All blood requests)
│   │
│   ├── donor/
│   │   ├── dashboard.html        (Donor dashboard)
│   │   ├── donate.html           (Donation form)
│   │   └── history.html          (Donation history)
│   │
│   └── receiver/
│       ├── dashboard.html        (Receiver dashboard)
│       ├── request.html          (Blood request form)
│       └── history.html          (Request history)
│
├── static/
│   ├── css/
│   │   └── style.css             (Global stylesheet)
│   │
│   └── js/
│       └── main.js               (Global JavaScript)
│
└── data/
    ├── donations.txt             (Donation records)
    ├── donorDetails.txt          (Donor information)
    ├── receiverDetails.txt       (Receiver information)
    └── requests.txt              (Blood request records)
```


## Architecture Notes

The project follows a simple OOP-based design:

- `Person` acts as a base class.
- `Donor` and `Receiver` inherit from it.
- `BloodBank` handles core business logic.
- `app.py` manages routing and session control.

The data is stored in text files inside the `data/` folder for simplicity and learning purposes.


## How to Run

1. Clone the repository

```

git clone https://github.com/Pavan-Gawande/blood-bank-flask.git

```

2. Navigate to the project directory

```

cd blood-bank-flask

```

3. Install Flask (if not installed)

```

pip install flask

```

4. Run the application

```

python app.py

```

5. Open in browser

```

http://127.0.0.1:5000

```


## Future Improvements

- Migrate data storage from text files to SQLite
- Improve form validation
- Refactor JavaScript into smaller modules
- Add deployment configuration
- configure individual user logins


This project was created to practice Flask development and implement a clean, object-oriented application structure.
