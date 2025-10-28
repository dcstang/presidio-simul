#!/usr/bin/env python3

"""
Example usage script demonstrating how to use the Presidio test data generators
and testing framework independently.
"""

import os
import sys
from datetime import datetime

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_generators.imaging.radiology_generator import RadiologyReportGenerator
from data_generators.diagnosis.diagnosis_generator import DiagnosisReportGenerator  
from data_generators.lab_results.lab_generator import LabResultGenerator
from data_generators.discharge_summaries.discharge_generator import DischargeSummaryGenerator
from presidio_tester import PresidioTester

def example_generate_single_documents():
    """Generate individual documents of each type"""
    print("=== Generating Individual Documents ===\n")
    
    # Radiology report
    print("1. Generating Radiology Report:")
    rad_gen = RadiologyReportGenerator(seed=42)
    radiology_report = rad_gen.generate_document(modality="CT", body_part="chest")
    print(radiology_report[:300] + "...\n")
    
    # Diagnosis report  
    print("2. Generating Diagnosis Report:")
    diag_gen = DiagnosisReportGenerator(seed=42)
    diagnosis_report = diag_gen.generate_document()
    print(diagnosis_report[:300] + "...\n")
    
    # Lab results
    print("3. Generating Lab Results:")
    lab_gen = LabResultGenerator(seed=42)
    lab_report = lab_gen.generate_document(panel_name="Complete Blood Count")
    print(lab_report[:300] + "...\n")
    
    # Discharge summary
    print("4. Generating Discharge Summary:")
    discharge_gen = DischargeSummaryGenerator(seed=42)
    discharge_report = discharge_gen.generate_document()
    print(discharge_report[:300] + "...\n")

def example_presidio_analysis():
    """Demonstrate Presidio analysis on generated documents"""
    print("=== Presidio Analysis Example ===\n")
    
    # Generate a simple test document
    gen = RadiologyReportGenerator(seed=123)
    test_doc = gen.generate_document()
    
    # Initialize Presidio tester
    tester = PresidioTester()
    
    # Analyze the document
    print("Analyzing document for PII entities...")
    analysis_results = tester.analyze_text(test_doc)
    
    print(f"Found {len(analysis_results)} entities:")
    for result in analysis_results:
        entity_text = test_doc[result['start']:result['end']]
        print(f"  - {result['entity_type']}: '{entity_text}' (confidence: {result['score']:.2f})")
    
    # Anonymize the document
    print(f"\nAnonymizing document...")
    anonymized_text = tester.anonymize_text(test_doc, analysis_results)
    
    print(f"Original length: {len(test_doc)} characters")
    print(f"Anonymized length: {len(anonymized_text)} characters")
    print(f"Redaction ratio: {((len(test_doc) - len(anonymized_text)) / len(test_doc) * 100):.1f}%")
    
    print(f"\nFirst 500 characters of anonymized text:")
    print(anonymized_text[:500] + "...")

def example_batch_processing():
    """Demonstrate batch processing of multiple documents"""
    print("\n=== Batch Processing Example ===\n")
    
    # Generate multiple documents
    documents = []
    
    # Generate 3 of each type
    generators = [
        (RadiologyReportGenerator(seed=42), "radiology_report"),
        (DiagnosisReportGenerator(seed=42), "diagnosis_report"),
        (LabResultGenerator(seed=42), "lab_result")
    ]
    
    for generator, doc_type in generators:
        for i in range(3):
            doc_text = generator.generate_document()
            documents.append({"text": doc_text, "type": doc_type})
    
    print(f"Generated {len(documents)} documents for batch processing")
    
    # Process with Presidio
    tester = PresidioTester()
    results = tester.batch_test(documents)
    
    # Generate summary report
    report = tester.generate_report()
    summary = report['summary']
    
    print(f"\nBatch Processing Results:")
    print(f"  Total documents processed: {summary['total_documents_tested']}")
    print(f"  Total entities found: {summary['total_entities_found']}")
    print(f"  Average entities per document: {summary['avg_entities_per_document']:.2f}")
    
    print(f"\nEntity type distribution:")
    for entity_type, count in report['entity_type_distribution'].items():
        print(f"  {entity_type}: {count}")
    
    print(f"\nDocument type statistics:")
    for doc_type, stats in report['document_type_statistics'].items():
        print(f"  {doc_type}: {stats['count']} documents, {stats['total_entities']} entities")

def example_custom_entities():
    """Demonstrate custom entity detection"""
    print("\n=== Custom Entity Detection ===\n")
    
    # Create a document with specific entities we want to test
    test_text = """
    Patient: Sarah Johnson
    DOB: 03/15/1985  
    Phone: (555) 123-4567
    Email: sarah.j@email.com
    SSN: 123-45-6789
    Visit Date: 12/01/2023
    Provider: Dr. Michael Chen
    """
    
    tester = PresidioTester()
    
    # Test with different entity sets
    entity_sets = {
        "Basic PII": ["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS"],
        "Government IDs": ["US_SSN", "US_PASSPORT"],
        "All Entities": None  # Will use default set
    }
    
    for set_name, entities in entity_sets.items():
        print(f"\nTesting with {set_name} entities:")
        results = tester.analyze_text(test_text, entities)
        
        print(f"  Found {len(results)} entities:")
        for result in results:
            entity_text = test_text[result['start']:result['end']]
            print(f"    - {result['entity_type']}: '{entity_text.strip()}'")

def save_example_outputs():
    """Save example outputs to files"""
    print("\n=== Saving Example Outputs ===\n")
    
    output_dir = "output/examples"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate and save one of each document type
    generators = [
        (RadiologyReportGenerator(seed=42), "radiology_example.txt"),
        (DiagnosisReportGenerator(seed=42), "diagnosis_example.txt"),
        (LabResultGenerator(seed=42), "lab_result_example.txt"),
        (DischargeSummaryGenerator(seed=42), "discharge_example.txt")
    ]
    
    tester = PresidioTester()
    
    for generator, filename in generators:
        # Generate document
        doc = generator.generate_document()
        
        # Analyze with Presidio
        analysis = tester.analyze_text(doc)
        anonymized = tester.anonymize_text(doc, analysis)
        
        # Save original
        with open(f"{output_dir}/{filename}", 'w') as f:
            f.write(doc)
        
        # Save anonymized version
        anon_filename = filename.replace('.txt', '_anonymized.txt')
        with open(f"{output_dir}/{anon_filename}", 'w') as f:
            f.write(anonymized)
        
        print(f"Saved: {filename} and {anon_filename}")
    
    print(f"\nExample files saved to: {output_dir}/")

def main():
    """Run all examples"""
    print("Presidio Test Data Generator - Examples")
    print("=" * 50)
    
    try:
        example_generate_single_documents()
        example_presidio_analysis() 
        example_batch_processing()
        example_custom_entities()
        save_example_outputs()
        
        print("\n" + "=" * 50)
        print("All examples completed successfully!")
        print("Check the 'output/examples/' directory for generated files.")
        
    except Exception as e:
        print(f"Error running examples: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()