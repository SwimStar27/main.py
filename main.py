class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.history = []

class Doctor:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty
        self.appointments = []

class Appointment:
    def __init__(self, patient, doctor, time):
        self.patient = patient
        self.doctor = doctor
        self.time = time

class Hospital:
    def __init__(self, name):
        self.name = name
        self.patients = []
        self.doctors = []
        self.appointments = []

    def add_patient(self, patient):
        self.patients.append(patient)
        print("Added Patient Name: " + self.name)

    def add_doctor(self, doctor):
        self.doctors.append(doctor)
        print("Added doctor: Dr." + doctor.name + doctor.specialty)

    def book_appointment(self, patient, doctor, time):
        if time in doctor.appointments:
            print("Sorry, the doctor you have selected is unavailable at the selected time.")
        else:
            appt = Appointment(patient, doctor, time)
            self.appointments.append(appt)
            doctor.appointments.append(time)
            patient.history.append(appt)

    def show_history(self, patient):
        if not patient.history:
            print("No appointments yet.")
        else:
            for appt in patient.history:


d1 = label("Smith", "Cardiologist")
d2 = Doctor("Adams", "Pediatrician")
p1 = Patient("Alice", 30)
p2 = Patient("Bob", 45)

hospital.add_doctor(d1)
hospital.add_doctor(d2)
hospital.add_patient(p1)
hospital.add_patient(p2)

hospital.book_appointment(p1, d1, "10:00 AM")
hospital.book_appointment(p2, d1, "10:00 AM") 
hospital.book_appointment(p2, d2, "11:00 AM")

hospital.show_history(p1)
hospital.show_history(p2)
