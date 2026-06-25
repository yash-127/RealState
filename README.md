# Django Real Estate Platform

A full-stack web application designed for browsing, managing, and showcasing real estate properties. Built entirely with Django, this project features a custom-routed administrative dashboard and modular applications for clean architecture.

### 🏢 Project Overview
This platform separates functionality into specific Django apps to keep the code organized and scalable:
* **`listings/`**: The core application responsible for managing the real estate properties. It handles the database models for homes, pricing, descriptions, and the views to display them to users.
* **`accounts/`**: Manages all user-related functionality, including authentication, registration, and user roles.
* **`RealState/`**: The main configuration folder that ties the apps together and manages global URL routing and settings.

### ✨ Key Features
* **Custom Admin Dashboard**: For enhanced security and a cleaner URL structure, the default Django admin portal (`/admin`) has been completely replaced. The master control panel for managing users and property listings is securely accessible via `/Dashboard`.
* **Dynamic Property Display**: Users can view up-to-date real estate listings directly from the database.
* **Local Media Handling**: The project is pre-configured to locally manage and serve user-uploaded property images through the `media/` directory.

---

### 🚀 How to Run the Project Locally

Because the `db.sqlite3` database and `media/` files are intentionally excluded from GitHub for security, you will need to set up your own local environment to run the code.

### 1. Prerequisites
Make sure you have [Python](https://www.python.org/downloads/) installed on your computer.

### 2. Clone the Repository
Open your terminal and download the code:
git clone [https://github.com/yash-127/RealState.git](https://github.com/yash-127/RealState.git)
cd RealState

### 5. Build the Local Database

Since the database isn't downloaded from GitHub, you need to tell Django to create empty tables based on the project's code:
python manage.py migrate

### 6. Create an Admin Account
To access the custom dashboard and add your own sample properties, create a superuser account:
python manage.py createsuperuser
(Follow the prompts to enter a username, email, and password).

### 7. Start the Server
Launch the local development server:
python manage.py runserver

### 🌐 Navigation & Usage

Once the server is running, you can access the application in your web browser:
Public Website: http://127.0.0.1:8000/
Admin Control Panel: http://127.0.0.1:8000/Dashboard

Developed by Yash Joshi
