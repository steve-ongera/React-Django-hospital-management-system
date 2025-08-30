# Hospital Management System - API Endpoints

## Base URL
```
http://localhost:8000/api/v1/
```

## Authentication Endpoints

### User Authentication
| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| POST | `/auth/register/` | Register new user | No |
| POST | `/auth/login/` | User login | No |
| GET | `/auth/profile/` | Get current user profile | Yes |
| GET | `/auth/users/` | List all users | Yes |
| GET | `/auth/users/{id}/` | Get user by ID | Yes |
| PUT | `/auth/users/{id}/` | Update user | Yes |
| DELETE | `/auth/users/{id}/` | Delete user | Yes |

### JWT Token Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/token/` | Get access & refresh tokens |
| POST | `/token/refresh/` | Refresh access token |
| POST | `/token/verify/` | Verify token validity |

---

## Department Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/departments/` | List all departments | Yes |
| POST | `/departments/` | Create new department | Yes |
| GET | `/departments/{id}/` | Get department details | Yes |
| PUT | `/departments/{id}/` | Update department | Yes |
| DELETE | `/departments/{id}/` | Delete department | Yes |
| GET | `/departments/stats/` | Get department statistics | Yes |

**Query Parameters for GET /departments/:**
- `search`: Search by name or description
- `ordering`: Sort by name, created_at

---

## Doctor Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/doctors/` | List all doctors | Yes |
| POST | `/doctors/` | Create new doctor | Yes |
| GET | `/doctors/{id}/` | Get doctor details | Yes |
| PUT | `/doctors/{id}/` | Update doctor | Yes |
| DELETE | `/doctors/{id}/` | Delete doctor | Yes |
| GET | `/doctors/available/` | Get available doctors | Yes |
| GET | `/doctors/{id}/schedule/` | Get doctor schedules | Yes |
| POST | `/doctors/{id}/schedule/` | Create doctor schedule | Yes |

**Query Parameters for GET /doctors/:**
- `specialization`: Filter by specialization
- `department`: Filter by department ID
- `is_available`: Filter by availability (true/false)
- `search`: Search by name or specialization

**Query Parameters for GET /doctors/available/:**
- `date`: Date in YYYY-MM-DD format
- `time`: Time in HH:MM format
- `specialization`: Filter by specialization

---

## Patient Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/patients/` | List all patients | Yes |
| POST | `/patients/` | Create new patient | Yes |
| GET | `/patients/{patient_id}/` | Get patient details | Yes |
| PUT | `/patients/{patient_id}/` | Update patient | Yes |
| DELETE | `/patients/{patient_id}/` | Delete patient | Yes |
| GET | `/patients/{patient_id}/medical-history/` | Get patient medical history | Yes |

**Query Parameters for GET /patients/:**
- `gender`: Filter by gender (M/F/O)
- `blood_group`: Filter by blood group
- `search`: Search by name, patient_id, or email
- `ordering`: Sort by name, created_at, patient_id

---

## Appointment Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/appointments/` | List all appointments | Yes |
| POST | `/appointments/` | Create new appointment | Yes |
| GET | `/appointments/{id}/` | Get appointment details | Yes |
| PUT | `/appointments/{id}/` | Update appointment | Yes |
| DELETE | `/appointments/{id}/` | Delete appointment | Yes |
| POST | `/appointments/{id}/cancel/` | Cancel appointment | Yes |
| GET | `/appointments/today/` | Get today's appointments | Yes |
| GET | `/appointments/upcoming/` | Get upcoming appointments | Yes |
| GET | `/appointments/doctor/{doctor_id}/schedule/` | Get doctor's appointments for date | Yes |

**Query Parameters for GET /appointments/:**
- `status`: Filter by status (scheduled, confirmed, completed, cancelled)
- `appointment_type`: Filter by type (consultation, follow_up, emergency, etc.)
- `doctor`: Filter by doctor ID
- `patient`: Filter by patient ID
- `search`: Search by patient or doctor name
- `detailed`: Include detailed patient and doctor info (true/false)

**Query Parameters for GET /appointments/upcoming/:**
- `days`: Number of days ahead (default: 7)

**Query Parameters for GET /appointments/doctor/{doctor_id}/schedule/:**
- `date`: Date in YYYY-MM-DD format (default: today)

---

## Medical Records Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/medical-records/` | List all medical records | Yes |
| POST | `/medical-records/` | Create new medical record | Yes |
| GET | `/medical-records/{id}/` | Get medical record details | Yes |
| PUT | `/medical-records/{id}/` | Update medical record | Yes |
| DELETE | `/medical-records/{id}/` | Delete medical record | Yes |

**Query Parameters for GET /medical-records/:**
- `patient`: Filter by patient ID
- `doctor`: Filter by doctor ID
- `search`: Search by patient name, diagnosis, or complaint
- `ordering`: Sort by visit_date, created_at

### Prescription Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/medical-records/{record_id}/prescriptions/` | Get prescriptions for record | Yes |
| POST | `/medical-records/{record_id}/prescriptions/` | Add prescription to record | Yes |

### Lab Test Endpoints

| Method | Endpoint | Description | Authentication Required |
|--------|----------|-------------|------------------------|
| GET | `/medical-records/{record_id}/lab-tests/` | Get lab tests for record | Yes |
| POST | `/medical-records/{record_id}/lab-tests/` | Add lab test to record | Yes |
| PATCH | `/medical-records/lab-tests/{id}/results/` | Update lab test results | Yes |

---

## Sample Request/Response Examples

### 1. User Registration
```json
POST /api/v1/auth/register/
{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePass123!",
    "password_confirm": "SecurePass123!",
    "first_name": "John",
    "last_name": "Doe",
    "user_type": "patient",
    "phone_number": "+1234567890",
    "date_of_birth": "1990-05-15"
}
```

**Response:**
```json
{
    "user": {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Doe",
        "user_type": "patient",
        "phone_number": "+1234567890",
        "date_of_birth": "1990-05-15"
    },
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 2. Create Appointment
```json
POST /api/v1/appointments/
{
    "patient": 1,
    "doctor": 2,
    "appointment_date": "2024-12-15",
    "appointment_time": "10:30:00",
    "appointment_type": "consultation",
    "reason_for_visit": "Regular checkup",
    "duration_minutes": 30
}
```

### 3. Create Medical Record
```json
POST /api/v1/medical-records/
{
    "patient": 1,
    "doctor": 2,
    "appointment": 5,
    "chief_complaint": "Chest pain and shortness of breath",
    "diagnosis": "Mild anxiety with possible cardiac involvement",
    "symptoms": "Chest tightness, palpitations, difficulty breathing",
    "treatment_plan": "Stress management, follow-up in 2 weeks",
    "vital_signs": {
        "blood_pressure": "120/80",
        "pulse": "85",
        "temperature": "98.6",
        "respiratory_rate": "16"
    },
    "prescriptions_data": [
        {
            "medication_name": "Aspirin",
            "dosage": "81mg",
            "frequency": "Once daily",
            "duration": "30 days",
            "instructions": "Take with food"
        }
    ],
    "lab_tests_data": [
        {
            "test_name": "Complete Blood Count",
            "test_type": "Blood Test",
            "normal_range": "4.5-11.0 x10^3/uL"
        }
    ]
}
```

---

## Error Responses

All endpoints return standardized error responses:

```json
{
    "error": "Error message",
    "details": {
        "field_name": ["Specific error for this field"]
    }
}
```

Common HTTP status codes:
- `200`: Success
- `201`: Created
- `400`: Bad Request (validation errors)
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `500`: Internal Server Error

---

## Authentication Header

For authenticated endpoints, include the JWT token in the Authorization header:

```
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
```