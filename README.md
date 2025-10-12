
# Bengaluru House Price Prediction 🏡

This project is an end-to-end machine learning solution for predicting house prices in Bengaluru, India. It involves data cleaning, feature engineering, model training, and deployment as an interactive web application using Gradio and Hugging Face Spaces.

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![UI Framework](https://img.shields.io/badge/UI-Gradio-orange)](https://www.gradio.app/)
[![Deployment](https://img.shields.io/badge/Deployed%20On-Hugging%20Face-yellow.svg)](https://huggingface.co/spaces)

---

## 🚀 Live Demo

You can try out the live application here:
**[https://huggingface.co/spaces/abbas-khan/Bengoloro_House_prediction](https://huggingface.co/spaces/abbas-khan/Bengoloro_House_prediction)**

### Application Preview
![Bengaluru House Price Prediction App](https://raw.githubusercontent.com/abbaskhan0345/Bengoloro_House_prediction_project/main/app_screenshot.png)
*(**Note**: I recommend taking a fresh screenshot of your Gradio app and naming it `app_screenshot.png` in your repository's root directory.)*

---

## 📋 Table of Contents

* [Project Overview](#-project-overview)
* [Tech Stack](#-tech-stack)
* [Directory Structure](#-directory-structure)
* [Setup and Installation](#-setup-and-installation)
* [Usage](#-usage)
* [Model Building Pipeline](#-model-building-pipeline)
* [Deployment to Hugging Face](#-deployment-to-hugging-face)

---

## 📝 Project Overview

The primary goal of this project is to create a reliable regression model that accurately predicts housing prices in Bengaluru. The model takes key features like location, total square feet, number of bathrooms, and BHK (Bedrooms, Hall, Kitchen) as input to estimate the price in Indian Rupees (Lakhs). The entire user interface is built with Gradio, providing a simple and intuitive way to interact with the model.

---

## 💻 Tech Stack

* **Programming Language:** Python
* **Data Manipulation & Analysis:** Pandas, NumPy
* **Data Visualization:** Matplotlib
* **Machine Learning:** Scikit-learn
* **Web UI Framework:** Gradio
* **Deployment:** Hugging Face Spaces

---

## 📂 Directory Structure

The project is organized as follows:

```

├── artifacts/
│   ├── banglore\_home\_prices\_model.pickle  \# Serialized ML model
│   └── columns.json                       \# Model column information
├── .gitignore                             \# Files to ignore for Git
├── Bengaluru\_House\_Data.csv               \# The raw dataset
├── Bengaluru\_House\_price\_prediction.ipynb \# Jupyter Notebook with all steps
├── README.md                              \# Project documentation (this file)
├── app.py                                 \# Gradio application script
└── requirements.txt                       \# Python dependencies

````
*(Note: The `app.py` script depends on a `utils.py` file containing helper functions like `load_saved_artifacts` and `price_predict`.)*

---

## ⚙️ Setup and Installation

To run this project on your local machine, please follow these steps:

**1. Clone the Repository:**
```bash
git clone [https://github.com/abbaskhan0345/Bengoloro_House_prediction_project.git](https://github.com/abbaskhan0345/Bengoloro_House_prediction_project.git)
cd Bengoloro_House_prediction_project
````

**2. Create and Activate a Virtual Environment (Recommended):**

  * **On macOS/Linux:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
  * **On Windows:**
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

**3. Install Dependencies:**
Install all the required libraries from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

-----

## 🚀 Usage

There are two main ways to interact with this project:

**1. Explore the Jupyter Notebook:**
The notebook contains the entire workflow, from data loading to model creation. It's the best place to understand the data processing and modeling steps.

```bash
jupyter notebook Bengaluru_House_price_prediction.ipynb
```

**2. Run the Local Gradio Application:**
To start the Gradio UI and use the web interface for predictions:

```bash
python app.py
```

This will launch a local web server. Open your browser and navigate to the URL provided in the terminal (usually `http://127.0.0.1:7860`).

-----

## 🧠 Model Building Pipeline

The machine learning model was developed through the following stages:

1.  **Data Cleaning:** Handled missing values by dropping rows with `NaN` entries.
2.  **Feature Engineering:**
      * Extracted the BHK (number of bedrooms) from the `size` column.
      * Converted `total_sqft` ranges (e.g., '1000 - 1200') into a single average value.
      * Created a `price_per_sqft` feature, which was crucial for outlier detection.
3.  **Dimensionality Reduction:** Grouped locations with fewer than 10 data points into an 'other' category to reduce noise.
4.  **Outlier Removal:**
      * Removed data points where the square feet per bedroom was less than 300.
      * Used the mean and one standard deviation to filter out extreme `price_per_sqft` values for each location.
      * Removed properties where a smaller BHK apartment was more expensive than a larger BHK apartment in the same location.
      * Removed instances where the number of bathrooms exceeded the number of bedrooms by more than one.
5.  **Model Selection:**
      * Trained and evaluated Linear Regression, Lasso, and Decision Tree models.
      * Used **GridSearchCV** to find the best hyperparameters.
      * **Linear Regression** was chosen as the final model due to its high and stable accuracy score (\~85%).
6.  **Model Export:** The trained model was saved as `banglore_home_prices_model.pickle`, and the feature columns were saved in `columns.json`.

-----

## ☁️ Deployment to Hugging Face

The model was deployed as an interactive web application using **Gradio** and **Hugging Face Spaces**.

  * **Application Logic:** The `app.py` script handles the entire application. It loads the saved model artifacts and defines the prediction logic.
  * **User Interface:** The UI is built entirely in Python using the **Gradio** library. It creates an intuitive interface with dropdowns, number inputs, and a prediction button, making it easy for users to interact with the model.
  * **Hugging Face Integration:** Deployment on Hugging Face Spaces is incredibly straightforward with Gradio. After creating a new Space, you simply upload your files (`app.py`, `requirements.txt`, and the `artifacts` folder). Hugging Face automatically detects the Gradio app, installs the dependencies, and hosts it as a public web application. This provides a seamless, serverless way to showcase the machine learning model.

<!-- end list -->

```
```
