#!/usr/bin/env python3

import os
import sys
import yaml
import logging
from datetime import datetime
from typing import Dict, List

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_generators.imaging.radiology_generator import RadiologyReportGenerator
from data_generators.diagnosis.diagnosis_generator import DiagnosisReportGenerator
from data_generators.lab_results.lab_generator import LabResultGenerator
from data_generators.discharge_summaries.discharge_generator import DischargeSummaryGenerator
from presidio_tester import PresidioTester

def setup_logging(config: Dict) -> logging.Logger:
    log_config = config.get('logging', {})
    log_level = getattr(logging, log_config.get('level', 'INFO'))
    log_file = log_config.get('log_file', './logs/presidio_test.log')
    
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    logger = logging.getLogger('presidio_test')
    logger.setLevel(log_level)
    
    # File handler
    file_handler = logging.FileHandler(log_file)
    file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)
    
    # Console handler if enabled
    if log_config.get('enable_console_output', True):
        console_handler = logging.StreamHandler()
        console_formatter = logging.Formatter('%(levelname)s - %(message)s')
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
    
    return logger

def load_config(config_path: str = 'config/test_config.yaml') -> Dict:
    try:
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Config file {config_path} not found. Using default configuration.")
        return get_default_config()

def get_default_config() -> Dict:
    return {
        'data_generation': {
            'seed': 42,
            'output_directory': './output/raw_data',
            'document_counts': {
                'radiology_reports': 10,
                'diagnosis_reports': 10,
                'lab_results': 10,
                'discharge_summaries': 10
            }
        },
        'presidio': {
            'language': 'en',
            'entity_types': ['PERSON', 'PHONE_NUMBER', 'EMAIL_ADDRESS', 'US_SSN', 'DATE_TIME']
        },
        'testing': {
            'output_directory': './output/presidio_results',
            'generate_csv_report': True,
            'generate_json_report': True
        },
        'logging': {
            'level': 'INFO',
            'log_file': './logs/presidio_test.log'
        }
    }

def generate_test_data(config: Dict, logger: logging.Logger) -> List[Dict[str, str]]:
    data_config = config['data_generation']
    seed = data_config.get('seed')
    document_counts = data_config['document_counts']
    output_dir = data_config['output_directory']
    
    os.makedirs(output_dir, exist_ok=True)
    
    documents = []
    
    # Generate radiology reports
    if 'radiology_reports' in document_counts:
        logger.info(f"Generating {document_counts['radiology_reports']} radiology reports")
        generator = RadiologyReportGenerator(seed=seed)
        for i in range(document_counts['radiology_reports']):
            doc = generator.generate_document()
            documents.append({'text': doc, 'type': 'radiology_report'})
            
            # Save individual document
            with open(f"{output_dir}/radiology_report_{i+1}.txt", 'w') as f:
                f.write(doc)
    
    # Generate diagnosis reports
    if 'diagnosis_reports' in document_counts:
        logger.info(f"Generating {document_counts['diagnosis_reports']} diagnosis reports")
        generator = DiagnosisReportGenerator(seed=seed)
        for i in range(document_counts['diagnosis_reports']):
            doc = generator.generate_document()
            documents.append({'text': doc, 'type': 'diagnosis_report'})
            
            with open(f"{output_dir}/diagnosis_report_{i+1}.txt", 'w') as f:
                f.write(doc)
    
    # Generate lab results
    if 'lab_results' in document_counts:
        logger.info(f"Generating {document_counts['lab_results']} lab results")
        generator = LabResultGenerator(seed=seed)
        for i in range(document_counts['lab_results']):
            doc = generator.generate_document()
            documents.append({'text': doc, 'type': 'lab_result'})
            
            with open(f"{output_dir}/lab_result_{i+1}.txt", 'w') as f:
                f.write(doc)
    
    # Generate discharge summaries
    if 'discharge_summaries' in document_counts:
        logger.info(f"Generating {document_counts['discharge_summaries']} discharge summaries")
        generator = DischargeSummaryGenerator(seed=seed)
        for i in range(document_counts['discharge_summaries']):
            doc = generator.generate_document()
            documents.append({'text': doc, 'type': 'discharge_summary'})
            
            with open(f"{output_dir}/discharge_summary_{i+1}.txt", 'w') as f:
                f.write(doc)
    
    logger.info(f"Generated {len(documents)} total documents")
    return documents

def run_presidio_tests(documents: List[Dict[str, str]], config: Dict, logger: logging.Logger):
    presidio_config = config['presidio']
    testing_config = config['testing']
    
    logger.info("Initializing Presidio tester")
    tester = PresidioTester(language=presidio_config['language'])
    
    logger.info(f"Running Presidio analysis on {len(documents)} documents")
    entity_types = presidio_config.get('entity_types')
    results = tester.batch_test(documents, entity_types)
    
    output_dir = testing_config['output_directory']
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate timestamp for unique filenames
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Generate JSON report
    if testing_config.get('generate_json_report', True):
        json_file = f"{output_dir}/presidio_test_report_{timestamp}.json"
        logger.info(f"Generating JSON report: {json_file}")
        report = tester.generate_report(json_file)
        
        # Log summary statistics
        summary = report.get('summary', {})
        logger.info(f"Test Summary:")
        logger.info(f"  Total documents: {summary.get('total_documents_tested', 0)}")
        logger.info(f"  Total entities found: {summary.get('total_entities_found', 0)}")
        logger.info(f"  Average entities per document: {summary.get('avg_entities_per_document', 0):.2f}")
    
    # Generate CSV report
    if testing_config.get('generate_csv_report', True):
        csv_file = f"{output_dir}/presidio_test_results_{timestamp}.csv"
        logger.info(f"Generating CSV report: {csv_file}")
        tester.export_to_csv(csv_file)
    
    # Save anonymized documents
    anonymized_dir = f"{output_dir}/anonymized_documents_{timestamp}"
    os.makedirs(anonymized_dir, exist_ok=True)
    
    logger.info(f"Saving anonymized documents to: {anonymized_dir}")
    for i, result in enumerate(results):
        doc_type = result['document_type']
        filename = f"{anonymized_dir}/{doc_type}_{i+1}_anonymized.txt"
        with open(filename, 'w') as f:
            f.write(result['anonymized_text'])

def main():
    print("Presidio Test Data Generator and Analyzer")
    print("=" * 50)
    
    # Load configuration
    config = load_config()
    
    # Setup logging
    logger = setup_logging(config)
    logger.info("Starting Presidio test suite")
    
    try:
        # Generate test data
        logger.info("Phase 1: Generating synthetic medical documents")
        documents = generate_test_data(config, logger)
        
        # Run Presidio tests
        logger.info("Phase 2: Running Presidio analysis and anonymization")
        run_presidio_tests(documents, config, logger)
        
        logger.info("Test suite completed successfully")
        print("\nTest suite completed! Check the output directory for results.")
        
    except Exception as e:
        logger.error(f"Test suite failed: {str(e)}", exc_info=True)
        print(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()