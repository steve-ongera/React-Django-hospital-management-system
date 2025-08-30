# hospital views.py
from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import User
from .serializers import UserSerializer, UserRegistrationSerializer, LoginSerializer

class UserListView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['user_type', 'is_active']
    search_fields = ['first_name', 'last_name', 'email', 'username']
    ordering_fields = ['created_at', 'last_name', 'first_name']

class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_view(request):
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def profile_view(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


# apps/departments/views.py
from rest_framework import generics, permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Department
from .serializers import DepartmentSerializer

class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']

class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def department_stats_view(request):
    departments = Department.objects.all()
    stats = []
    for dept in departments:
        stats.append({
            'id': dept.id,
            'name': dept.name,
            'doctor_count': dept.doctor_set.count(),
            'head_of_department': dept.head_of_department.user.get_full_name() if dept.head_of_department else None
        })
    return Response(stats)


# apps/doctors/views.py
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Q
from datetime import date
from .models import Doctor, DoctorSchedule
from .serializers import DoctorSerializer, DoctorCreateSerializer, DoctorScheduleSerializer

class DoctorListCreateView(generics.ListCreateAPIView):
    queryset = Doctor.objects.select_related('user', 'department').all()
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['specialization', 'department', 'is_available']
    search_fields = ['user__first_name', 'user__last_name', 'specialization', 'department__name']
    ordering_fields = ['user__first_name', 'user__last_name', 'created_at', 'years_of_experience']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return DoctorCreateSerializer
        return DoctorSerializer

class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Doctor.objects.select_related('user', 'department').prefetch_related('schedules').all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def available_doctors_view(request):
    """Get doctors available for a specific date and time"""
    date_str = request.query_params.get('date')
    time_str = request.query_params.get('time')
    specialization = request.query_params.get('specialization')
    
    queryset = Doctor.objects.filter(is_available=True)
    
    if specialization:
        queryset = queryset.filter(specialization=specialization)
    
    # Filter by availability based on schedule
    if date_str and time_str:
        from datetime import datetime
        try:
            appointment_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            day_of_week = appointment_date.weekday()
            
            # Check doctor schedules
            available_doctors = []
            for doctor in queryset:
                schedule = doctor.schedules.filter(
                    day_of_week=day_of_week,
                    is_available=True
                ).first()
                
                if schedule:
                    # Check if no conflicting appointments
                    from  hospital.models import Appointment
                    conflicts = Appointment.objects.filter(
                        doctor=doctor,
                        appointment_date=appointment_date,
                        appointment_time=time_str
                    ).exclude(status='cancelled')
                    
                    if not conflicts.exists():
                        available_doctors.append(doctor)
            
            serializer = DoctorSerializer(available_doctors, many=True)
            return Response(serializer.data)
        except ValueError:
            return Response({'error': 'Invalid date or time format'}, 
                          status=status.HTTP_400_BAD_REQUEST)
    
    serializer = DoctorSerializer(queryset, many=True)
    return Response(serializer.data)

class DoctorScheduleListCreateView(generics.ListCreateAPIView):
    serializer_class = DoctorScheduleSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        doctor_id = self.kwargs.get('doctor_id')
        return DoctorSchedule.objects.filter(doctor_id=doctor_id)

    def perform_create(self, serializer):
        doctor_id = self.kwargs.get('doctor_id')
        serializer.save(doctor_id=doctor_id)


# apps/patients/views.py
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Patient
from .serializers import PatientSerializer, PatientCreateSerializer

class PatientListCreateView(generics.ListCreateAPIView):
    queryset = Patient.objects.select_related('user').all()
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ['user__first_name', 'user__last_name', 'patient_id', 'user__email']
    filterset_fields = ['gender', 'blood_group']
    ordering_fields = ['user__first_name', 'user__last_name', 'created_at', 'patient_id']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PatientCreateSerializer
        return PatientSerializer

class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Patient.objects.select_related('user').all()
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'patient_id'

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def patient_medical_history_view(request, patient_id):
    """Get complete medical history for a patient"""
    try:
        patient = Patient.objects.get(patient_id=patient_id)
        
        # Get medical records
        from  hospital.models import MedicalRecord
        from  hospital.serializers import MedicalRecordSerializer
        
        medical_records = MedicalRecord.objects.filter(patient=patient).order_by('-visit_date')
        records_data = MedicalRecordSerializer(medical_records, many=True).data
        
        # Get appointments
        from  hospital.models import Appointment
        from  hospital.serializers import AppointmentSerializer
        
        appointments = Appointment.objects.filter(patient=patient).order_by('-appointment_date')
        appointments_data = AppointmentSerializer(appointments, many=True).data
        
        return Response({
            'patient': PatientSerializer(patient).data,
            'medical_records': records_data,
            'appointments': appointments_data
        })
    except Patient.DoesNotExist:
        return Response({'error': 'Patient not found'}, status=status.HTTP_404_NOT_FOUND)


# apps/appointments/views.py
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Q
from datetime import date, datetime, timedelta
from .models import Appointment
from .serializers import AppointmentSerializer, AppointmentDetailSerializer

class AppointmentListCreateView(generics.ListCreateAPIView):
    queryset = Appointment.objects.select_related('patient__user', 'doctor__user').all()
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['status', 'appointment_type', 'doctor', 'patient']
    search_fields = ['patient__user__first_name', 'patient__user__last_name', 
                    'doctor__user__first_name', 'doctor__user__last_name', 
                    'patient__patient_id']
    ordering_fields = ['appointment_date', 'appointment_time', 'created_at']

    def get_serializer_class(self):
        if self.request.method == 'GET' and 'detailed' in self.request.query_params:
            return AppointmentDetailSerializer
        return AppointmentSerializer

class AppointmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.select_related('patient__user', 'doctor__user').all()
    serializer_class = AppointmentDetailSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def today_appointments_view(request):
    """Get today's appointments"""
    today = date.today()
    appointments = Appointment.objects.filter(
        appointment_date=today
    ).exclude(status='cancelled').order_by('appointment_time')
    
    serializer = AppointmentSerializer(appointments, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def upcoming_appointments_view(request):
    """Get upcoming appointments"""
    today = date.today()
    days_ahead = int(request.query_params.get('days', 7))
    end_date = today + timedelta(days=days_ahead)
    
    appointments = Appointment.objects.filter(
        appointment_date__gte=today,
        appointment_date__lte=end_date
    ).exclude(status='cancelled').order_by('appointment_date', 'appointment_time')
    
    serializer = AppointmentSerializer(appointments, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def cancel_appointment_view(request, pk):
    """Cancel an appointment"""
    try:
        appointment = Appointment.objects.get(pk=pk)
        appointment.status = 'cancelled'
        appointment.save()
        
        serializer = AppointmentSerializer(appointment)
        return Response(serializer.data)
    except Appointment.DoesNotExist:
        return Response({'error': 'Appointment not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def doctor_schedule_view(request, doctor_id):
    """Get doctor's schedule for a specific date"""
    date_str = request.query_params.get('date', str(date.today()))
    
    try:
        appointment_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        appointments = Appointment.objects.filter(
            doctor_id=doctor_id,
            appointment_date=appointment_date
        ).exclude(status='cancelled').order_by('appointment_time')
        
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)
    except ValueError:
        return Response({'error': 'Invalid date format'}, status=status.HTTP_400_BAD_REQUEST)


# apps/medical_records/views.py
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MedicalRecord, Prescription, LabTest
from .serializers import (MedicalRecordSerializer, MedicalRecordCreateSerializer, 
                         PrescriptionSerializer, LabTestSerializer)

class MedicalRecordListCreateView(generics.ListCreateAPIView):
    queryset = MedicalRecord.objects.select_related('patient__user', 'doctor__user').all()
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['patient', 'doctor']
    search_fields = ['patient__user__first_name', 'patient__user__last_name', 
                    'patient__patient_id', 'diagnosis', 'chief_complaint']
    ordering_fields = ['visit_date', 'created_at']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return MedicalRecordCreateSerializer
        return MedicalRecordSerializer

class MedicalRecordDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MedicalRecord.objects.select_related('patient__user', 'doctor__user').prefetch_related('prescriptions', 'lab_tests').all()
    serializer_class = MedicalRecordSerializer
    permission_classes = [permissions.IsAuthenticated]

class PrescriptionListCreateView(generics.ListCreateAPIView):
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        medical_record_id = self.kwargs.get('medical_record_id')
        return Prescription.objects.filter(medical_record_id=medical_record_id)

    def perform_create(self, serializer):
        medical_record_id = self.kwargs.get('medical_record_id')
        serializer.save(medical_record_id=medical_record_id)

class LabTestListCreateView(generics.ListCreateAPIView):
    serializer_class = LabTestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        medical_record_id = self.kwargs.get('medical_record_id')
        return LabTest.objects.filter(medical_record_id=medical_record_id)

    def perform_create(self, serializer):
        medical_record_id = self.kwargs.get('medical_record_id')
        serializer.save(medical_record_id=medical_record_id)

@api_view(['PATCH'])
@permission_classes([permissions.IsAuthenticated])
def update_lab_test_results_view(request, pk):
    """Update lab test results"""
    try:
        lab_test = LabTest.objects.get(pk=pk)
        serializer = LabTestSerializer(lab_test, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except LabTest.DoesNotExist:
        return Response({'error': 'Lab test not found'}, status=status.HTTP_404_NOT_FOUND)