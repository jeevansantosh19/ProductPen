from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
import os

# Application Setup
application = Flask(__name__)

# Load Environment Variables
load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("API_KEY")
)

# Home Page
@application.route('/')
def home():
    return render_template('home.html')


# About Page
@application.route('/about')
def about():
    return render_template('about.html')


# Analyze Product Page
@application.route('/analyze', methods=['GET', 'POST'])
def analyze():

    if request.method == 'POST':

        product_name = request.form['product_name']
        product_category = request.form['product_category']

        prompt = f"""
You are ProductPen AI, a retail product intelligence assistant.

Analyze the following product:

Product Name: {product_name}
Product Category: {product_category}

Generate a professional product analysis report.

Include the following sections:

Product Overview
Key Features
Technical Specifications
Target Audience
Benefits
Limitations
Use Cases
Competitor Alternatives
Retail Recommendation
Overall Rating

Formatting Instructions:

- Use HTML formatting.
- Make all section headings bold using <b></b>.
- Use <br> tags for line breaks.
- Do not use Markdown.
- Do not use JSON.
- Keep the report professional and easy to read.

Example:

<b>Product Overview:</b><br>
Text here...

<br><br>

<b>Key Features:</b><br>
Text here...

<br><br>

<b>Technical Specifications:</b><br>
Text here...
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        analysis_result = response.text

        return render_template(
            'result.html',
            product_name=product_name,
            product_category=product_category,
            analysis_result=analysis_result
        )

    return render_template('analyze.html')


# Run Application
if __name__ == "__main__":
    application.run(debug=True)