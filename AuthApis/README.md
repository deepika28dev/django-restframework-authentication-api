# Django Authentication API

A robust Authentication System built with Django and Django REST Framework (DRF), utilizing SimpleJWT for secure, token-based authentication. This project provides a complete set of APIs for user registration, login, profile management, password changes, and password resets via email.

## 🚀 Features

-   **User Registration**: Create new user accounts securely.
-   **User Login**: Authenticate users and issue JWT access and refresh tokens.
-   **User Profile**: specific protected route to retrieve authenticated user details.
-   **Change Password**: Allow authenticated users to change their password.
-   **Reset Password**: Three-step process (Request Email -> Receive Link -> Confirm Reset) to handle forgotten passwords securely.
-   **JWT Authentication**: Stateless authentication using `djangorestframework_simplejwt`.
-   **CORS Support**: Ready for frontend integration (configurable via settings).

## 🛠 Tech Stack

-   **Python**: Core programming language.
-   **Django**: High-level Python web framework.
-   **Django REST Framework**: Toolkit for building Web APIs.
-   **SimpleJWT**: JSON Web Token authentication for DRF.
-   **MySQL**: Database (configurable to MySQL via `.env`).
-   **Python-Dotenv**: Management of environment variables.

## 📋 API Endpoints

### Authentication & User Management

| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/register/` | Register a new user | No |
| `POST` | `/login/` | Login with Email & Password to get Tokens | No |
| `GET` | `/profile/` | Get logged-in user's profile info | Yes (Bearer Token) |
| `POST` | `/changepassword/` | Change current password | Yes (Bearer Token) |
| `POST` | `/send-reset-password-email/` | Send password reset link to email | No |
| `POST` | `/reset-password/<id>/<token>/` | Reset password using the link token | No |

## ⚙️ Installation & Setup

Follow these steps to set up the project locally.

### 1. Clone the Repository
```bash
git clone <repository-url>
cd AuthApis  # Navigate to the project root
```

### 2. Create a Virtual Environment
It's recommended to work within a virtual environment.
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install the required packages.
```bash
pip install django djangorestframework djangorestframework_simplejwt python-dotenv
```
*(Tip: If you have a `requirements.txt`, run `pip install -r requirements.txt`)*

### 4. Configure Environment Variables
Create a `.env` file in the project root directory (next to `manage.py`) and add the following configurations:
```env
SECRET_KEY=your_secret_key_here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=django.db.backends.mysql
DB_NAME=your_localhost_db
DB_USER=localhost_user
DB_PASSWORD=Local_password
DB_HOST=localhost
DB_PORT=3306EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_email_app_password
```

### 5. Run Migrations
Apply database migrations to set up the schema.
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the Development Server
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.
```

## 🔒 Security Notes
-   **Secret Key**: Never commit your `.env` file or expose your `SECRET_KEY`.
-   **Email**: For Gmail, generate an "App Password" to use as `EMAIL_PASS`.

## 📄 License
This project is open-source and available for use.
