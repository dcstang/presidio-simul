# Presidio Test Data Generator

A comprehensive test repository for generating simulated patient data and testing Microsoft Presidio's redaction capabilities across various medical document types.

## Overview

This repository provides tools to:
- Generate realistic synthetic medical documents (imaging reports, diagnosis reports, lab results, discharge summaries)
- Test Microsoft Presidio's entity detection and anonymization capabilities
- Generate detailed reports on redaction performance
- Export results in multiple formats (JSON, CSV)

## Project Structure

```
presidio-simul/
├── data_generators/           # Document generators for different medical types
│   ├── imaging/              # Radiology and imaging reports
│   ├── diagnosis/            # Diagnosis and assessment reports  
│   ├── lab_results/          # Laboratory test results
│   ├── discharge_summaries/  # Hospital discharge summaries
│   ├── clinical_notes/       # Clinical progress notes
│   └── pathology/            # Pathology reports
├── tests/                    # Unit and integration tests
├── output/                   # Generated documents and test results
│   ├── raw_data/            # Original synthetic documents
│   └── presidio_results/    # Presidio analysis results
├── config/                   # Configuration files
├── logs/                     # Test execution logs
└── docs/                     # Documentation
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd presidio-simul
```

2. Install dependencies:
```bash
uv pip install -r requirements.txt
```

Or install in development mode:
```bash
uv pip install -e .
```

## Quick Start

1. Run the complete test suite:
```bash
python run_test_suite.py
```

2. Check the output directory for:
   - Generated synthetic documents (`output/raw_data/`)
   - Presidio analysis results (`output/presidio_results/`)
   - Anonymized versions of documents
   - CSV and JSON reports

## Configuration

Customize test parameters by editing `config/test_config.yaml`:

```yaml
data_generation:
  seed: 42
  document_counts:
    radiology_reports: 50
    diagnosis_reports: 30
    lab_results: 40

presidio:
  entity_types:
    - "PERSON"
    - "PHONE_NUMBER"  
    - "EMAIL_ADDRESS"
    - "US_SSN"
    - "DATE_TIME"
```

## Document Types

### Radiology Reports
- CT, MRI, X-Ray, Ultrasound, PET scans
- Contains patient demographics, findings, impressions
- Includes provider information and facility details

### Diagnosis Reports  
- ICD-10 codes and descriptions
- Primary and secondary diagnoses
- Procedure codes (CPT)
- Treatment plans and follow-up instructions

### Laboratory Results
- Complete Blood Count (CBC)
- Basic/Comprehensive Metabolic Panel  
- Lipid panels and specialized tests
- Reference ranges and abnormal flags

### Discharge Summaries
- Admission/discharge information
- Hospital course and treatments
- Discharge medications and instructions
- Follow-up appointments

## Usage Examples

### Generate Individual Document Types

```python
from data_generators.imaging.radiology_generator import RadiologyReportGenerator

generator = RadiologyReportGenerator(seed=42)
report = generator.generate_document(modality="CT", body_part="chest")
print(report)
```

### Custom Presidio Testing

```python
from presidio_tester import PresidioTester

tester = PresidioTester()
documents = [{"text": "Patient John Doe, SSN: 123-45-6789", "type": "test"}]

results = tester.batch_test(documents)
report = tester.generate_report("custom_report.json")
```

## Reports and Analysis

The test suite generates comprehensive reports including:

- **Entity Detection Statistics**: Count and types of PII detected
- **Document Type Analysis**: Performance by medical document type  
- **Confidence Scoring**: Distribution of detection confidence levels
- **Anonymization Quality**: Before/after text comparison
- **CSV Export**: Detailed results for further analysis

## Entity Types Detected

The system tests detection of:
- Personal Information (names, addresses, phone numbers)
- Medical Identifiers (MRN, NPI numbers)  
- Government IDs (SSN, driver license)
- Financial Information (credit cards, insurance IDs)
- Dates and timestamps
- Email addresses and IP addresses

## Testing and Validation

Run the test suite:
```bash
pytest tests/
```

Check code coverage:
```bash
pytest --cov=data_generators --cov=presidio_tester tests/
```

## Contributing

1. Add new document generators in the appropriate `data_generators/` subdirectory
2. Follow the `BaseDataGenerator` interface
3. Include realistic medical terminology and formatting
4. Add corresponding tests in `tests/`
5. Update configuration files as needed

## Security and Privacy

- All generated data is synthetic and does not represent real patients
- No actual PHI (Protected Health Information) is used
- Generated data is intended solely for testing redaction systems
- Follow HIPAA guidelines when handling real medical data

## License

[Specify your license here]

## Support

For issues or questions:
- Check the logs in `logs/presidio_test.log`
- Review the configuration in `config/test_config.yaml`  
- Examine sample outputs in the `output/` directory