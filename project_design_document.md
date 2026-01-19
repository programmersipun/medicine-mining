# Medicine Mining using Machine Learning with Django

## Final Year B.Tech Project Design Document

**Student Name:** [Your Name]  
**Roll Number:** [Your Roll Number]  
**Department:** Computer Science and Engineering  
**Institution:** [Your Institution]  
**Supervisor:** [Supervisor Name]  
**Date:** January 19, 2026  

---

## 1. Title

Medicine Mining using Machine Learning with Django

---

## 2. Abstract

The project aims to develop a web-based application for extracting medicine names from unstructured text data such as clinical notes, medical abstracts, and prescriptions. The current implementation uses a simple exact-match approach with a predefined list of medicines. This project proposes to enhance the system by integrating machine learning techniques, specifically Named Entity Recognition (NER) using libraries like spaCy and scispaCy, and migrating the backend from Flask to Django for better scalability and maintainability.

The application will allow users to input text or upload files, process them using advanced NLP models to identify medicine entities, and display the extracted medicines. The system will be evaluated on accuracy, precision, recall, and F1-score against annotated datasets. This project demonstrates the application of machine learning in healthcare informatics, potentially aiding in automated medical data processing and drug discovery.

---

## 3. Background Research

### 3.1 Problem Statement

In the healthcare domain, vast amounts of unstructured text data exist in the form of electronic health records (EHRs), research papers, and clinical notes. Manually extracting medicine information from these texts is time-consuming and error-prone. Automated medicine mining can streamline processes like drug interaction analysis, adverse event reporting, and pharmacovigilance.

### 3.2 Literature Review

- **Named Entity Recognition (NER) in Biomedical Text**: Studies show that NER models trained on biomedical corpora achieve high accuracy in identifying drug names. Libraries like scispaCy provide pre-trained models for biomedical NER.
- **Machine Learning Approaches**: Traditional rule-based systems are limited; ML-based approaches using Conditional Random Fields (CRF) or deep learning models like BERT outperform them.
- **Web Frameworks**: Django offers robust features for web development, including ORM, authentication, and admin interfaces, making it suitable for scalable applications compared to lightweight frameworks like Flask.
- **Existing Tools**: Tools like MetaMap and cTAKES exist, but they require significant setup. This project aims to create a user-friendly web interface.

### 3.3 Gap Analysis

Current demo uses exact matching, which misses variations and synonyms. Integrating ML will improve robustness. Migrating to Django will provide better structure for future enhancements.

---

## 4. Methodology

### 4.1 Data Collection

- **Medicine Database**: Expand the current `medicines.json` to include more drugs from sources like DrugBank or RxNorm.
- **Training Data**: Use annotated biomedical corpora like BC5CDR or NCBI Disease Corpus for training NER models.

### 4.2 Machine Learning Approach

- **NER Model**: Use scispaCy with en_core_sci_md model for initial extraction, fine-tune with custom data if needed.
- **Preprocessing**: Tokenization, lemmatization, and stop-word removal.
- **Post-processing**: Fuzzy matching for handling misspellings and abbreviations.

### 4.3 System Architecture

- **Frontend**: HTML, CSS, JavaScript (similar to current setup).
- **Backend**: Django framework with views, models, and templates.
- **Database**: SQLite for development, PostgreSQL for production.
- **ML Integration**: Python libraries (spaCy, scikit-learn) integrated into Django views.

---

## 5. Implementation Plan

### 5.1 Phase 1: Setup and Migration

- Install Django and required packages.
- Migrate Flask routes to Django views.
- Set up Django project structure.

### 5.2 Phase 2: ML Integration

- Install spaCy and scispaCy.
- Implement NER-based extraction in a Django service.
- Update the extraction endpoint to use ML instead of regex.

### 5.3 Phase 3: Frontend Enhancements

- Improve UI for better user experience.
- Add features like result export and history.

### 5.4 Phase 4: Testing and Deployment

- Unit tests for ML functions.
- Deploy on Heroku or local server.

### 5.5 Timeline

- Week 1-2: Migration to Django.
- Week 3-4: ML integration.
- Week 5-6: Testing and refinements.
- Week 7-8: Documentation and presentation.

---

## 6. Evaluation Metrics

- **Precision**: TP / (TP + FP) - Proportion of extracted medicines that are correct.
- **Recall**: TP / (TP + FN) - Proportion of actual medicines extracted.
- **F1-Score**: 2 * (Precision * Recall) / (Precision + Recall) - Harmonic mean.
- **Accuracy**: Overall correctness on test dataset.
- Evaluation on a held-out test set from biomedical text corpora.

---

## 7. Expected Results

- Improved extraction accuracy from ~70% (exact match) to >90% with ML.
- Scalable web application handling larger texts and files.
- User-friendly interface for medical professionals.
- Demonstration of ML application in healthcare.

---

## 8. Future Work

- Integrate with larger ontologies like UMLS.
- Add drug interaction analysis.
- Implement user authentication and data storage.
- Deploy as a microservice in a healthcare system.
- Explore deep learning models like BioBERT for better performance.

---

## 9. References

1. Lee, J., et al. (2020). "BioBERT: a pre-trained biomedical language representation model for biomedical text mining." Bioinformatics.
2. Neumann, M., et al. (2019). "ScispaCy: Fast and Robust Models for Biomedical Natural Language Processing." Proceedings of the 18th BioNLP Workshop.
3. Django Documentation. https://docs.djangoproject.com/
4. spaCy Documentation. https://spacy.io/
5. DrugBank Database. https://www.drugbank.ca/

---

**End of Document**