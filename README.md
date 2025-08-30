# 🏥 Hospital Management System

A comprehensive Hospital Management System built with **Django REST Framework** (Backend) and **React** (Frontend). This system provides complete patient care management, appointment scheduling, medical records, and administrative functionalities.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2+-green.svg)
![React](https://img.shields.io/badge/React-18.0+-61DAFB.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-336791.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Contributing](#-contributing)
- [License](#-license)
- [Support](#-support)

## ✨ Features

### 👥 User Management
- **Multi-role Authentication**: Admin, Doctor, Nurse, Patient, Receptionist
- **JWT-based Security**: Secure token-based authentication
- **Profile Management**: Complete user profile with photo upload
- **Role-based Access Control**: Different permissions for different user types

### 🏥 Department Management
- **Department Organization**: Create and manage hospital departments
- **Head of Department**: Assign department heads
- **Department Statistics**: Track doctors and activities per department

### 👨‍⚕️ Doctor Management
- **Doctor Profiles**: Comprehensive doctor information
- **Specialization Tracking**: Multiple medical specializations
- **Schedule Management**: Weekly schedule with availability
- **Consultation Fees**: Flexible fee structure
- **Room Assignment**: Physical location tracking

### 🧑‍🤝‍🧑 Patient Management
- **Patient Registration**: Unique patient ID generation
- **Medical History**: Complete medical background
- **Emergency Contacts**: Emergency contact information
- **Insurance Management**: Insurance provider and policy tracking
- **Allergy Tracking**: Important allergy information

### 📅 Appointment System
- **Smart Scheduling**: Conflict detection and availability checking
- **Multiple Appointment Types**: Consultation, Follow-up, Emergency, Surgery
- **Status Tracking**: Scheduled, Confirmed, In Progress, Completed, Cancelled
- **Doctor Availability**: Real-time availability checking
- **Appointment Reminders**: Automated notification system

### 📄 Medical Records
- **Electronic Medical Records (EMR)**: Complete digital medical records
- **Prescription Management**: Digital prescription creation and tracking
- **Lab Test Integration**: Lab test ordering and result tracking
- **Vital Signs**: Blood pressure, pulse, temperature tracking
- **Diagnosis History**: Complete diagnosis tracking
- **Treatment Plans**: Detailed treatment planning

### 📊 Analytics & Reporting
- **Dashboard Analytics**: Key performance indicators
- **Department Statistics**: Department-wise reporting
- **Appointment Analytics**: Appointment trends and statistics
- **Patient Flow**: Patient visit patterns
- **Revenue Tracking**: Financial analytics

## 🛠 Technology Stack

### Backend
- **Django 4.2+**: High-level Python web framework
- **Django REST Framework**: Powerful toolkit for building APIs
- **PostgreSQL**: Advanced open-source database
- **JWT Authentication**: JSON Web Token authentication
- **Celery**: Distributed task queue (optional)
- **Redis**: In-memory data structure store

### Frontend
- **React 18+**: Modern JavaScript library
- **React Router**: Client-side routing
- **Axios**: HTTP client for API calls
- **Tailwind CSS**: Utility-first CSS framework
- **React Hook Form**: Performant forms with validation
- **Chart.js**: Data visualization
- **React Query**: Data fetching and caching

### DevOps & Tools
- **Docker**: Containerization
- **Nginx**: Web server and reverse proxy
- **Gunicorn**: Python WSGI HTTP Server
- **GitHub Actions**: CI/CD pipeline

## 📁 Project Structure

```
hospital-management-system/
├── 📁 backend/
│   ├── 📁 hospital_backend/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── 📁 apps/
│   │   ├── 📁 users/
│   │   ├── 📁 departments/
│   │   ├── 📁 doctors/
│   │   ├── 📁 patients/
│   │   ├── 📁 appointments/
│   │   └── 📁 medical_records/
│   ├── 📄 requirements.txt
│   ├── 📄 manage.py
│   └── 📄 Dockerfile
├── 📁 frontend/
│   ├── 📁 public/
│   ├── 📁 src/
│   │   ├── 📁 components/
│   │   ├── 📁 pages/
│   │   ├── 📁 services/
│   │   ├── 📁 context/
│   │   ├── 📁 utils/
│   │   └── 📁 styles/
│   ├── 📄 package.json
│   └── 📄 Dockerfile
├── 📄 docker-compose.yml
├── 📄 README.md
└── 📄 LICENSE
```

## 🚀 Installation

### Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 13+
- Redis (optional, for caching)

### Method 1: Docker Installation (Recommended)

1. **Clone the repository**
```bash
git clone https://github.com/steve-ongera/hospital-management-system.git
cd hospital-management-system
```

2. **Start with Docker Compose**
```bash
docker-compose up --build
```

3. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/api/docs/

### Method 2: Manual Installation

#### Backend Setup

1. **Clone and navigate to backend**
```bash
git clone https://github.com/steve-ongera/hospital-management-system.git
cd hospital-management-system/backend
```

2. **Create virtual environment**
```bash
python -m venv hospital_env
source hospital_env/bin/activate  # On Windows: hospital_env\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup PostgreSQL database**
```bash
# Create database
createdb hospital_db

# Update .env file with database credentials
cp .env.example .env
```

5. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Start development server**
```bash
python manage.py runserver
```

#### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd ../frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start development server**
```bash
npm start
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# Database
DB_NAME=hospital_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Email Configuration
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Redis (optional)
REDIS_URL=redis://127.0.0.1:6379/1

# Frontend URL
FRONTEND_URL=http://localhost:3000
```

### Database Configuration

#### PostgreSQL (Recommended)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'hospital_db'),
        'USER': os.getenv('DB_USER', 'postgres'),
        'PASSWORD': os.getenv('DB_PASSWORD', ''),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}
```

#### SQLite (Development)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

## 💻 Usage

### Admin Panel
Access Django admin at `http://localhost:8000/admin/`

### API Testing
Use the interactive API documentation:
- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/

### Sample API Calls

#### Authentication
```bash
# Register new user
curl -X POST http://localhost:8000/api/v1/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "doctor_smith",
    "email": "doctor@hospital.com",
    "password": "SecurePass123!",
    "password_confirm": "SecurePass123!",
    "first_name": "John",
    "last_name": "Smith",
    "user_type": "doctor"
  }'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "doctor_smith",
    "password": "SecurePass123!"
  }'
```

#### Create Appointment
```bash
curl -X POST http://localhost:8000/api/v1/appointments/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "patient": 1,
    "doctor": 2,
    "appointment_date": "2024-12-15",
    "appointment_time": "10:30:00",
    "reason_for_visit": "Regular checkup"
  }'
```

## 📚 API Documentation

### Authentication Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register/` | Register new user |
| POST | `/api/v1/auth/login/` | User login |
| GET | `/api/v1/auth/profile/` | Get user profile |
| POST | `/api/v1/token/refresh/` | Refresh JWT token |

### Core Endpoints
| Resource | Endpoint | Methods |
|----------|----------|---------|
| Users | `/api/v1/auth/users/` | GET, POST |
| Departments | `/api/v1/departments/` | GET, POST, PUT, DELETE |
| Doctors | `/api/v1/doctors/` | GET, POST, PUT, DELETE |
| Patients | `/api/v1/patients/` | GET, POST, PUT, DELETE |
| Appointments | `/api/v1/appointments/` | GET, POST, PUT, DELETE |
| Medical Records | `/api/v1/medical-records/` | GET, POST, PUT, DELETE |

### Specialized Endpoints
| Endpoint | Description |
|----------|-------------|
| `/api/v1/doctors/available/` | Get available doctors |
| `/api/v1/appointments/today/` | Today's appointments |
| `/api/v1/appointments/upcoming/` | Upcoming appointments |
| `/api/v1/patients/{id}/medical-history/` | Patient medical history |

## 🧪 Testing

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

### API Testing with Postman
Import the Postman collection from `docs/postman_collection.json`

## 🐳 Docker Deployment

### Development
```bash
docker-compose -f docker-compose.dev.yml up
```

### Production
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## 🔧 Common Issues & Solutions

### Database Connection Issues
```bash
# Check PostgreSQL service
sudo service postgresql status

# Restart PostgreSQL
sudo service postgresql restart
```

### CORS Issues
Ensure `CORS_ALLOWED_ORIGINS` includes your frontend URL in `settings.py`

### JWT Token Issues
Check token expiration in `SIMPLE_JWT` settings

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some amazing feature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open a Pull Request**

### Code Style
- **Backend**: Follow PEP 8 guidelines
- **Frontend**: Use ESLint and Prettier configurations
- **Commits**: Use conventional commit messages

## 📈 Roadmap

- [ ] **Mobile App**: React Native mobile application
- [ ] **Telemedicine**: Video consultation integration
- [ ] **AI Integration**: Diagnostic assistance
- [ ] **IoT Integration**: Medical device connectivity
- [ ] **Advanced Analytics**: Machine learning insights
- [ ] **Multi-language Support**: Internationalization
- [ ] **Pharmacy Management**: Inventory and prescription management
- [ ] **Billing System**: Complete billing and insurance claims

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Documentation
- **API Docs**: http://localhost:8000/api/docs/
- **Wiki**: [Project Wiki](https://github.com/steve-ongera/hospital-management-system/wiki)

### Community
- **Issues**: [GitHub Issues](https://github.com/steve-ongera/hospital-management-system/issues)
- **Discussions**: [GitHub Discussions](https://github.com/steve-ongera/hospital-management-system/discussions)

### Professional Support
For commercial support, contact: support@kencomsoftwares.com

## 👥 Authors

- **Steve Ongera** - *Initial work* - [YourGitHub](https://github.com/steve-ongera)

## 🙏 Acknowledgments

- Django REST Framework community
- React community
- Medical professionals who provided domain expertise
- Open source contributors

---

## 📞 Contact

**Project Maintainer**: Steve Ongera
- **Email**: steveongera65@gmail.com
- **LinkedIn**: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- **GitHub**: [@steve-ongera](https://github.com/steve-ongera)

---

<div align="center">
  <p><strong>⭐ Star this repository if it helped you!</strong></p>
  <p>Made with ❤️ for better healthcare management</p>
</div>