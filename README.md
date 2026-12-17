# Customer Segmentation using K-Means Clustering

## Project Overview
This project uses the K-Means Clustering algorithm to segment mall customers based on their annual income and spending score.

The goal is to identify different customer groups and understand their spending behaviour.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Matplotlib
- Streamlit
- Jupyter Notebook

## Dataset
**Mall Customers Dataset**

Features used:
- Annual Income (k$)
- Spending Score (1-100)

## Algorithm
K-Means Clustering

The model groups customers into 5 clusters based on their income and spending score.

## Project Structure

```text
Customer-Segmentation/
│
├── app.py
├── cluster.ipynb
├── Mall_Customers.csv
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/nehasri10-4/Customer-Segmentation.git
```

### 2. Install required libraries

```bash
python -m pip install pandas scikit-learn matplotlib streamlit
```

### 3. Run the Streamlit application

```bash
python -m streamlit run app.py
```

### 4. Upload the dataset

Upload `Mall_Customers.csv` in the application and click **Perform Segmentation**.

## Output
- Customer groups generated using K-Means.
- Cluster labels for each customer.
- Scatter plot showing customer segments.

## Author
Nehasri

GitHub: https://github.com/nehasri10-4
