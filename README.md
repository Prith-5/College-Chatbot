🤖 Agni College Campus Assistant Chatbot

An NLP-powered, full-stack web chatbot designed for Agni College of Technology. This assistant helps students, parents, and prospective applicants get instant, accurate answers regarding admissions, placements, engineering departments, bus timings, and campus facilities.

✨ Key Features

Typo Tolerance (difflib): Automatically detects and corrects spelling mistakes against the domain vocabulary before processing (e.g., "placemnts" or "caneten" still match accurately).

Semantic Intent Classification (scikit-learn): Uses TF-IDF Vectorization and Cosine Similarity instead of rigid if/else rules to understand natural sentence phrasing.

Decoupled Knowledge Base: All intents, training patterns, and responses are stored in a clean knowledge_base.json file, allowing campus info to be updated without modifying Python code.

Interactive & Responsive UI: Styled in Agni College's signature blue-and-yellow theme, featuring animated typing indicators, clickable quick-reply chips, and auto-linked URLs and email addresses.

🛠️ Tech Stack

Backend: Python, Flask

NLP & Machine Learning: scikit-learn (TF-IDF, Cosine Similarity), NumPy, difflib

Frontend: HTML5, CSS3, Vanilla JavaScript

📂 Project Structure

College-Chatbot/
├── app.py                 # Flask server & NLP inference engine
├── knowledge_base.json    # Structured intents, patterns & responses
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
└── templates/
    ├── index.html           # College landing page
    └── chatbot.html         # Interactive chatbot interface


🚀 Getting Started

1. Clone the Repository

git clone https://github.com/your-username/agni-college-chatbot.git
cd agni-college-chatbot


2. Create and Activate a Virtual Environment

Windows (Command Prompt):

python -m venv venv
venv\Scripts\activate


macOS / Linux:

python3 -m venv venv
source venv/bin/activate


3. Install Dependencies

pip install flask scikit-learn numpy


4. Run the Application

python app.py


5. Open in Browser

Navigate to:

Home Page: http://127.0.0.1:5000/

Chatbot Interface: http://127.0.0.1:5000/chatbot

📝 Customizing the Knowledge Base

To add new questions or update college details, edit knowledge_base.json:

{
  "tag": "topic_name",
  "patterns": ["sample question 1", "sample question 2"],
  "response": "Your chatbot reply here.",
  "suggestions": ["Next Button 1", "Next Button 2"]
}


Restart the Flask server (python app.py) to retrain the TF-IDF vectorizer with your updated data.

🔮 Future Enhancements

Embed as a floating chat widget on the main college portal.

Log low-confidence queries to a database to continuously expand training patterns.

Deploy live via Render or PythonAnywhere.
