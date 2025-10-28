from presidio_analyzer import AnalyzerEngine, RecognizerRegistry
from presidio_anonymizer import AnonymizerEngine
from typing import List, Dict, Any
import json
import os
from datetime import datetime
import pandas as pd
from custom_recognizers import get_custom_recognizers

class PresidioTester:
    def __init__(self, language: str = 'en'):
        # Add custom recognizers for medical identifiers
        registry = RecognizerRegistry()
        registry.load_predefined_recognizers()
        
        # Add custom medical recognizers
        for recognizer in get_custom_recognizers():
            registry.add_recognizer(recognizer)
        
        self.analyzer = AnalyzerEngine(registry=registry)
        self.anonymizer = AnonymizerEngine()
        self.language = language
        self.test_results = []
        
    def analyze_text(self, text: str, entities: List[str] = None) -> List[Dict]:
        if entities is None:
            entities = ["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS", "CREDIT_CARD", 
                       "US_SSN", "MEDICAL_LICENSE", "DATE_TIME", "LOCATION", 
                       "US_PASSPORT", "IP_ADDRESS", "IBAN_CODE", "NPI", 
                       "MEDICAL_RECORD_NUMBER", "INSURANCE_ID", "ACCESSION_NUMBER", 
                       "STREET_ADDRESS"]
        
        results = self.analyzer.analyze(text=text, entities=entities, language=self.language)
        return [result.to_dict() for result in results]
    
    def anonymize_text(self, text: str, analyzer_results: List[Dict] = None) -> str:
        if analyzer_results is None:
            analyzer_results = self.analyze_text(text)
        
        # Convert dict results back to RecognizerResult objects
        from presidio_analyzer import RecognizerResult
        results = [RecognizerResult(**result) for result in analyzer_results]
        
        anonymized_result = self.anonymizer.anonymize(
            text=text,
            analyzer_results=results
        )
        return anonymized_result.text
    
    def test_document(self, document_text: str, document_type: str, 
                     expected_entities: List[str] = None) -> Dict[str, Any]:
        analysis_results = self.analyze_text(document_text, expected_entities)
        anonymized_text = self.anonymize_text(document_text, analysis_results)
        
        test_result = {
            'timestamp': datetime.now().isoformat(),
            'document_type': document_type,
            'original_length': len(document_text),
            'anonymized_length': len(anonymized_text),
            'entities_found': len(analysis_results),
            'entity_types': list(set([result['entity_type'] for result in analysis_results])),
            'analysis_results': analysis_results,
            'original_text': document_text,
            'anonymized_text': anonymized_text,
            'redaction_ratio': (len(document_text) - len(anonymized_text)) / len(document_text) if document_text else 0
        }
        
        self.test_results.append(test_result)
        return test_result
    
    def batch_test(self, documents: List[Dict[str, str]], 
                  expected_entities: List[str] = None) -> List[Dict[str, Any]]:
        results = []
        for doc in documents:
            result = self.test_document(
                doc['text'], 
                doc['type'], 
                expected_entities
            )
            results.append(result)
        return results
    
    def generate_report(self, output_file: str = None) -> Dict[str, Any]:
        if not self.test_results:
            return {'error': 'No test results available'}
        
        total_documents = len(self.test_results)
        total_entities_found = sum([result['entities_found'] for result in self.test_results])
        entity_type_counts = {}
        
        for result in self.test_results:
            for entity_type in result['entity_types']:
                entity_type_counts[entity_type] = entity_type_counts.get(entity_type, 0) + 1
        
        document_type_stats = {}
        for result in self.test_results:
            doc_type = result['document_type']
            if doc_type not in document_type_stats:
                document_type_stats[doc_type] = {
                    'count': 0,
                    'total_entities': 0,
                    'avg_redaction_ratio': 0
                }
            document_type_stats[doc_type]['count'] += 1
            document_type_stats[doc_type]['total_entities'] += result['entities_found']
        
        for doc_type in document_type_stats:
            stats = document_type_stats[doc_type]
            avg_redaction = sum([r['redaction_ratio'] for r in self.test_results 
                               if r['document_type'] == doc_type]) / stats['count']
            document_type_stats[doc_type]['avg_redaction_ratio'] = avg_redaction
        
        report = {
            'summary': {
                'total_documents_tested': total_documents,
                'total_entities_found': total_entities_found,
                'avg_entities_per_document': total_entities_found / total_documents if total_documents > 0 else 0,
                'test_timestamp': datetime.now().isoformat()
            },
            'entity_type_distribution': entity_type_counts,
            'document_type_statistics': document_type_stats,
            'detailed_results': self.test_results
        }
        
        if output_file:
            os.makedirs(os.path.dirname(output_file), exist_ok=True)
            with open(output_file, 'w') as f:
                json.dump(report, f, indent=2, default=str)
        
        return report
    
    def export_to_csv(self, output_file: str):
        if not self.test_results:
            return
        
        flattened_results = []
        for result in self.test_results:
            base_row = {
                'timestamp': result['timestamp'],
                'document_type': result['document_type'],
                'original_length': result['original_length'],
                'anonymized_length': result['anonymized_length'],
                'entities_found': result['entities_found'],
                'redaction_ratio': result['redaction_ratio']
            }
            
            if result['analysis_results']:
                for entity in result['analysis_results']:
                    row = base_row.copy()
                    row.update({
                        'entity_type': entity['entity_type'],
                        'entity_start': entity['start'],
                        'entity_end': entity['end'],
                        'confidence_score': entity['score']
                    })
                    flattened_results.append(row)
            else:
                flattened_results.append(base_row)
        
        df = pd.DataFrame(flattened_results)
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        df.to_csv(output_file, index=False)
    
    def clear_results(self):
        self.test_results = []