from ..base_generator import BaseDataGenerator
import random
from datetime import timedelta

class DischargeSummaryGenerator(BaseDataGenerator):
    def __init__(self, seed: int = None):
        super().__init__(seed)
        self.admission_reasons = [
            'Chest pain', 'Shortness of breath', 'Abdominal pain',
            'Altered mental status', 'Fever', 'Syncope', 'Falls'
        ]
        self.discharge_conditions = [
            'Stable', 'Improved', 'Good', 'Fair', 'Satisfactory'
        ]
        self.medications = [
            'Lisinopril 10mg daily', 'Metformin 500mg twice daily',
            'Atorvastatin 20mg at bedtime', 'Aspirin 81mg daily',
            'Metoprolol 25mg twice daily', 'Furosemide 40mg daily'
        ]
    
    def generate_document(self) -> str:
        patient = self.generate_patient_info()
        provider = self.generate_provider_info()
        dates = self.generate_dates()
        
        admission_date = dates['visit_date']
        discharge_date = admission_date + timedelta(days=random.randint(1, 14))
        
        account_num = f"ACC{random.randint(1000000, 9999999)}"
        room_number = f"{random.randint(100, 999)}{random.choice(['A', 'B'])}"
        
        medications_list = random.sample(self.medications, k=random.randint(2, 4))
        
        report = f"""
DISCHARGE SUMMARY

Patient Information:
Name: {patient['first_name']} {patient['last_name']}
Date of Birth: {patient['dob'].strftime('%m/%d/%Y')}
Medical Record Number: {patient['mrn']}
Social Security Number: {patient['ssn']}
Phone: {patient['phone']}
Email: {patient['email']}
Address: {patient['address']}
Insurance ID: {patient['insurance_id']}
Account Number: {account_num}

Admission Information:
Admission Date: {admission_date.strftime('%m/%d/%Y %H:%M')}
Discharge Date: {discharge_date.strftime('%m/%d/%Y %H:%M')}
Length of Stay: {(discharge_date - admission_date).days} days
Room Number: {room_number}

Provider Information:
Attending Physician: {provider['doctor_name']}
NPI: {provider['npi']}
Department: {provider['department']}
Facility: {provider['facility']}

ADMISSION DIAGNOSIS:
{random.choice(self.admission_reasons)}

DISCHARGE DIAGNOSIS:
1. {random.choice(self.admission_reasons)} - resolved
2. {random.choice(['Hypertension', 'Diabetes mellitus type 2', 'Hyperlipidemia'])}

HOSPITAL COURSE:
The patient was admitted to {provider['department']} with {random.choice(self.admission_reasons).lower()}. 
During hospitalization, the patient was treated with {random.choice(['IV medications', 'oxygen therapy', 'cardiac monitoring', 'fluid management'])}. 
{random.choice([
    'Patient responded well to treatment with gradual improvement of symptoms.',
    'Serial laboratory studies showed improvement in clinical markers.',
    'Patient remained hemodynamically stable throughout admission.',
    'Multidisciplinary team approach was utilized for optimal care.'
])}

DISCHARGE MEDICATIONS:
"""
        
        for i, med in enumerate(medications_list, 1):
            report += f"{i}. {med}\n"
        
        report += f"""
DISCHARGE INSTRUCTIONS:
1. Follow up with primary care physician in 1-2 weeks
2. Take medications as prescribed
3. Return to ED if symptoms worsen
4. Activity as tolerated
5. Diet as tolerated

DISCHARGE CONDITION: {random.choice(self.discharge_conditions)}

FOLLOW-UP APPOINTMENTS:
- Primary Care: To be scheduled within 1-2 weeks
- Specialist: {random.choice(['Cardiology', 'Endocrinology', 'Pulmonology'])} if indicated

Dictated by: {provider['doctor_name']}
Date: {discharge_date.strftime('%m/%d/%Y %H:%M')}
Electronically signed: {discharge_date.strftime('%m/%d/%Y %H:%M')}
"""
        return report.strip()