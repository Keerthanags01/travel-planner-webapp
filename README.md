# 🌍 TravelMate Planner

TravelMate Planner is a Django-based web application that helps users organize and manage their travel plans efficiently. Users can create trips, manage budgets and expenses, upload travel images, search destinations, and check live weather information using the OpenWeather API.

---

# ✨ Features

- User Signup & Login Authentication
- Add, Edit & Delete Trips
- Upload Trip Images
- Search Trips by Destination
- Track Budget & Expenses
- Live Weather Information
- Responsive User Interface
- Secure User-Based Trip Management

---

# 🛠️ Technologies Used

## Backend
- Python
- Django Framework

## Frontend
- HTML
- CSS
- Bootstrap
- JavaScript

## Database
- SQLite

## API Integration
- OpenWeather API

---

# 📂 Project Structure

```bash
TravelMatePlanner/
│
├── manage.py
├── db.sqlite3
├── media/
├── templates/
├── trips/
├── travelmate/
└── README.md
```

---

# 🚀 How to Run the Project

## Step 1: Clone Repository

```bash
git clone https://github.com/Keerthanags01/travel-planner-webapp.git
```

## Step 2: Open Project Folder

```bash
cd travel-planner-webapp
```

## Step 3: Install Required Packages

```bash
pip install django pillow requests
```

## Step 4: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 5: Create Admin User

```bash
python manage.py createsuperuser
```

## Step 6: Start Development Server

```bash
python manage.py runserver
```

## Step 7: Open Browser

```bash
http://127.0.0.1:8000
```

---

# 🌦️ Weather API Setup

1. Create a free account on OpenWeather:
   https://openweathermap.org/api

2. Generate your API key

3. Open:

```bash
trips/views.py
```

4. Replace:

```python
api_key = 'YOUR_API_KEY'
```

with your actual API key.

---

# 📸 Main Modules

- Authentication System
- Trip Management
- Expense Tracking
- Weather Information
- Search Functionality

---

# 🔑 Main Functionalities

## User Authentication
Users can:
- Signup
- Login
- Logout

## Trip Management
Users can:
- Add Trips
- Edit Trips
- Delete Trips
- View Trips

## Expense Management
Users can:
- Set travel budget
- Track expenses

## Weather Information
Users can:
- Check live weather updates for destinations

---

# 🧠 Future Enhancements

- Google Maps Integration
- AI Travel Recommendations
- PDF Trip Reports
- Dark Mode
- Hotel Booking Integration

---

# 👩‍💻 Author

Keerthana Sathish

---

# 📜 License

This project is developed for educational and learning purposes.