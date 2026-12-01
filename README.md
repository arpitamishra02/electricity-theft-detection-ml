# ⚡ Electricity Theft Detection Using Machine Learning

This project is based on detecting possible electricity theft by analysing electricity consumption patterns using Machine Learning.

It uses five different ML algorithms to classify whether the given electricity consumption data indicates possible theft or no theft. A Streamlit application is also developed to make predictions through a simple user interface.

## Requirements

Before running the project, make sure you have installed:

- Python
- Git
- VS Code (recommended)

## How to Run the Project

Follow the steps given below to run this project on your system.

### 1. Clone the Repository

Open the terminal and run:

```bash
git clone https://github.com/arpitamishra02/electricity-theft-detection-ml.git
```

### 2. Open the Project Folder

```bash
cd electricity-theft-detection-ml
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows CMD:

```bash
.venv\Scripts\activate.bat
```

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

After activation, you should see `(.venv)` before your terminal path.

### 5. Install the Required Libraries

First, upgrade pip:

```bash
python -m pip install --upgrade pip
```

Then install all the libraries required for this project:

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

After installing the libraries, run:

```bash
python -m streamlit run app/app.py
```

### 7. Open the Application

Once the command runs successfully, a local URL will appear in the terminal.

Open this link in your browser:

```text
http://localhost:8501
```

The application will open, and you can start using it.

## How to Test the Application

1. Enter the electricity consumption details in the given input fields.
2. Submit the details for prediction.
3. The application will display the predicted result.
4. Check the prediction and the probabilities displayed by the application.

### Prediction Output

- `0` – No Theft
- `1` – Possible Electricity Theft

## Machine Learning Models Used

The following five algorithms were implemented and compared:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. K-Nearest Neighbors (KNN)
5. Support Vector Machine (SVM)

**Selected Model:** Random Forest

**Test Accuracy:** 92%

**ROC-AUC Score:** 0.965128

## Project Structure

The repository contains the following folders and files:

- `app/` – Contains the Streamlit application.
- `data/` – Contains the dataset used in the project.
- `models/` – Contains the trained models and preprocessing files.
- `notebooks/` – Contains the notebooks for data analysis, preprocessing and model training.
- `screenshots/` – Contains screenshots of the application and model results.
- `requirements.txt` – Contains the Python libraries required to run the project.
- `README.md` – Contains the project information and setup instructions.

You can access the dataset, notebooks, trained models and screenshots directly from the GitHub repository.

## Troubleshooting

**If Python is not recognized:** Check whether Python is installed and added to the system PATH.

**If a library is missing:** Activate the virtual environment and run:

```bash
python -m pip install -r requirements.txt
```

**If the application does not start:** Make sure you are inside the project folder and that the virtual environment is activated.

## Note

The application predicts possible electricity theft based on the available dataset. The prediction should not be considered final proof of electricity theft and requires further verification.

## GitHub Repository

https://github.com/arpitamishra02/electricity-theft-detection-ml
