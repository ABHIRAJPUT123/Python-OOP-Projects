# Class 1
class PatientInfo:

    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Class 2
class MedicalHistory:

    # Constructor
    def __init__(self, disease):
        self.disease = disease


# Multiple Inheritance
class PatientRecord(PatientInfo, MedicalHistory):

    # Constructor
    def __init__(self, name, age, disease, treatment):

        # Calling Constructors
        PatientInfo.__init__(self, name, age)
        MedicalHistory.__init__(self, disease)

        # Encapsulation (Private Variable)
        self.__treatment = treatment

    # Method to Display Records
    def display_record(self):
        print("Patient Name =", self.name)
        print("Age =", self.age)
        print("Previous Disease =", self.disease)
        print("Current Treatment =", self.__treatment)

    # Getter Method
    def get_treatment(self):
        return self.__treatment


# Creating Object
p1 = PatientRecord("Arjun", 21, "Fever", "Medicines")

# Displaying Record
print("----- Patient Record -----")
p1.display_record()