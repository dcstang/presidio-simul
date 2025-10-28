from ..base_generator import BaseDataGenerator
import random

class DiagnosisReportGenerator(BaseDataGenerator):
    def __init__(self, seed: int = None):
        super().__init__(seed)
        self.icd_codes = {
            'I21.9': 'Acute myocardial infarction, unspecified',
            'E11.9': 'Type 2 diabetes mellitus without complications',
            'J44.1': 'Chronic obstructive pulmonary disease with acute exacerbation',
            'N18.3': 'Chronic kidney disease, stage 3',
            'C78.00': 'Secondary malignant neoplasm of unspecified lung',
            'F32.9': 'Major depressive disorder, single episode, unspecified',
            'M79.3': 'Panniculitis, unspecified'
        }
        
        self.procedures = {
            '93010': 'Electrocardiogram, routine ECG with at least 12 leads',
            '71020': 'Radiologic examination, chest, 2 views',
            '80053': 'Comprehensive metabolic panel',
            '85025': 'Blood count; complete (CBC), automated',
            '36415': 'Collection of venous blood by venipuncture'
        }
    
    def generate_document(self, primary_diagnosis: str = None) -> str:
        patient = self.generate_patient_info()
        provider = self.generate_provider_info()
        dates = self.generate_dates()
        
        if not primary_diagnosis:
            icd_code, diagnosis = random.choice(list(self.icd_codes.items()))
        else:
            diagnosis = primary_diagnosis
            icd_code = random.choice(list(self.icd_codes.keys()))
        
        procedures = random.sample(list(self.procedures.items()), k=random.randint(1, 3))
        
        report = f"""
DIAGNOSTIC REPORT

Patient Information:
Name: {patient['first_name']} {patient['last_name']}
Date of Birth: {patient['dob'].strftime('%m/%d/%Y')}
Medical Record Number: {patient['mrn']}
Social Security Number: {patient['ssn']}
Phone Number: {patient['phone']}
Email: {patient['email']}
Address: {patient['address']}
Insurance ID: {patient['insurance_id']}

Provider Information:
Attending Physician: {provider['doctor_name']}
NPI: {provider['npi']}
Department: {provider['department']}
Facility: {provider['facility']}
Provider Phone: {provider['phone']}

Visit Information:
Date of Service: {dates['visit_date'].strftime('%m/%d/%Y')}
Report Date: {dates['report_date'].strftime('%m/%d/%Y')}

PRIMARY DIAGNOSIS:
{icd_code} - {diagnosis}

SECONDARY DIAGNOSES:
{random.choice(list(self.icd_codes.keys()))} - {random.choice(list(self.icd_codes.values()))}

PROCEDURES PERFORMED:
"""
        
        for proc_code, proc_desc in procedures:
            report += f"{proc_code} - {proc_desc}\n"
        
        report += f"""
CLINICAL ASSESSMENT:
Patient presents with {diagnosis.lower()}. {random.choice([
    'Symptoms are well-controlled with current treatment plan.',
    'Recommending medication adjustment and follow-up in 2 weeks.',
    'Patient education provided regarding condition management.',
    'Referral to specialist recommended for further evaluation.'
])}

PLAN:
{random.choice([
    'Continue current medications and lifestyle modifications.',
    'Schedule follow-up appointment in 3 months.',
    'Laboratory studies ordered to monitor progress.',
    'Patient advised to return if symptoms worsen.'
])}

Provider: {provider['doctor_name']}
Date Signed: {dates['report_date'].strftime('%m/%d/%Y %H:%M')}
"""
        return report.strip()