import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_transactions(ocr_text):

    prompt = f"""
You are an expert financial transaction analyzer.

The following text was extracted from one or more bank statement screenshots using OCR.

OCR text may contain spelling mistakes, broken words, missing spaces and formatting issues.

Your task is:

1. Correct obvious OCR mistakes.
2. Extract every transaction.
3. Ignore balances, headings, account numbers and advertisements.
4. Return ONLY valid JSON.
5. Do NOT return markdown.
6. Do NOT explain anything.

Return this format:

[
    {{
        "date":"",
        "merchant":"",
        "amount":0,
        "category":""
    }}
]

Possible Categories:

Food
Travel
Shopping
Grocery
Medical
Fuel
Bills
Entertainment
Education
Investment
Transfer
ATM Withdrawal
Recharge
Subscription
Others

OCR TEXT:

{ocr_text}

"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        temperature=0,

        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]

    )

    result = response.choices[0].message.content

    result = result.replace("```json","")
    result = result.replace("```","")

    try:

        data = json.loads(result)

        return data

    except:

        return []