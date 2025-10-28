from ..base_generator import BaseDataGenerator
import random

class LabResultGenerator(BaseDataGenerator):
    def __init__(self, seed: int = None):
        super().__init__(seed)
        self.lab_tests = {
            'Complete Blood Count': {
                'WBC': {'value': lambda: round(random.uniform(4.5, 11.0), 1), 'unit': '10³/μL', 'range': '4.5-11.0'},
                'RBC': {'value': lambda: round(random.uniform(4.2, 5.4), 2), 'unit': '10⁶/μL', 'range': '4.2-5.4'},
                'Hemoglobin': {'value': lambda: round(random.uniform(12.0, 16.0), 1), 'unit': 'g/dL', 'range': '12.0-16.0'},
                'Hematocrit': {'value': lambda: round(random.uniform(36.0, 48.0), 1), 'unit': '%', 'range': '36.0-48.0'},
                'Platelet Count': {'value': lambda: random.randint(150, 450), 'unit': '10³/μL', 'range': '150-450'}
            },
            'Basic Metabolic Panel': {
                'Glucose': {'value': lambda: random.randint(70, 140), 'unit': 'mg/dL', 'range': '70-100'},
                'Sodium': {'value': lambda: random.randint(135, 145), 'unit': 'mEq/L', 'range': '135-145'},
                'Potassium': {'value': lambda: round(random.uniform(3.5, 5.0), 1), 'unit': 'mEq/L', 'range': '3.5-5.0'},
                'Chloride': {'value': lambda: random.randint(98, 107), 'unit': 'mEq/L', 'range': '98-107'},
                'BUN': {'value': lambda: random.randint(7, 25), 'unit': 'mg/dL', 'range': '7-25'},
                'Creatinine': {'value': lambda: round(random.uniform(0.6, 1.4), 2), 'unit': 'mg/dL', 'range': '0.6-1.4'}
            },
            'Lipid Panel': {
                'Total Cholesterol': {'value': lambda: random.randint(150, 300), 'unit': 'mg/dL', 'range': '<200'},
                'HDL': {'value': lambda: random.randint(30, 80), 'unit': 'mg/dL', 'range': '>40'},
                'LDL': {'value': lambda: random.randint(70, 200), 'unit': 'mg/dL', 'range': '<100'},
                'Triglycerides': {'value': lambda: random.randint(50, 400), 'unit': 'mg/dL', 'range': '<150'}
            }
        }
    
    def generate_document(self, panel_name: str = None) -> str:
        patient = self.generate_patient_info()
        provider = self.generate_provider_info()
        dates = self.generate_dates()
        
        panel_name = panel_name or random.choice(list(self.lab_tests.keys()))
        tests = self.lab_tests[panel_name]
        
        specimen_id = f"SPEC{random.randint(100000, 999999)}"
        
        report = f"""
LABORATORY REPORT

Patient Information:
Name: {patient['last_name']}, {patient['first_name']}
Date of Birth: {patient['dob'].strftime('%m/%d/%Y')}
MRN: {patient['mrn']}
SSN: {patient['ssn']}
Phone: {patient['phone']}
Address: {patient['address']}
Insurance: {patient['insurance_id']}

Provider Information:
Ordering Provider: {provider['doctor_name']}
NPI: {provider['npi']}
Department: {provider['department']}
Facility: {provider['facility']}

Collection Information:
Collection Date: {dates['visit_date'].strftime('%m/%d/%Y %H:%M')}
Received Date: {dates['visit_date'].strftime('%m/%d/%Y %H:%M')}
Report Date: {dates['report_date'].strftime('%m/%d/%Y %H:%M')}
Specimen ID: {specimen_id}
Specimen Type: Serum

TEST PANEL: {panel_name.upper()}

Results:
"""
        
        for test_name, test_info in tests.items():
            value = test_info['value']()
            unit = test_info['unit']
            ref_range = test_info['range']
            status = random.choice(['', 'H', 'L', '']) if random.random() > 0.8 else ''
            
            report += f"{test_name:<20} {value} {unit:<8} {status:<2} Ref: {ref_range}\n"
        
        report += f"""
Laboratory Director: Dr. {self.fake.first_name()} {self.fake.last_name()}, MD
Report electronically signed: {dates['report_date'].strftime('%m/%d/%Y %H:%M')}

CLIA Number: 12D1234567
Laboratory: {provider['facility']} Clinical Laboratory
Lab Phone: {self.fake.phone_number()}
"""
        return report.strip()