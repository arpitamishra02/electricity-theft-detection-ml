# ⚡ Electricity Theft Detection Using Machine Learning

An AI-based application that analyses electricity consumption patterns and predicts possible electricity theft using Machine Learning.

## Requirements
- Python 3.14.2
- Git
- VS Code (recommended)

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/arpitamishra02/electricity-theft-detection-ml.git
```

**2. Open the project folder**
```bash
cd electricity-theft-detection-ml
```

**3. Create a virtual environment**
```bash
python -m venv .venv
```

**4. Activate the environment (Windows)**
```bash
.venv\Scripts\activate
```

**5. Install dependencies**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**6. Run the application**
```bash
python -m streamlit run app/app.py
```

**7. Open the URL displayed in your terminal:**
```text
http://localhost:8501
```

## Machine Learning Models
1. Logistic Regression
2. Decision Tree
3. Random Forest
4. K-Nearest Neighbors (KNN)
5. Support Vector Machine (SVM)

**Selected Model:** Random Forest  
**Test Accuracy:** 92%

## Project Structure
- `app/` – Streamlit application
- `data/` – Dataset and processed data
- `models/` – Trained model and preprocessing files
- `notebooks/` – EDA, preprocessing and model training
- `screenshots/` – Project screenshots

## Prediction
- `0` – No Theft
- `1` – Possible Electricity Theft

**Note:** Predictions are based on the available dataset and are not conclusive proof of electricity theft.

## GitHub
https://github.com/arpitamishra02/electricity-theft-detection-ml