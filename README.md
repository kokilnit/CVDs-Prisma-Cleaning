# CVDS PRISMA Cleaning

## Introduction
This project is a crucial component of a systematic literature review that assesses the state-of-the-art `machine learning (ML)` and `deep learning (DL)` methods for `cardiovascular disease (CVD)` detection using `1D physiological signals`. The review covers the period from `2015 to 2025` and follows the `PRISMA guidelines`. 

The Python scripts in this repository handle the initial `"Identification"` and `"Screening"` phases of the PRISMA workflow, as illustrated in the review paper.

## Features
- **Data Loading:** Loads bibliographic data from a `JSON` file.
- **Deduplication:** Removes duplicate records based on `title` and `abstract`.
- **Filtering:**
  - Removes `review articles` based on a predefined list of keywords.
  - Filters out articles with `missing abstracts`.
  - Excludes articles that do not mention specific `evaluation metrics` (e.g., `accuracy`, `AUC`, `F1-score`).
  - Removes articles with `missing language metadata`.
- **Output Generation:**
  - Saves the final screened data to a `JSON` file.
  - Saves papers from each year into separate `JSON` files.
- **Logging:** Maintains a detailed `log` of the entire screening process.

## Installation
To set up the project locally, follow these steps:

1. Clone the repository:
```bash
git clone https://github.com/kokilnit/cvds-prisma-cleaning.git
cd cvds-prisma-cleaning
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

3. Install the dependencies:
```bash
pip install -r requirements.txt
```

4. Download the spaCy model:
```bash
python -m spacy download en_core_web_sm
```

## Configuration

The project's configuration is managed in `config.py`. You can modify this file to change the following settings:

- `JSON_FILE`: The name of the input JSON file containing the article data.
- `OUTPUT_DIR`: The directory where the processed artifacts will be saved.
- `START_YEAR` and `END_YEAR`: The range of years to consider for the review.
- `INCLUSION_KEYWORDS`, `EXCLUSION_KEYWORDS`, and `REVIEW_KEYWORDS`: Lists of keywords used for filtering the articles.
- `DEDUPE_FIELDS` and `DEDUPE_THRESHOLD`: Parameters for the deduplication process.

## Usage

To run the data screening process, execute the main script from the root directory of the project:
```bash
python main.py
```

This will:

1. Load the initial data from the file specified in `config.py`.
2. Perform the `deduplication` and `filtering` steps.
3. Save the `cleaned data` and `yearly papers` to the directory specified in `config.py`.
4. Generate a `log file` (`screening_log.log`) in the output directory.

## File Descriptions

- `main.py`: Orchestrates the data loading, screening, and saving processes.
- `data_loader.py`: Contains the `load_initial_data` function for loading and processing initial data from `JSON`.
- `deduplicator.py`: Includes `data_screening`, which performs `deduplication` and `filtering`.
- `config.py`: Configuration file to set project parameters.
- `utils.py`: Utility functions including `setup_logging` for the logger and `load_spacy_model` for loading `spaCy`.
- `requirements.txt`: Lists Python dependencies for the project.

## Output

The script generates the following files in the `processed_artifacts` directory (or the directory specified in `config.py`):

- `Final_Screening.json`: The final set of screened articles.
- `yearlyPapers/`: Directory containing `JSON` files for each year with the papers published in that year.
- `screening_log.log`: A log file recording the details of the screening process, including the number of records removed at each step.

## Dependencies

The project's dependencies are listed in `requirements.txt` and include:

- `pandas`
- `spacy`
