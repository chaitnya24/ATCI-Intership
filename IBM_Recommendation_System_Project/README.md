
# IBM Recommendation System Project

## Overview
This project builds a recommendation system for IBM Watson Studio articles.

It includes:
1. Exploratory Data Analysis
2. Rank-Based Recommendations
3. User-User Collaborative Filtering
4. Content-Based Filtering (TF-IDF + KMeans)
5. Matrix Factorization using SVD

## Project Structure
- `Recommendations_with_IBM.ipynb` – Jupyter notebook containing the full exploratory analysis and recommendation system implementation
- `project_tests.py` – helper file containing unit tests for notebook functions
- `requirements.txt` – list of required Python libraries
- `data/` – directory holding the interaction dataset
- pickled files (`top_5.p`, `top_10.p`, `top_20.p`) used by the tests

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open and execute the notebook `Recommendations_with_IBM.ipynb` using JupyterLab/Notebook.  The notebook is self‑contained and rebuilds all intermediate objects.
