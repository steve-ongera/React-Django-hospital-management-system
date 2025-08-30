from django.urls import path
from . import views

urlpatterns = [
    # -------------------------
    # User & Auth
    # -------------------------
    path("users/", views.UserListView.as_view(), name="user-list"),
    path("users/<int:pk>/", views.UserDetailView.as_view(), name="user-detail"),
    path("auth/register/", views.register_view, name="register"),
    path("auth/login/", views.login_view, name="login"),
    path("auth/profile/", views.profile_view, name="profile"),

    # -------------------------
    # Departments
    # -------------------------
    path("departments/", views.DepartmentListCreateView.as_view(), name="department-list"),
    path("departments/<int:pk>/", views.DepartmentDetailView.as_view(), name="department-detail"),
    path("departments/stats/", views.department_stats_view, name="department-stats"),

    # -------------------------
    # Doctors
    # -------------------------
    path("doctors/", views.DoctorListCreateView.as_view(), name="doctor-list"),
    path("doctors/<int:pk>/", views.DoctorDetailView.as_view(), name="doctor-detail"),
    path("doctors/available/", views.available_doctors_view, name="available-doctors"),
    path("doctors/<int:doctor_id>/schedule/", views.DoctorScheduleListCreateView.as_view(), name="doctor-schedule"),

    # -------------------------
    # Patients
    # -------------------------
    path("patients/", views.PatientListCreateView.as_view(), name="patient-list"),
    path("patients/<str:patient_id>/", views.PatientDetailView.as_view(), name="patient-detail"),
    path("patients/<str:patient_id>/medical-history/", views.patient_medical_history_view, name="patient-medical-history"),

    # -------------------------
    # Appointments
    # -------------------------
    path("appointments/", views.AppointmentListCreateView.as_view(), name="appointment-list"),
    path("appointments/<int:pk>/", views.AppointmentDetailView.as_view(), name="appointment-detail"),
    path("appointments/<int:pk>/cancel/", views.cancel_appointment_view, name="cancel-appointment"),
    path("appointments/today/", views.today_appointments_view, name="today-appointments"),
    path("appointments/upcoming/", views.upcoming_appointments_view, name="upcoming-appointments"),
    path("appointments/doctor/<int:doctor_id>/schedule/", views.doctor_schedule_view, name="doctor-schedule-view"),

    # -------------------------
    # Medical Records & Related
    # -------------------------
    path("records/", views.MedicalRecordListCreateView.as_view(), name="medical-record-list"),
    path("records/<int:pk>/", views.MedicalRecordDetailView.as_view(), name="medical-record-detail"),
    path("records/<int:medical_record_id>/prescriptions/", views.PrescriptionListCreateView.as_view(), name="prescription-list"),
    path("records/<int:medical_record_id>/lab-tests/", views.LabTestListCreateView.as_view(), name="lab-test-list"),
    path("lab-tests/<int:pk>/results/", views.update_lab_test_results_view, name="update-lab-results"),
]
