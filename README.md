# 📘 CORD-19 Research Explorer

## 🚀 Project Overview
This project analyzes the **CORD-19 (COVID-19 Open Research Dataset)** metadata using Python and provides an **interactive Streamlit dashboard** for exploring scientific publications related to COVID-19.  

The main objectives of this project are:
- Clean and process the dataset
- Explore trends in COVID-19 publications
- Visualize key insights
- Build an interactive Streamlit app for exploration
- Allow users to filter publications and download results

---

## 📂 Dataset Description
The dataset is the metadata from CORD-19, containing information about scientific publications. Key columns include:

- `paper_title`: Title of the publication  
- `paper_url`: Link to the paper  
- `year`: Publication year  
- `dataset_name` / `dataset_url`: Dataset references  
- `source_organization`: Publisher, journal, or source  
- `author_list`: List of authors  
- `last_updated`: Last updated date  
- `description`: Short description of the dataset  

Some columns had missing values that were handled during data cleaning.

---

## 🧹 Data Cleaning
The following steps were applied to prepare the dataset:

1. **Handle Missing Values**  
   - Columns with missing values (e.g., `description`, `license`, `doi`) were filled with `"Not Available"`.

2. **Parse Dates**  
   - The `last_updated` column contained inconsistent formats (year only or full date).  
   - Dates were standardized and publication years were extracted.

3. **Filter Reasonable Years**  
   - Outlier years (e.g., 1700s) were removed. Only papers from **2000 onward** were analyzed.

4. **Save Cleaned Dataset**  
   - The cleaned dataset was saved as `metadata_cleaned.csv`.

---

## 📊 Analysis & Insights

### 1. Publications Over Time
- A clear rise in publications occurred from **2019 onward**, with a spike in **2020–2021** corresponding to the global COVID-19 outbreak.

### 2. Top Publishing Organizations
- The top 20 sources or journals were identified from the `source_organization` column.  
- Major contributors include research organizations and journals active in COVID-19 research.

### 3. Word Cloud of Titles
- A word cloud was generated from the paper titles, highlighting common themes such as:
  - COVID-19  
  - pandemic  
  - virus  
  - health  
  - clinical  

---

## 📊 Visualizations
The project includes the following visualizations:

- **Publications by Year**: Bar chart of number of publications per year  
- **Top Journals / Organizations**: Bar chart of top publishers  
- **Word Cloud**: Most frequent keywords in paper titles  

---

## 🖥 Streamlit Dashboard

### 🔧 Features:
- Interactive **year range slider** to filter publications  
- Preview of filtered dataset  
- Dynamic plots updating according to selected year range  
- Word cloud of paper titles  
- Bar chart of top journals/organizations  
- Download filtered dataset as CSV  

### ▶ How to Run:
1. Install required packages:

```bash
pip install streamlit pandas matplotlib wordcloud
streamlit run app.py
```

### 🧾 File Structure
```bash
CORD-19-Analysis/
│── app.py                     # Streamlit dashboard
│── metadata_cleaned.csv       # Cleaned dataset
│── README.md                  # Project documentation
│── CORD-19 Analysis.ipynb     # Jupyter notebook
│── filtered_metadata.csv      # Filtered dataset from app
```
### 🧠 Skills Demonstrated

* Data cleaning and preprocessing (Pandas)
* Handling missing values
* Date parsing and feature extraction
* Visualization (Matplotlib, Seaborn, WordCloud)
* Streamlit dashboard development
* Git & GitHub workflow

### 🙌 Acknowledgments
Dataset provided by Google AI / CORD-19 Initiative.
