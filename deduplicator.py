import pandas as pd
import logging
import os
from config import OUTPUT_DIR

def data_screening(df):
    initial_count = len(df)
    if initial_count == 0:
        logging.warning("Simple deduplication skipped: No records in DataFrame.")
        return df.copy()

    logging.info(f"Starting simple duplicate removal. Initial records for deduplication: {initial_count}")

    df['normalized_title'] = df['title'].astype(str).str.lower().str.replace('[^a-z0-9\s]', '', regex=True).str.strip()
    df['normalized_abstract'] = df['abstract'].fillna('').astype(str).str.lower().str.replace('[^a-z0-9\s]', '', regex=True).str.strip()

    duplicates_mask = df.duplicated(subset=['normalized_title', 'normalized_abstract'], keep='first')
    df_deduplicated = df[~duplicates_mask].copy()

    duplicates_removed_count = initial_count - len(df_deduplicated)
    logging.info(f"Simple duplicate removal complete. Records removed: {duplicates_removed_count}")
    logging.info(f"Records remaining after deduplication: {len(df_deduplicated)}")

    df_deduplicated = df_deduplicated.drop(columns=['normalized_title', 'normalized_abstract'])

    yearly_papers_dir = os.path.join(OUTPUT_DIR, 'yearlyPapers')
    os.makedirs(yearly_papers_dir, exist_ok=True)
    logging.info(f"Created directory: {yearly_papers_dir}")

    for year in range(2015, 2026):
        df_yearly_papers = df_deduplicated[df_deduplicated['year'] == year].copy()
        if not df_yearly_papers.empty:
            yearly_paper_path = os.path.join(yearly_papers_dir, f'paper{year}.json')
            df_yearly_papers.reset_index(drop=True).to_json(yearly_paper_path, orient='records', indent=4)
            logging.info(f"Papers for year {year} saved to {yearly_paper_path}. Count: {len(df_yearly_papers)}")
        else:
            logging.info(f"No papers found for year {year} in deduplicated data.")

    REVIEW_KEYWORDS = [
        r'\b(review|reviews)\b', r'systematic review', r'meta-analysis',
        r'literature survey', r'state-of-the-art', r'overview article',
        r'survey paper', r'bibliometric analysis', r'comprehensive study',
        r'\boverview\b', r'\bsystematic\b', r'\bsurvey\b'
    ]

    initial_count_after_deduplication = len(df_deduplicated)
    logging.info(f"Starting review article filtering. Records before filtering: {initial_count_after_deduplication}")

    is_review_article = pd.Series([False] * len(df_deduplicated), index=df_deduplicated.index)
    title_lower = df_deduplicated['title'].astype(str).str.lower()
    abstract_lower = df_deduplicated['abstract'].fillna('').astype(str).str.lower()

    for keyword_regex in REVIEW_KEYWORDS:
        is_review_article = is_review_article | title_lower.str.contains(keyword_regex, regex=True, na=False)
        is_review_article = is_review_article | abstract_lower.str.contains(keyword_regex, regex=True, na=False)

    df_filtered_reviews = df_deduplicated[~is_review_article].copy()

    reviews_removed_count = initial_count_after_deduplication - len(df_filtered_reviews)
    logging.info(f"Review article filtering complete. Review articles removed: {reviews_removed_count}")
    logging.info(f"Records remaining after review filtering: {len(df_filtered_reviews)}")

    initial_count_after_review_filter = len(df_filtered_reviews)
    logging.info(f"Starting missing abstract filtering. Records before filtering: {initial_count_after_review_filter}")

    missing_abstract_mask = df_filtered_reviews['abstract'].isna()
    df_filtered_missing_abstract = df_filtered_reviews[~missing_abstract_mask].copy()

    missing_abstract_removed_count = initial_count_after_review_filter - len(df_filtered_missing_abstract)
    logging.info(f"Missing abstract filtering complete. Articles with missing abstracts removed: {missing_abstract_removed_count}")
    logging.info(f"Records remaining after missing abstract filtering: {len(df_filtered_missing_abstract)}")

    EVALUATION_METRICS_KEYWORDS = [
        r'\baccuracy\b', r'\bauc\b', r'\bf1-score\b', r'\bsensitivity\b', r'\bspecificity\b'
    ]

    initial_count_after_abstract_filter = len(df_filtered_missing_abstract)
    logging.info(f"Starting evaluation metric filtering. Records before filtering: {initial_count_after_abstract_filter}")

    has_evaluation_metric = pd.Series([False] * len(df_filtered_missing_abstract), index=df_filtered_missing_abstract.index)
    abstract_lower_for_metrics = df_filtered_missing_abstract['abstract'].astype(str).str.lower()

    for metric_regex in EVALUATION_METRICS_KEYWORDS:
        has_evaluation_metric = has_evaluation_metric | abstract_lower_for_metrics.str.contains(metric_regex, regex=True, na=False)

    df_filtered_metrics = df_filtered_missing_abstract[has_evaluation_metric].copy()

    metrics_removed_count = initial_count_after_abstract_filter - len(df_filtered_metrics)
    logging.info(f"Evaluation metric filtering complete. Articles without required metrics removed: {metrics_removed_count}")
    logging.info(f"Records remaining after evaluation metric filtering: {len(df_filtered_metrics)}")

    initial_count_after_metrics_filter = len(df_filtered_metrics)
    logging.info(f"Starting missing language filtering. Records before filtering: {initial_count_after_metrics_filter}")

    missing_language_mask = df_filtered_metrics['language'].isna()
    df_final_filtered = df_filtered_metrics[~missing_language_mask].copy()

    missing_language_removed_count = initial_count_after_metrics_filter - len(df_final_filtered)
    logging.info(f"Missing language filtering complete. Articles with missing language removed: {missing_language_removed_count}")
    logging.info(f"Records remaining after missing language filtering: {len(df_final_filtered)}")

    final_screening_path = os.path.join(OUTPUT_DIR, 'Final_Screening.json')
    df_final_filtered.reset_index(drop=True).to_json(final_screening_path, orient='records', indent=4)
    logging.info(f"Final screened data saved to {final_screening_path}")

    maybe_duplicates_path = os.path.join(OUTPUT_DIR, 'step3_maybe_duplicates_for_review.xlsx')
    if os.path.exists(maybe_duplicates_path):
        os.remove(maybe_duplicates_path)
        logging.info("No 'maybe' duplicates generated by simple deduplication. Removed previous 'maybe_duplicates_for_review.xlsx' if it existed.")

    return df_final_filtered
