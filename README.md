# CodeAlpha_AI_Tools

CodeAlpha internship project - Task 1 and Task 2.

**Task 1:** Language Translation Tool  
**Task 2:** College FAQ Chatbot

## Setup

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords')"
```

## Run

Task 1:
```
streamlit run task1_translation/app.py
```

Task 2:
```
streamlit run task2_faq_chatbot/app.py --server.port 8502
```

## Author

Neel Patel
