import os

JSON_FILE = 'article_data.json'
OUTPUT_DIR = 'processed_artifacts'

os.makedirs(OUTPUT_DIR, exist_ok=True)

START_YEAR = 2015
END_YEAR = 2025

INCLUSION_KEYWORDS = [
    "cardiovascular disease", "heart disease", "cardiac", "arrhythmia",
    "ischemia", "myocardial infarction", "heart failure",

    "ECG", "electrocardiogram", "PCG", "phonocardiogram", "PPG", "photoplethysmography",

    "MRI", "magnetic resonance imaging", "CT", "computed tomography",
    "X-ray", "radiograph", "ultrasound", "echocardiography"
]

EXCLUSION_KEYWORDS = [
    "cancer", "oncology", "neurology", "brain", "diabetes", "pulmonary",
    "kidney disease", "liver disease", "pure cryptography", "blockchain",
    "finance", "social media", "education", "agriculture", "robotics"
]

REVIEW_KEYWORDS = [
    r'\b(review|reviews)\b', r'systematic review', r'meta-analysis',
    r'literature survey', r'state-of-the-art', r'overview article',
    r'survey paper', r'bibliometric analysis', r'comprehensive study'
]

DEDUPE_FIELDS = ['title', 'authors', 'doi', 'journal', 'year', 'abstract']
DEDUPE_THRESHOLD = 0.85