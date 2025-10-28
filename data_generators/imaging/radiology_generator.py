from ..base_generator import BaseDataGenerator
import random
from datetime import datetime

class RadiologyReportGenerator(BaseDataGenerator):
    def __init__(self, seed: int = None):
        super().__init__(seed)
        self.modalities = ['CT', 'MRI', 'X-Ray', 'Ultrasound', 'PET']
        self.body_parts = ['chest', 'abdomen', 'pelvis', 'head', 'spine', 'extremities']
        self.findings = [
            'Normal appearing structures',
            'Mild degenerative changes',
            'Small nodule measuring {size}mm',
            'Fluid collection in the {location}',
            'Enhancement pattern consistent with {condition}',
            'No acute abnormalities detected'
        ]
    
    def generate_document(self, modality: str = None, body_part: str = None) -> str:
        patient = self.generate_patient_info()
        provider = self.generate_provider_info()
        dates = self.generate_dates()
        
        modality = modality or random.choice(self.modalities)
        body_part = body_part or random.choice(self.body_parts)
        
        accession = f"ACC{random.randint(1000000, 9999999)}"
        
        findings_text = random.choice(self.findings)
        if '{size}' in findings_text:
            findings_text = findings_text.format(size=random.randint(3, 25))
        if '{location}' in findings_text:
            findings_text = findings_text.format(location=random.choice(['right lower lobe', 'left upper quadrant', 'posterior fossa']))
        if '{condition}' in findings_text:
            findings_text = findings_text.format(condition=random.choice(['inflammation', 'enhancement', 'vascular malformation']))
        
        report = f"""
RADIOLOGY REPORT

Patient: {patient['last_name']}, {patient['first_name']}
DOB: {patient['dob'].strftime('%m/%d/%Y')}
MRN: {patient['mrn']}
SSN: {patient['ssn']}
Phone: {patient['phone']}
Address: {patient['address']}

Ordering Provider: {provider['doctor_name']}
NPI: {provider['npi']}
Department: {provider['department']}
Facility: {provider['facility']}

Exam Date: {dates['visit_date'].strftime('%m/%d/%Y %H:%M')}
Report Date: {dates['report_date'].strftime('%m/%d/%Y %H:%M')}
Accession: {accession}

EXAM: {modality} {body_part.upper()}

CLINICAL HISTORY:
{random.choice(['Chest pain', 'Shortness of breath', 'Abdominal pain', 'Headache', 'Back pain'])}

TECHNIQUE:
{modality} examination of the {body_part} was performed {"with and without contrast" if random.choice([True, False]) else "without contrast"}.

FINDINGS:
{findings_text}

IMPRESSION:
{random.choice(['No acute findings', 'Recommend clinical correlation', 'Follow-up in 6 months recommended', 'Findings consistent with clinical history'])}

Electronically signed by: {provider['doctor_name']}
Date: {dates['report_date'].strftime('%m/%d/%Y %H:%M')}
"""
        return report.strip()