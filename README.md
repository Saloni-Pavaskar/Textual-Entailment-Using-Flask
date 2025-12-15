# Textual Entailment Using Flask

## Overview

Textual Entailment Using Flask is a web-based Natural Language Processing (NLP) application that determines the logical relationship between a **premise** and a **hypothesis**. The system classifies the relationship as **Entailment**, **Contradiction**, or **Neutral** using a pre-trained **RoBERTa model fine-tuned on the MNLI dataset**.

The application provides a simple user interface built with Flask, allowing users to input text pairs and receive real-time predictions with confidence scores.

---

## Features

* Textual entailment classification (Entailment / Contradiction / Neutral)
* Pre-trained **RoBERTa (MNLI)** model via Hugging Face Transformers
* Flask-based backend
* Clean and responsive UI using HTML & CSS
* Suitable for academic and learning purposes

---

## Technologies Used

* Python
* Flask
* Hugging Face Transformers
* HTML, CSS
* RoBERTa (MNLI)

---

## How to Run the Project

1. **Clone the repository**

```bash
git clone https://github.com/Saloni-Pavaskar/Textual-Entailment-Using-Flask.git
```

2. **Navigate to the project directory**

```bash
cd Textual-Entailment-Using-Flask
```

3. **Install dependencies**

```bash
pip install flask transformers torch
```

4. **Run the Flask app**

```bash
python app.py
```

5. **Open your browser and visit**

```
http://127.0.0.1:5000/
```

---

## Project Structure

```
textual_entailment/
│── app.py
│── model/
│   └── nli_model.py
│── templates/
│   └── index.html
│── static/
│   └── style.css
│── README.md
```

---

## Use Case

This project is useful for:

* Understanding Natural Language Inference (NLI)
* Learning Flask with NLP models
* Demonstrating NLP applications

---



⭐ If you like this project, feel free to star the repository!
