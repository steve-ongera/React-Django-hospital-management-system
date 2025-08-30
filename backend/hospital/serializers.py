#serializers.py

# hospital app serializers.py
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                 'user_type', 'phone_number', 'address', 'date_of_birth', 
                 'profile_picture', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 
                 'first_name', 'last_name', 'user_type', 'phone_number', 
                 'address', 'date_of_birth']

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Passwords don't match")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create(**validated_data)
        user.set_password(password)
        user.save()
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError('Invalid credentials')
            if not user.is_active:
                raise serializers.ValidationError('Account is disabled')
            attrs['user'] = user
            return attrs
        else:
            raise serializers.ValidationError('Must include username and password')


# apps/departments/serializers.py
from rest_framework import serializers
from .models import Department

class DepartmentSerializer(serializers.ModelSerializer):
    head_of_department_name = serializers.CharField(
        source='head_of_department.user.get_full_name', 
        read_only=True
    )
    doctor_count = serializers.SerializerMethodField()

    class Meta:
        model = Department
        fields = ['id', 'name', 'description', 'head_of_department', 
                 'head_of_department_name', 'phone_number', 'email', 
                 'location', 'doctor_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_doctor_count(self, obj):
        return obj.doctor_set.count()


# apps/doctors/serializers.py
from rest_framework import serializers
from .models import Doctor, DoctorSchedule
from   hospital.serializers import UserSerializer
from   hospital.serializers import DepartmentSerializer

class DoctorScheduleSerializer(serializers.ModelSerializer):
    day_name = serializers.CharField(source='get_day_of_week_display', read_only=True)

    class Meta:
        model = DoctorSchedule
        fields = ['id', 'day_of_week', 'day_name', 'start_time', 'end_time', 'is_available']

class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)
    specialization_display = serializers.CharField(source='get_specialization_display', read_only=True)
    schedules = DoctorScheduleSerializer(many=True, read_only=True)
    full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = Doctor
        fields = ['id', 'user', 'full_name', 'medical_license_number', 
                 'specialization', 'specialization_display', 'department', 
                 'department_name', 'years_of_experience', 'education', 
                 'consultation_fee', 'is_available', 'room_number', 
                 'schedules', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class DoctorCreateSerializer(serializers.ModelSerializer):
    user_data = UserSerializer()
    schedules_data = DoctorScheduleSerializer(many=True, required=False)

    class Meta:
        model = Doctor
        fields = ['user_data', 'medical_license_number', 'specialization', 
                 'department', 'years_of_experience', 'education', 
                 'consultation_fee', 'room_number', 'schedules_data']

    def create(self, validated_data):
        user_data = validated_data.pop('user_data')
        schedules_data = validated_data.pop('schedules_data', [])
        
        # Create user
        user_data['user_type'] = 'doctor'
        user = UserSerializer().create(user_data)
        
        # Create doctor
        doctor = Doctor.objects.create(user=user, **validated_data)
        
        # Create schedules
        for schedule_data in schedules_data:
            DoctorSchedule.objects.create(doctor=doctor, **schedule_data)
        
        return doctor


# apps/patients/serializers.py
from rest_framework import serializers
from .models import Patient
from   hospital.serializers import UserSerializer

class PatientSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    gender_display = serializers.CharField(source='get_gender_display', read_only=True)
    blood_group_display = serializers.CharField(source='get_blood_group_display', read_only=True)
    age = serializers.SerializerMethodField()

    class Meta:
        model = Patient
        fields = ['id', 'user', 'full_name', 'patient_id', 'gender', 
                 'gender_display', 'blood_group', 'blood_group_display', 
                 'emergency_contact_name', 'emergency_contact_phone', 
                 'medical_history', 'allergies', 'insurance_provider', 
                 'insurance_policy_number', 'age', 'created_at', 'updated_at']
        read_only_fields = ['id', 'patient_id', 'created_at', 'updated_at']

    def get_age(self, obj):
        if obj.user.date_of_birth:
            from datetime import date
            today = date.today()
            return today.year - obj.user.date_of_birth.year - (
                (today.month, today.day) < (obj.user.date_of_birth.month, obj.user.date_of_birth.day)
            )
        return None

class PatientCreateSerializer(serializers.ModelSerializer):
    user_data = UserSerializer()

    class Meta:
        model = Patient
        fields = ['user_data', 'gender', 'blood_group', 'emergency_contact_name', 
                 'emergency_contact_phone', 'medical_history', 'allergies', 
                 'insurance_provider', 'insurance_policy_number']

    def create(self, validated_data):
        user_data = validated_data.pop('user_data')
        
        # Create user
        user_data['user_type'] = 'patient'
        user = UserSerializer().create(user_data)
        
        # Generate patient ID
        import uuid
        from django.conf import settings
        prefix = getattr(settings, 'PATIENT_ID_PREFIX', 'HOS')
        patient_id = f"{prefix}{str(uuid.uuid4().int)[:6]}"
        
        # Create patient
        patient = Patient.objects.create(
            user=user, 
            patient_id=patient_id, 
            **validated_data
        )
        
        return patient


# apps/appointments/serializers.py
from rest_framework import serializers
from .models import Appointment
from   hospital.serializers import PatientSerializer
from   hospital.serializers import DoctorSerializer

class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.user.get_full_name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.get_specialization_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    appointment_type_display = serializers.CharField(source='get_appointment_type_display', read_only=True)

    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'patient_name', 'patient_id', 'doctor', 
                 'doctor_name', 'doctor_specialization', 'appointment_date', 
                 'appointment_time', 'appointment_type', 'appointment_type_display', 
                 'status', 'status_display', 'reason_for_visit', 'notes', 
                 'duration_minutes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate(self, attrs):
        # Check if doctor is available at the requested time
        from datetime import datetime, time
        appointment_datetime = datetime.combine(
            attrs['appointment_date'], 
            attrs['appointment_time']
        )
        
        # Check for conflicting appointments
        conflicts = Appointment.objects.filter(
            doctor=attrs['doctor'],
            appointment_date=attrs['appointment_date'],
            appointment_time=attrs['appointment_time']
        ).exclude(status='cancelled')
        
        if self.instance:
            conflicts = conflicts.exclude(id=self.instance.id)
        
        if conflicts.exists():
            raise serializers.ValidationError(
                "Doctor is not available at this time slot"
            )
        
        return attrs

class AppointmentDetailSerializer(AppointmentSerializer):
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)


# apps/medical_records/serializers.py
from rest_framework import serializers
from .models import MedicalRecord, Prescription, LabTest

class PrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescription
        fields = ['id', 'medication_name', 'dosage', 'frequency', 
                 'duration', 'instructions', 'created_at']
        read_only_fields = ['id', 'created_at']

class LabTestSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = LabTest
        fields = ['id', 'test_name', 'test_type', 'ordered_date', 
                 'completion_date', 'status', 'status_display', 'results', 
                 'normal_range', 'technician_notes']
        read_only_fields = ['id', 'ordered_date']

class MedicalRecordSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.user.get_full_name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    patient_id = serializers.CharField(source='patient.patient_id', read_only=True)
    prescriptions = PrescriptionSerializer(many=True, read_only=True)
    lab_tests = LabTestSerializer(many=True, read_only=True)

    class Meta:
        model = MedicalRecord
        fields = ['id', 'patient', 'patient_name', 'patient_id', 'doctor', 
                 'doctor_name', 'appointment', 'visit_date', 'chief_complaint', 
                 'diagnosis', 'symptoms', 'treatment_plan', 'medications', 
                 'lab_results', 'follow_up_instructions', 'next_visit_date', 
                 'vital_signs', 'prescriptions', 'lab_tests', 'created_at', 
                 'updated_at']
        read_only_fields = ['id', 'visit_date', 'created_at', 'updated_at']

class MedicalRecordCreateSerializer(serializers.ModelSerializer):
    prescriptions_data = PrescriptionSerializer(many=True, required=False)
    lab_tests_data = LabTestSerializer(many=True, required=False)

    class Meta:
        model = MedicalRecord
        fields = ['patient', 'doctor', 'appointment', 'chief_complaint', 
                 'diagnosis', 'symptoms', 'treatment_plan', 'medications', 
                 'lab_results', 'follow_up_instructions', 'next_visit_date', 
                 'vital_signs', 'prescriptions_data', 'lab_tests_data']

    def create(self, validated_data):
        prescriptions_data = validated_data.pop('prescriptions_data', [])
        lab_tests_data = validated_data.pop('lab_tests_data', [])
        
        medical_record = MedicalRecord.objects.create(**validated_data)
        
        # Create prescriptions
        for prescription_data in prescriptions_data:
            Prescription.objects.create(
                medical_record=medical_record, 
                **prescription_data
            )
        
        # Create lab tests
        for lab_test_data in lab_tests_data:
            LabTest.objects.create(
                medical_record=medical_record, 
                **lab_test_data
            )
        
        return medical_record