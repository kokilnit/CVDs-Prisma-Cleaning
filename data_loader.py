import json
import pandas as pd
import logging

def load_initial_data(filepath):
    logging.info(f"Attempting to load data from: {filepath}")
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        logging.info(f"Successfully loaded initial raw records: {len(raw_data)}")

        processed_records = []
        abstract_missing_count = 0

        for i, item in enumerate(raw_data):
            unique_id = item.get('id', f'generated_id_{i+1}')

            title = item.get('title')
            doi = item.get('DOI')
            journal = item.get('container-title')
            url = item.get('URL') 

            language = item.get('language')

            authors = []
            author_list = item.get('author')
            if isinstance(author_list, list):
                for author_dict in author_list:
                    family = author_dict.get('family')
                    given = author_dict.get('given')
                    if family and given:
                        authors.append(f"{family}, {given}")
                    elif family:
                        authors.append(family)
                    elif given:
                        authors.append(given)
            authors_str = "; ".join(authors) if authors else None

            year = None
            issued_data = item.get('issued')
            if isinstance(issued_data, dict):
                date_parts = issued_data.get('date-parts')
                if isinstance(date_parts, list) and len(date_parts) > 0 and isinstance(date_parts[0], list) and len(date_parts[0]) > 0:
                    year_val = date_parts[0][0]
                    try:
                        year = int(year_val)
                    except (ValueError, TypeError):
                        logging.warning(f"Could not parse year for record {unique_id}: {year_val}. Setting to None.")
                        year = None

            abstract = item.get('abstract')
            if abstract is None or not str(abstract).strip():
                abstract_missing_count += 1

            full_original_record = item.copy()

            processed_records.append({
                'unique_id': unique_id,
                'title': title,
                'authors': authors_str,
                'doi': doi,
                'journal': journal,
                'year': year,
                'abstract': abstract,
                'url': url,
                'language': language,
                'original_data_full': full_original_record 
            })

        if abstract_missing_count > 0:
            logging.warning(f"Abstracts missing for {abstract_missing_count} out of {len(raw_data)} records.")

        df_articles = pd.DataFrame(processed_records)
        df_articles.set_index('unique_id', inplace=True)
        return df_articles

    except FileNotFoundError:
        logging.error(f"Error: Input JSON file not found at '{filepath}'. Please ensure it exists.")
        return pd.DataFrame()
    except json.JSONDecodeError:
        logging.error(f"Error: Could not decode JSON from '{filepath}'. Check file format for validity.", exc_info=True)
        return pd.DataFrame()
    except Exception as e:
        logging.error(f"An unexpected error occurred during data loading and parsing: {e}", exc_info=True)
        return pd.DataFrame()