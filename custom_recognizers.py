from presidio_analyzer import Pattern, PatternRecognizer
from typing import List

class NPIRecognizer(PatternRecognizer):
    """Recognizer for National Provider Identifier (NPI) numbers"""
    
    PATTERNS = [
        Pattern("NPI Pattern", r"\bNPI\s*:?\s*(\d{10})\b", 0.8),
        Pattern("NPI Format", r"\b\d{10}\b", 0.3),  # Lower confidence for standalone 10-digit numbers
    ]
    
    CONTEXT = ["npi", "provider", "national provider identifier", "physician"]
    
    def __init__(self):
        patterns = NPIRecognizer.PATTERNS
        super().__init__(
            supported_entity="NPI",
            patterns=patterns,
            context=NPIRecognizer.CONTEXT,
            supported_language="en"
        )

class MRNRecognizer(PatternRecognizer):
    """Recognizer for Medical Record Numbers (MRN)"""
    
    PATTERNS = [
        Pattern("MRN Pattern", r"\bMRN\s*:?\s*([A-Z0-9]{6,10})\b", 0.9),
        Pattern("Medical Record Pattern", r"\bMedical\s+Record\s+Number\s*:?\s*([A-Z0-9]{6,10})\b", 0.9),
        Pattern("Record Number Pattern", r"\bRecord\s+Number\s*:?\s*([A-Z0-9]{6,10})\b", 0.7),
    ]
    
    CONTEXT = ["mrn", "medical record", "patient record", "record number"]
    
    def __init__(self):
        patterns = MRNRecognizer.PATTERNS
        super().__init__(
            supported_entity="MEDICAL_RECORD_NUMBER",
            patterns=patterns,
            context=MRNRecognizer.CONTEXT,
            supported_language="en"
        )

class InsuranceIDRecognizer(PatternRecognizer):
    """Recognizer for Insurance ID numbers"""
    
    PATTERNS = [
        Pattern("Insurance ID Pattern", r"\bINS\s*:?\s*([A-Z0-9]{7,12})\b", 0.8),
        Pattern("Insurance Pattern", r"\bInsurance\s+ID\s*:?\s*([A-Z0-9]{7,12})\b", 0.9),
        Pattern("Policy Number Pattern", r"\bPolicy\s+Number\s*:?\s*([A-Z0-9]{7,12})\b", 0.7),
    ]
    
    CONTEXT = ["insurance", "policy", "coverage", "member id"]
    
    def __init__(self):
        patterns = InsuranceIDRecognizer.PATTERNS
        super().__init__(
            supported_entity="INSURANCE_ID",
            patterns=patterns,
            context=InsuranceIDRecognizer.CONTEXT,
            supported_language="en"
        )

class AccessionNumberRecognizer(PatternRecognizer):
    """Recognizer for Medical Accession Numbers"""
    
    PATTERNS = [
        Pattern("Accession Pattern", r"\bACC\s*:?\s*([A-Z0-9]{7,10})\b", 0.8),
        Pattern("Accession Number Pattern", r"\bAccession\s+Number\s*:?\s*([A-Z0-9]{7,10})\b", 0.9),
        Pattern("Specimen ID Pattern", r"\bSPEC\s*:?\s*([A-Z0-9]{6,10})\b", 0.8),
    ]
    
    CONTEXT = ["accession", "specimen", "lab", "pathology"]
    
    def __init__(self):
        patterns = AccessionNumberRecognizer.PATTERNS
        super().__init__(
            supported_entity="ACCESSION_NUMBER", 
            patterns=patterns,
            context=AccessionNumberRecognizer.CONTEXT,
            supported_language="en"
        )

class ExtendedPhoneRecognizer(PatternRecognizer):
    """Recognizer for phone numbers with extensions and various formats"""
    
    PATTERNS = [
        # Phone with x extension
        Pattern("Phone with x extension", r"(\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}x[0-9]{2,6})", 0.9),
        # Phone with ext extension  
        Pattern("Phone with ext", r"(\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}\s+ext\.?\s*[0-9]{2,6})", 0.9),
        # Phone with extension keyword
        Pattern("Phone with extension", r"(\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}\s+extension\s+[0-9]{2,6})", 0.9),
        # International format with extension
        Pattern("International with extension", r"(\+[1-9]{1}[0-9]{0,3}[-.\s]?[0-9]{1,4}[-.\s]?[0-9]{1,4}[-.\s]?[0-9]{1,9}x[0-9]{2,6})", 0.8),
    ]
    
    CONTEXT = ["phone", "telephone", "tel", "call", "contact", "number"]
    
    def __init__(self):
        patterns = ExtendedPhoneRecognizer.PATTERNS
        super().__init__(
            supported_entity="PHONE_NUMBER",
            patterns=patterns,
            context=ExtendedPhoneRecognizer.CONTEXT,
            supported_language="en"
        )

class StreetAddressRecognizer(PatternRecognizer):
    """Recognizer for street addresses including various street types"""
    
    PATTERNS = [
        # Street address with common street types
        Pattern("Street Address", r"\b\d{1,6}\s+[A-Za-z0-9\s.,']+\s+(Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Boulevard|Blvd|Circle|Cir|Court|Ct|Place|Pl|Way|Loop|Trail|Tr|Parkway|Pkwy|Square|Sq|Terrace|Ter|Crescent|Cres)\b", 0.8),
        # Street address with direction prefixes
        Pattern("Directional Street Address", r"\b\d{1,6}\s+(North|South|East|West|N|S|E|W|NE|NW|SE|SW)\s+[A-Za-z0-9\s.,']+\s+(Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Boulevard|Blvd|Circle|Cir|Court|Ct|Place|Pl|Way|Loop|Trail|Tr|Parkway|Pkwy|Square|Sq|Terrace|Ter|Crescent|Cres)\b", 0.9),
        # PO Box addresses
        Pattern("PO Box", r"\bP\.?O\.?\s+Box\s+\d{1,6}\b", 0.9),
        # Simple numbered street addresses
        Pattern("Simple Address", r"\b\d{1,6}\s+[A-Za-z][A-Za-z\s]{2,}\s+(St|Ave|Rd|Dr|Ln|Blvd|Cir|Ct|Pl|Way|Loop|Trail|Pkwy|Sq|Ter)\b", 0.7),
    ]
    
    CONTEXT = ["address", "street", "avenue", "road", "drive", "lane", "boulevard", "residence", "location"]
    
    def __init__(self):
        patterns = StreetAddressRecognizer.PATTERNS
        super().__init__(
            supported_entity="STREET_ADDRESS",
            patterns=patterns,
            context=StreetAddressRecognizer.CONTEXT,
            supported_language="en"
        )

def get_custom_recognizers() -> List[PatternRecognizer]:
    """Return list of all custom medical recognizers"""
    return [
        NPIRecognizer(),
        MRNRecognizer(), 
        InsuranceIDRecognizer(),
        AccessionNumberRecognizer(),
        ExtendedPhoneRecognizer(),
        StreetAddressRecognizer()
    ]