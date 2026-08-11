# SpendSense AI

## Overview

SpendSense AI is an AI-powered expense analysis application built using Streamlit. The application allows users to upload screenshots of bank statements or transaction history and automatically extracts transaction details using OCR (Optical Character Recognition). The extracted information is then processed by a Large Language Model (Groq Llama) to categorize expenses into meaningful categories such as Food, Travel, Grocery, Shopping, Medical, Bills, Entertainment, Education, Fuel, and Others.

The application provides an easy-to-understand dashboard with expense summaries, visual charts, transaction tables, and downloadable CSV reports.

---

## Features

* Upload one or more bank statement screenshots.
* Extract transaction details using OCR.
* Categorize expenses using a Large Language Model.
* Display total expenses and transaction count.
* Show category-wise expense distribution.
* Generate bar and pie charts for spending analysis.
* Export processed transactions as a CSV file.
* Provide AI-generated spending insights.

---

## Technologies Used

* Python
* Streamlit
* EasyOCR
* Groq API (Llama Model)
* Pandas
* Plotly
* Pillow
* NumPy
* Python Dotenv

---

## Project Structure

```
SpendSense-AI/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
└── styles/
    └── style.css
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd SpendSense-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows:

```bash
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add:

```text
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open automatically in your web browser.

---

## How It Works

1. Upload one or more screenshots containing bank transactions.
2. OCR extracts the text from each uploaded image.
3. The extracted text is sent to the Groq LLM.
4. The LLM identifies transaction details and categorizes each expense.
5. The application displays:

   * Total spending
   * Transaction summary
   * Category-wise analysis
   * Interactive charts
   * Downloadable CSV report

---

## Expense Categories

* Food
* Travel
* Grocery
* Shopping
* Medical
* Bills
* Entertainment
* Education
* Fuel
* Others

---

## Future Enhancements

* Support PDF bank statements.
* Monthly and yearly expense tracking.
* Merchant recognition and recurring payment detection.
* Budget planning and spending alerts.
* User authentication and cloud storage.
* Multi-language OCR support.

---

## License

This project is developed for educational and learning purposes. It may be modified and extended for personal or academic use.

---

## Author

Developed as an AI-powered expense analysis project using Streamlit, EasyOCR, and Groq.
