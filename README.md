# Task 1: Data Cleaning and Preprocessing

## Objective

The objective of this task was to clean and prepare a raw dataset for analysis using Python and Pandas. The focus was on handling missing values, checking for duplicates, standardizing data formats, and verifying data types.

---

## Dataset Information

**Dataset:** Netflix Movies and TV Shows Dataset

* Rows: 8,807
* Columns: 12

### Columns

* show_id
* type
* title
* director
* cast
* country
* date_added
* release_year
* rating
* duration
* listed_in
* description

---

## Data Quality Issues Identified

The following issues were identified during inspection:

* Missing values in `director`, `cast`, and `country`
* Missing values in `date_added`, `rating`, and `duration`
* No duplicate records were found

---

## Data Cleaning Steps Performed

1. Loaded and explored the dataset using Pandas.
2. Identified missing values using `isnull().sum()`.
3. Replaced missing values in:

   * `director`
   * `cast`
   * `country`

   with `"Unknown"`.
4. Removed rows containing missing values in:

   * `date_added`
   * `rating`
   * `duration`
5. Checked for duplicate records using `duplicated()`.
6. Inspected categorical columns using `unique()` to identify inconsistencies.
7. Converted the `date_added` column to datetime format using `pd.to_datetime()`.
8. Verified column names and data types.

---

## Skills Practiced

* Data Cleaning
* Data Preprocessing
* Missing Value Handling
* Duplicate Detection
* Data Type Conversion
* Pandas Fundamentals
* Dataset Inspection and Validation

---

## Files Included

* `data_cleaning.py` – Python script used for cleaning
* `netflix_titles.csv` – Original dataset
* `netflix_titles_cleaned.csv` – Cleaned dataset

---

## Outcome

The dataset was successfully cleaned and prepared for further analysis. Missing values were handled appropriately, duplicate records were checked, date formats were standardized, and data types were verified.
