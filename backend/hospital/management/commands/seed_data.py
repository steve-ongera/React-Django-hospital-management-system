# generate_kenyan_hospital_data.py
import os
import django
import random
from datetime import datetime, timedelta, date
from django.utils import timezone



from django.contrib.auth.hashers import make_password
from hospital.models import User, Department, Doctor, DoctorSchedule, Patient, Appointment, MedicalRecord, Prescription, LabTest

# Kenyan-specific data
KENYAN_FIRST_NAMES = {
    'M': ['John', 'James', 'David', 'Joseph', 'Peter', 'Paul', 'Michael', 'Stephen', 'Robert', 'William',
          'Daniel', 'Thomas', 'Kennedy', 'Brian', 'Kevin', 'Eric', 'Simon', 'Charles', 'Anthony', 'Martin',
          'Francis', 'Samson', 'Elijah', 'Isaac', 'Moses', 'Benjamin', 'Samuel', 'Patrick', 'George', 'Victor'],
    'F': ['Mary', 'Grace', 'Faith', 'Joyce', 'Mercy', 'Ann', 'Jane', 'Alice', 'Susan', 'Margaret',
          'Esther', 'Sarah', 'Ruth', 'Elizabeth', 'Lucy', 'Rose', 'Caroline', 'Nancy', 'Irene', 'Agnes',
          'Dorcas', 'Priscilla', 'Beatrice', 'Lilian', 'Christine', 'Janet', 'Edith', 'Winnie', 'Eunice', 'Naomi']
}

KENYAN_LAST_NAMES = [
    'Mwangi', 'Maina', 'Kariuki', 'Kamau', 'Njoroge', 'Ochieng', 'Odhiambo', 'Omondi', 'Otieno', 'Owino',
    'Waweru', 'Ngugi', 'Kibet', 'Kipchoge', 'Korir', 'Kiplagat', 'Chebet', 'Jepkosgei', 'Komen', 'Rono',
    'Kiprop', 'Kiptoo', 'Kimani', 'Nyambura', 'Wanjiru', 'Njeri', 'Nyaguthii', 'Wambui', 'Wanjiku', 'Atieno'
]

KENYAN_TOWNS = [
    'Nairobi', 'Mombasa', 'Kisumu', 'Nakuru', 'Eldoret', 'Thika', 'Malindi', 'Kitale', 'Garissa', 'Kakamega',
    'Nyeri', 'Machakos', 'Meru', 'Lamu', 'Naivasha', 'Nanyuki', 'Kisii', 'Embu', 'Voi', 'Narok'
]

KENYAN_PHONE_PREFIXES = ['070', '071', '072', '073', '074', '075', '076', '077', '078', '079', '011', '010']

DEPARTMENTS = [
    ('Cardiology', 'Heart and cardiovascular system specialists'),
    ('Dermatology', 'Skin, hair, and nail specialists'),
    ('Emergency Medicine', 'Emergency care specialists'),
    ('Gastroenterology', 'Digestive system specialists'),
    ('General Medicine', 'General medical practitioners'),
    ('Neurology', 'Nervous system specialists'),
    ('Oncology', 'Cancer treatment specialists'),
    ('Orthopedics', 'Bone and joint specialists'),
    ('Pediatrics', 'Child healthcare specialists'),
    ('Psychiatry', 'Mental health specialists'),
    ('Radiology', 'Medical imaging specialists'),
    ('Surgery', 'Surgical procedure specialists'),
    ('Urology', 'Urinary system specialists')
]

COMMON_KENYAN_ALLERGIES = [
    'Dust', 'Pollen', 'Peanuts', 'Shellfish', 'Penicillin', 'Sulfa drugs', 'Latex', 'Bee stings', 'Eggs', 'Milk'
]

COMMON_MEDICATIONS = [
    ('Paracetamol', '500mg', '3 times daily', '7 days'),
    ('Amoxicillin', '500mg', '3 times daily', '7 days'),
    ('Ibuprofen', '400mg', '2 times daily', '5 days'),
    ('Coartem', '20/120mg', '2 times daily', '3 days'),
    ('Ventolin', '100mcg', 'As needed', '30 days'),
    ('Metformin', '500mg', '2 times daily', '30 days'),
    ('Lisinopril', '10mg', 'Once daily', '30 days'),
    ('Atorvastatin', '20mg', 'Once daily', '30 days'),
    ('Omeprazole', '20mg', 'Once daily', '30 days'),
    ('Salbutamol', '100mcg', 'As needed', '30 days')
]

COMMON_LAB_TESTS = [
    ('Complete Blood Count', 'Hematology', 'WBC: 4.5-11.0, RBC: 4.7-6.1, HGB: 14-18, HCT: 42-52%'),
    ('Malaria Test', 'Parasitology', 'Negative'),
    ('Typhoid Test', 'Serology', 'Negative'),
    ('HIV Test', 'Serology', 'Negative'),
    ('Urinalysis', 'Clinical Chemistry', 'Color: Yellow, Appearance: Clear, pH: 4.5-8.0'),
    ('Blood Sugar', 'Clinical Chemistry', 'Fasting: 70-100 mg/dL, Random: <140 mg/dL'),
    ('Liver Function Tests', 'Clinical Chemistry', 'ALT: 7-56 U/L, AST: 5-40 U/L, ALP: 44-147 U/L'),
    ('Kidney Function Tests', 'Clinical Chemistry', 'Creatinine: 0.6-1.2 mg/dL, Urea: 7-20 mg/dL'),
    ('Lipid Profile', 'Clinical Chemistry', 'Cholesterol: <200 mg/dL, Triglycerides: <150 mg/dL'),
    ('COVID-19 PCR', 'Molecular Biology', 'Negative')
]

def generate_kenyan_phone():
    prefix = random.choice(KENYAN_PHONE_PREFIXES)
    number = ''.join([str(random.randint(0, 9)) for _ in range(7)])
    return f"{prefix}{number}"

def generate_patient_id():
    year = datetime.now().year
    sequence = random.randint(1000, 9999)
    return f"PAT{year}{sequence}"

def generate_medical_license():
    return f"ML{random.randint(10000, 99999)}"

def create_users(user_type, count, gender=None):
    users = []
    for i in range(count):
        if gender:
            first_name = random.choice(KENYAN_FIRST_NAMES[gender])
        else:
            gender = random.choice(['M', 'F'])
            first_name = random.choice(KENYAN_FIRST_NAMES[gender])
            
        last_name = random.choice(KENYAN_LAST_NAMES)
        username = f"{first_name.lower()}.{last_name.lower()}{i}"
        email = f"{username}@example.com"
        
        user = User(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            user_type=user_type,
            phone_number=generate_kenyan_phone(),
            address=f"{random.randint(1, 100)} {random.choice(['Street', 'Road', 'Avenue'])} {random.choice(KENYAN_TOWNS)}",
            date_of_birth=date(1950, 1, 1) + timedelta(days=random.randint(0, 20000)),
            password=make_password('password123')
        )
        users.append(user)
    
    User.objects.bulk_create(users)
    return users

def create_departments():
    departments = []
    for name, description in DEPARTMENTS:
        dept = Department(
            name=name,
            description=description,
            phone_number=generate_kenyan_phone(),
            email=f"{name.lower().replace(' ', '_')}@hospital.co.ke",
            location=f"Building {random.randint(1, 5)}, Floor {random.randint(1, 3)}"
        )
        departments.append(dept)
    
    Department.objects.bulk_create(departments)
    return departments

def create_doctors(departments, count=20):
    # Create doctor users
    doctor_users = create_users('doctor', count)
    
    doctors = []
    for user in doctor_users:
        specialization = random.choice([spec[0] for spec in Doctor.SPECIALIZATIONS])
        department = random.choice(departments)
        
        doctor = Doctor(
            user=user,
            medical_license_number=generate_medical_license(),
            specialization=specialization,
            department=department,
            years_of_experience=random.randint(1, 30),
            education=f"MBChB, University of {random.choice(['Nairobi', 'Kenyatta', 'Moi', 'Egerton'])}",
            consultation_fee=random.randint(500, 3000),
            is_available=random.choice([True, False]),
            room_number=f"RM{random.randint(100, 500)}"
        )
        doctors.append(doctor)
    
    Doctor.objects.bulk_create(doctors)
    return doctors

def create_doctor_schedules(doctors):
    schedules = []
    for doctor in doctors:
        for day in range(7):  # All days of the week
            if random.random() > 0.3:  # 70% chance of working this day
                start_hour = random.choice([8, 9, 10])
                schedule = DoctorSchedule(
                    doctor=doctor,
                    day_of_week=day,
                    start_time=timezone.make_aware(datetime(2023, 1, 1, start_hour, 0)),
                    end_time=timezone.make_aware(datetime(2023, 1, 1, start_hour + 8, 0)),
                    is_available=True
                )
                schedules.append(schedule)
    
    DoctorSchedule.objects.bulk_create(schedules)
    return schedules

def create_patients(count=50):
    # Create patient users
    patient_users = create_users('patient', count)
    
    patients = []
    for user in patient_users:
        gender = 'M' if user.first_name in KENYAN_FIRST_NAMES['M'] else 'F'
        
        patient = Patient(
            user=user,
            patient_id=generate_patient_id(),
            gender=gender,
            blood_group=random.choice([bg[0] for bg in Patient.BLOOD_GROUP_CHOICES]),
            emergency_contact_name=f"{random.choice(KENYAN_FIRST_NAMES['M' if gender == 'F' else 'F'])} {random.choice(KENYAN_LAST_NAMES)}",
            emergency_contact_phone=generate_kenyan_phone(),
            medical_history=random.choice(['Hypertension', 'Diabetes', 'Asthma', 'None', 'HIV', 'Epilepsy', 'Ulcers']),
            allergies=', '.join(random.sample(COMMON_KENYAN_ALLERGIES, random.randint(0, 3))),
            insurance_provider=random.choice(['NHIF', 'Jubilee', 'AAR', 'Britam', 'CIC', 'None']),
            insurance_policy_number=f"INS{random.randint(10000, 99999)}" if random.random() > 0.3 else None
        )
        patients.append(patient)
    
    Patient.objects.bulk_create(patients)
    return patients

def create_appointments(patients, doctors, count=100):
    appointments = []
    for _ in range(count):
        patient = random.choice(patients)
        doctor = random.choice(doctors)
        
        # Generate a random date in the past year
        appointment_date = date.today() - timedelta(days=random.randint(1, 365))
        
        # Generate a random time during working hours
        hour = random.randint(8, 16)
        minute = random.choice([0, 15, 30, 45])
        appointment_time = timezone.make_aware(datetime.combine(appointment_date, datetime.min.time())).replace(hour=hour, minute=minute)
        
        appointment = Appointment(
            patient=patient,
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            appointment_type=random.choice([apt[0] for apt in Appointment.APPOINTMENT_TYPES]),
            status=random.choice([status[0] for status in Appointment.STATUS_CHOICES]),
            reason_for_visit=random.choice([
                'Fever and headache', 'Chest pain', 'Abdominal pain', 'Routine checkup',
                'Follow-up visit', 'Back pain', 'Cough and cold', 'Skin rash', 'Eye problem'
            ]),
            notes=random.choice(['', 'Patient requested follow-up', 'Referred to specialist', 'Lab tests ordered']),
            duration_minutes=random.choice([15, 30, 45, 60])
        )
        appointments.append(appointment)
    
    Appointment.objects.bulk_create(appointments)
    return appointments

def create_medical_records(appointments, count=80):
    medical_records = []
    completed_appointments = [apt for apt in appointments if apt.status in ['completed', 'in_progress']]
    
    for appointment in random.sample(completed_appointments, min(count, len(completed_appointments))):
        visit_date = appointment.appointment_date
        
        medical_record = MedicalRecord(
            patient=appointment.patient,
            doctor=appointment.doctor,
            appointment=appointment,
            visit_date=timezone.make_aware(datetime.combine(visit_date, datetime.min.time())),
            chief_complaint=appointment.reason_for_visit,
            diagnosis=random.choice([
                'Malaria', 'Typhoid', 'Common cold', 'Hypertension', 'Diabetes', 
                'Urinary tract infection', 'Pneumonia', 'Gastritis', 'Migraine'
            ]),
            symptoms=random.choice(['Fever', 'Headache', 'Cough', 'Nausea', 'Dizziness', 'Fatigue']),
            treatment_plan=random.choice([
                'Medication and rest', 'Further tests needed', 'Referral to specialist',
                'Surgery recommended', 'Physical therapy'
            ]),
            medications=', '.join([med[0] for med in random.sample(COMMON_MEDICATIONS, random.randint(1, 3))]),
            vital_signs={
                'blood_pressure': f"{random.randint(110, 140)}/{random.randint(70, 90)}",
                'pulse': random.randint(60, 100),
                'temperature': round(random.uniform(36.5, 38.5), 1),
                'respiratory_rate': random.randint(12, 20)
            }
        )
        medical_records.append(medical_record)
    
    MedicalRecord.objects.bulk_create(medical_records)
    return medical_records

def create_prescriptions(medical_records):
    prescriptions = []
    for record in medical_records:
        for _ in range(random.randint(1, 3)):
            medication = random.choice(COMMON_MEDICATIONS)
            prescription = Prescription(
                medical_record=record,
                medication_name=medication[0],
                dosage=medication[1],
                frequency=medication[2],
                duration=medication[3],
                instructions=random.choice(['Take with food', 'Take before meals', 'Take at bedtime', ''])
            )
            prescriptions.append(prescription)
    
    Prescription.objects.bulk_create(prescriptions)
    return prescriptions

def create_lab_tests(medical_records):
    lab_tests = []
    for record in medical_records:
        if random.random() > 0.5:  # 50% chance of lab tests
            test = random.choice(COMMON_LAB_TESTS)
            ordered_date = record.visit_date
            completion_date = ordered_date + timedelta(days=random.randint(1, 3))
            
            lab_test = LabTest(
                medical_record=record,
                test_name=test[0],
                test_type=test[1],
                ordered_date=ordered_date,
                completion_date=completion_date if random.random() > 0.2 else None,
                status=random.choice(['completed', 'in_progress', 'ordered']),
                results=random.choice(['Normal', 'Abnormal', 'Positive', 'Negative']),
                normal_range=test[2]
            )
            lab_tests.append(lab_test)
    
    LabTest.objects.bulk_create(lab_tests)
    return lab_tests

def create_other_staff():
    # Create admin users
    create_users('admin', 3)
    
    # Create nurse users
    create_users('nurse', 10)
    
    # Create receptionist users
    create_users('receptionist', 5)

def main():
    print("Starting to generate Kenyan hospital data...")
    
    # Create departments
    print("Creating departments...")
    departments = create_departments()
    
    # Create doctors and their schedules
    print("Creating doctors...")
    doctors = create_doctors(departments, count=15)
    print("Creating doctor schedules...")
    create_doctor_schedules(doctors)
    
    # Create patients
    print("Creating patients...")
    patients = create_patients(count=100)
    
    # Create appointments
    print("Creating appointments...")
    appointments = create_appointments(patients, doctors, count=200)
    
    # Create medical records
    print("Creating medical records...")
    medical_records = create_medical_records(appointments, count=150)
    
    # Create prescriptions
    print("Creating prescriptions...")
    create_prescriptions(medical_records)
    
    # Create lab tests
    print("Creating lab tests...")
    create_lab_tests(medical_records)
    
    # Create other staff
    print("Creating other staff...")
    create_other_staff()
    
    # Set department heads
    print("Setting department heads...")
    for department in departments:
        department_doctors = [doc for doc in doctors if doc.department == department]
        if department_doctors:
            department.head_of_department = random.choice(department_doctors)
            department.save()
    
    print("Data generation completed successfully!")

if __name__ == "__main__":
    main()