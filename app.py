import sys
import subprocess
import time
import os

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Try importing required packages, install if missing
try:
    import pandas as pd
    import google.generativeai as genai
    from dotenv import load_dotenv
except ImportError:
    print("Installing required packages...")
    try:
        import pandas as pd
    except ImportError:
        install("pandas")
        import pandas as pd
    
    try:
        import google.generativeai as genai
    except ImportError:
        install("google-generativeai")
        import google.generativeai as genai

    try:
        from dotenv import load_dotenv
    except ImportError:
        install("python-dotenv")
        from dotenv import load_dotenv

def get_api_key():
    load_dotenv()
    return os.getenv("GEMINI_API_KEY")

import json

import json

def analyze_sentiment_gemini(text, model):
    prompt = f"""
    You are an advanced text analytics engine. 
    Analyze the following text in extreme detail.
    Return the result strictly as a valid JSON object. Do not add markdown formatting or code blocks.
    
    The JSON object must have EXACTLY these keys:
    - "sentiment": "Positive", "Negative", or "Neutral"
    - "score": A float between -1.0 (Very Negative) and 1.0 (Very Positive)
    - "note": A short note about any nuance in the text
    - "language": Detected language code (e.g., "en", "es")
    - "entities": A list of strings representing key entities mentioned (e.g., product names, people)
    - "confidence": A float between 0.0 and 1.0 representing your certainty
    - "sentiment_details": A detailed breakdown (e.g., "Strongly Positive due to superlatives")
    - "tone": A descriptor of the emotional tone (e.g., "Sarcastic", "Professional", "Angry")
    - "intent": The apparent intent of the writer (e.g., "Feedback", "Complaint", "Inquiry")
    - "subject": The main subject or topic of the text
    - "toxicity": A float between 0.0 (Safe) and 1.0 (Toxic/Offensive)
    - "sentiment_rationale": A logical reasoning for the assigned sentiment
    - "summary": A very brief 5-word summary of the text content

    Text: "{text}"
    """
    try:
        response = model.generate_content(prompt)
        # Clean response text in case it contains markdown code blocks
        clean_text = response.text.strip().replace('```json', '').replace('```', '')
        return json.loads(clean_text)
    except Exception as e:
        return {
            "sentiment": "Error",
            "score": 0.0,
            "note": "Analysis failed",
            "language": "unknown",
            "entities": [],
            "confidence": 0.0,
            "sentiment_details": str(e),
            "tone": "N/A",
            "intent": "N/A",
            "subject": "N/A",
            "toxicity": 0.0,
            "sentiment_rationale": "API Error",
            "summary": "Error"
        }

def main():
    input_file = 'data.csv'
    output_file = 'output.csv'
    
    api_key = get_api_key()
    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env file.")
        print("Please create a .env file with GEMINI_API_KEY=your_key_here")
        return

    genai.configure(api_key=api_key)
    
    # Check for available models for debugging
    try:
        print("Checking available models...")
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)
    except Exception as e:
        print(f"Error listing models: {e}")

    model = genai.GenerativeModel("gemini-2.0-flash")

    try:
        # Read the file line by line to handle commas correctly
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip()]
        
        # Create DataFrame
        if lines and lines[0].lower() == 'text':
            df = pd.DataFrame(lines[1:], columns=['text'])
        else:
            df = pd.DataFrame(lines, columns=['text'])

        print(f"Read {len(df)} lines of data. Analyzing with Gemini (Detailed Mode)...")
        
        # Apply sentiment analysis
        results = []
        for index, row in df.iterrows():
            text = row['text']
            print(f"Analyzing: {text[:30]}...")
            analysis = analyze_sentiment_gemini(text, model)
            results.append(analysis)
            time.sleep(1) 

        # Create new columns from the JSON results
        df_results = pd.DataFrame(results)
        df_final = pd.concat([df, df_results], axis=1)

        # Save to output file
        df_final.to_csv(output_file, index=False)
        print(f"Sentiment analysis completed. Detailed results saved to {output_file}")
        print("\nSample results:")
        print(df_final.head())

    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
