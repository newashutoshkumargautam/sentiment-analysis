# Sentiment Analysis with Google Gemini 2.0 Flash

A powerful Python application that performs advanced text and sentiment analysis on CSV data using Google's state-of-the-art **Gemini 2.0 Flash** AI model.

## 🚀 Features

- **AI-Powered Analysis**: Leverages `gemini-2.0-flash` for virtually instant and deep text understanding.
- **Comprehensive Metrics**: Goes beyond simple positive/negative labels to provide:
  - **Sentiment & Score**: Polarity (-1 to +1) and classification.
  - **Confidence**: how certain the model is using a 0.0-1.0 scale.
  - **Emotional Tone**: e.g., "Frustrated", "Enthusiastic", "Sarcastic".
  - **Intent & Subject**: Understanding *why* something was written and *what* it is about.
  - **Entity Extraction**: Identifies key products, people, or places.
  - **Toxicity Check**: Safety score (0.0 to 1.0).
  - **Summary**: A concise 5-word summary of the text.
- **Robust Pipeline**: Handles CSV parsing, auto-installs dependencies, and includes error recovery.
- **Secure Configuration**: Uses `.env` for API key management.

## 🛠️ Setup & Installation

1.  **Clone or Download** this repository.
    ```bash
    git clone https://github.com/newashutoshkumargautam/sentiment-analysis
    cd sentiment-analysis
    ```

2.  **API Key Configuration**:
    - You need a Google Gemini API Key. Get one for free at [Google AI Studio](https://aistudio.google.com/).
    - Create a file named `.env` in the project folder.
    - Add your key:
      ```env
      GEMINI_API_KEY=your_actual_api_key_here
      ```

3.  **Dependencies**:
    The script automatically installs missing packages on the first run. Manually, you would need:
    ```bash
    pip install pandas google-generativeai python-dotenv
    ```

## 🏃 Usage

1.  **Prepare Input**:
    Update the `data.csv` file with the texts you want to analyze.
    ```csv
    text
    I love this product, it works great!
    This is the worst experience ever.
    ...
    ```

2.  **Run the Script**:
    ```bash
    python app.py
    ```

3.  **View Results**:
    Open the generated `output.csv` file to see the detailed analysis columns for every input row.

## 📊 Example Output

| Text | Sentiment | Score | Tone | Intent | Summary |
|------|-----------|-------|------|--------|---------|
| "I love this product!" | Positive | 0.9 | Enthusiastic | Feedback | Strong product endorsement |
| "It breaks every time." | Negative | -0.9 | Frustrated | Complaint | Product consistently fails |

## 📜 License
MIT License
