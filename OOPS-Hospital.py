'''
Class: Patient
-patientId - object instance
-name - object instance
-age - object instance
-disease - object instance
-admit() - abstract methods
-discharge() - abstract methods
-total_patients - class variable

-get_ddetails() - instance method
-is_valid_age() - static method
-total_patients() - class method

Class: InPatient

hospital name - class instance

'''
from abc import ABC, abstractmethod
class Patient(ABC): #ABC since it is an abstract class
    hospital_name="Yashoda Hospital" #This will be a class level variable
    total_patient=0
    def __init__(self,patientID,name,age,disease):
        self.patientID=patientID
        self.name=name
        self.age=age
        self.disease=disease
        Patient.total_patient+=1
    @abstractmethod
    def admit(self):
        pass
    @abstractmethod
    def discharge(self):
        pass
    def get_details(self):
        print(f"The Patient's Name is: {self.patientID, self.name} who is: {self.age} years old and has {self.disease} disease")
    @classmethod
    def total_patients(cls):
        print(f"The Total No. of Patients is:{cls.total_patient}")
    @staticmethod
    def is_valid_age():
        print("The Patient's Age is Valid only if it is 18 or more!")

class inPatient(Patient):
    def __init__(self, patientID, name, age, disease,admitTime,dischargeTime):
        super().__init__(patientID, name, age, disease)
        self.admitTime=admitTime
        self.dischargeTime=dischargeTime
        #Now making Concrete Methods out of Abstract Methods-Implementation
    def admit(self):
        return self.admitTime
        # self.discharge=dischargeTime
    def discharge(self):
        return self.dischargeTime
    
if __name__=="__main__":
    p1=inPatient(1,"Noob",100,"Typhoid","12am","Passed Away")
    p2=inPatient(2,"Pro",21,"Fever","2pm","2:01pm")
    p3=inPatient(3,"Legend",18,"Jaundice","4pm","9pm")

    p1.get_details()
    p2.get_details()
    p3.get_details()

    print(Patient.hospital_name)
    Patient.total_patients()

    print(f"The Admit Time is: {p1.admit()} and the Discharge Time is: {p1.discharge()}")
    print(f"The Admit Time is: {p2.admit()} and the Discharge Time is: {p2.discharge()}")
    print(f"The Admit Time is: {p3.admit()} and the Discharge Time is: {p3.discharge()}")
    Patient.total_patients()
