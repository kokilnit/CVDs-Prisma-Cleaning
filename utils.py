import logging
import os
import spacy

from config import OUTPUT_DIR

_nlp_model = None

def setup_logging():
    log_file_path = os.path.join(OUTPUT_DIR, "screening_log.log")
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file_path), 
            logging.StreamHandler()           
        ]
    )
    logging.info(f"Logging configured. Logs will be saved to: {log_file_path}")

def load_spacy_model(model_name="en_core_web_sm"):
    global _nlp_model
    if _nlp_model is None:
        try:
            _nlp_model = spacy.load(model_name)
            logging.info(f"Successfully loaded spaCy model: '{model_name}'")
        except OSError:
            logging.error(f"SpaCy model '{model_name}' not found. "
                          "Please run 'python -m spacy download {model_name}' "
                          "in your activated virtual environment.")
            exit(1)
    return _nlp_model