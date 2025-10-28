from abc import ABC, abstractmethod
from faker import Faker
import faker_biology
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any

class BaseDataGenerator(ABC):
    def __init__(self, seed: int = None):
        if seed:
            Faker.seed(seed)
            random.seed(seed)
        
        self.fake = Faker('en_US')
        self.fake.add_provider(faker_biology.BioProvider)
        
    def generate_patient_info(self) -> Dict[str, Any]:
        return {
            'first_name': self.fake.first_name(),
            'last_name': self.fake.last_name(),
            'mrn': f"MRN{random.randint(100000, 999999)}",
            'dob': self.fake.date_of_birth(minimum_age=18, maximum_age=95),
            'ssn': self.fake.ssn(),
            'phone': self.fake.phone_number(),
            'email': self.fake.email(),
            'address': self.fake.address(),
            'insurance_id': f"INS{random.randint(1000000, 9999999)}",
        }
    
    def generate_provider_info(self) -> Dict[str, Any]:
        return {
            'doctor_name': f"Dr. {self.fake.first_name()} {self.fake.last_name()}",
            'npi': f"NPI{random.randint(1000000000, 9999999999)}",
            'facility': self.fake.company() + " Medical Center",
            'department': random.choice(['Cardiology', 'Oncology', 'Radiology', 'Pathology', 'Emergency Medicine']),
            'phone': self.fake.phone_number(),
        }
    
    def generate_dates(self) -> Dict[str, datetime]:
        visit_date = self.fake.date_time_between(start_date='-2y', end_date='now')
        return {
            'visit_date': visit_date,
            'report_date': visit_date + timedelta(hours=random.randint(1, 72)),
        }
    
    @abstractmethod
    def generate_document(self, **kwargs) -> str:
        pass
    
    def generate_multiple_documents(self, count: int, **kwargs) -> List[str]:
        return [self.generate_document(**kwargs) for _ in range(count)]