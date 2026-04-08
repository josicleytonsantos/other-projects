# 🚀 ETL Pipeline with Generative AI

## 📌 Overview

This project demonstrates a complete **ETL (Extract, Transform, Load) pipeline** built with Python and enhanced with **Generative AI** to create personalized financial recommendations.

The main goal is to demonstrate how data engineering and AI can be combined to build **scalable, resilient, and production-ready data pipelines** with real-world applications.

---

## 🔄 ETL Pipeline

### 1. Extract

Data is extracted from a CSV file using **Pandas**.
The dataset contains basic customer information such as:

* ID
* Name
* Account balance
* Credit limit

---

### 2. Transform

This project supports two modes for data transformation:

* **AI Mode (OpenAI API)**: Generates personalized financial recommendations using a language model.
* **Fallback Mode (Local Logic)**: Generates recommendations using predefined business rules (no API required).

This approach ensures the pipeline works even when external APIs are unavailable, rate-limited, or costly.

The mode can be controlled via a configuration flag in the code.

---

### 3. Load

The transformed data (including generated recommendations) is saved into a new CSV file.

---

## 🛠️ Technologies Used

* Python
* Pandas
* OpenAI API
* python-dotenv

---

## ⚙️ Configuration

You can enable or disable AI usage by changing the following variable in `transform.py`:

```python
USE_AI = False
```

* `True` → Uses OpenAI API (requires API key and billing)
* `False` → Uses local fallback logic (no external dependency)

This design makes the pipeline more robust and suitable for real-world environments.

---

## ⚠️ Notes

* The OpenAI API may require billing to be enabled.
* To avoid unnecessary costs or quota issues, the project includes a fallback mode that simulates AI behavior.
* This ensures the ETL pipeline runs successfully in any environment.

---

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/SEU-USUARIO/etl-ai-project.git
cd etl-ai-project
```

---

### 2. Create and activate a virtual environment

#### Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. (Optional) Set your OpenAI API Key

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_api_key_here
```

> This step is only required if `USE_AI = True`.

---

### 5. Run the pipeline

```bash
python src/main.py
```

---

## 📊 Output

After running the pipeline, a new file will be generated:

```
data/output.csv
```

This file contains the original user data along with personalized financial recommendations.

---

## 💡 Key Highlights

* End-to-end ETL pipeline implementation
* Integration with Generative AI (optional)
* Fallback mechanism for reliability
* Clean and modular code structure
* Real-world use case: financial recommendation system

---

## 💡 Design Decisions

* Implemented a fallback mechanism to ensure the pipeline works without external dependencies
* Designed a modular ETL architecture for scalability and maintainability
* Introduced feature toggling (AI vs Local) to simulate real-world production scenarios

---

## 🚀 Future Improvements

* Integrate with a real API instead of CSV files
* Store data in a database (PostgreSQL or SQLite)
* Expose the pipeline as an API using FastAPI
* Add logging and monitoring for observability

---

## 👨‍💻 Author

**Josicleyton Santos**
Production Engineer & M.Sc. in Computer Science
Focus: Data Science, Optimization, and Computational Intelligence