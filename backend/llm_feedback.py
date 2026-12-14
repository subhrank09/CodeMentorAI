
import os
import json

from dotenv import load_dotenv
from groq import Groq


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError(
        "GROQ_API_KEY not found. Check your .env file."
    )

if api_key == "YOUR_GROQ_API_KEY":
    raise RuntimeError(
        "GROQ_API_KEY still contains the placeholder."
    )


# =========================================================
# CODEMENTOR GROQ CLIENT
# =========================================================

client = Groq(api_key=api_key)


# =========================================================
# LANGUAGE CONFIGURATION
# =========================================================

LANGUAGE_NAMES = {
    "python": "Python",
    "java": "Java",
    "cpp": "C++"
}


# =========================================================
# GENERATE AI FEEDBACK
# =========================================================

def generate_feedback(code, analysis_report, language="python"):

    language = language.lower()

    language_name = LANGUAGE_NAMES.get(
        language, language.upper()
    )

    classification_method = analysis_report.get(
        "classification_method",
        "Machine Learning"
    )

    complexity_confidence = analysis_report.get(
        "complexity_confidence",
        "Not specified"
    )

    prompt = f"""
You are CodeMentor, an educational programming assistant.

Analyze the submitted {language_name} code and explain
the static analysis results to a student.

IMPORTANT RULES:

1. Do not change the algorithm category provided
   by the analysis.

2. Do not change the estimated time complexity.

3. Clearly distinguish between ML predictions,
   rule-based heuristic predictions and confirmed facts.

4. If classification uses a heuristic, explain that
   the category is an estimate and may be uncertain.

5. Do not claim that code was executed or benchmarked.

6. Explain the code in simple student-friendly language.

7. Do not immediately provide a complete replacement
   solution.

8. Give a conceptual hint first.

9. Mention detected issues only when they exist.

10. If complexity is uncertain, explicitly mention it.

11. Keep explanations technically accurate for
    {language_name}.

12. Do not invent structural features or code behavior.

STUDENT PROGRAMMING LANGUAGE:
{language_name}

STUDENT CODE:
{code}

STATIC ANALYSIS REPORT:
{json.dumps(analysis_report, indent=2, default=str)}

CLASSIFICATION METHOD:
{classification_method}

COMPLEXITY CONFIDENCE:
{complexity_confidence}

Return the response in exactly this structure:

EXPLANATION:
<Explain what the code does>

ALGORITHM:
<Explain the predicted algorithm category and its confidence>

COMPLEXITY:
<Explain the estimated time complexity and its limitations>

HINT:
<One useful conceptual hint>

IMPROVEMENT:
<One practical improvement suggestion>

NEXT_STEP:
<What the student should think about next>
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are CodeMentor, an educational "
                    "programming assistant. Be accurate, "
                    "clear and technically grounded."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=1000
    )

    return response.choices[0].message.content


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    sample_code = """
def find_max(arr):
    maximum = arr[0]
    for x in arr:
        if x > maximum:
            maximum = x
    return maximum
"""

    sample_analysis = {
        "algorithm_category": "Array",
        "time_complexity": "O(n)",
        "classification_method": "Random Forest",
        "structural_features": {
            "for_loop_count": 1,
            "if_count": 1
        }
    }

    feedback = generate_feedback(
        sample_code,
        sample_analysis,
        "python"
    )

    print("=" * 70)
    print("CODEMENTOR AI FEEDBACK")
    print("=" * 70)
    print(feedback)
    print("=" * 70)
