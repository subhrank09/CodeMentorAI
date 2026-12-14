# CodeMentor – Intelligent Code Analysis & AI Learning Assistant

**A Hybrid Static Analysis and Machine Learning Framework for Automated Code Classification, Complexity Analysis and Intelligent Programming Feedback.**

CodeMentor is a multi-language programming analysis platform designed to help students understand the structure, algorithmic patterns and time complexity of their source code. It combines static code analysis, machine learning, heuristic-based classification and Generative AI to provide structured programming feedback.

Instead of simply checking whether code compiles or executes, CodeMentor analyzes its structure and provides insights into the likely algorithm category, estimated time complexity, detected patterns and possible improvements.

---

## Key Features

- **Multi-language Support:** Analyze source code written in Python, Java and C++.
- **Syntax Validation:** Uses Tree-sitter parsing to identify syntax errors before further analysis.
- **Structural Feature Extraction:** Extracts 17 structural features from source code.
- **Algorithm Classification:** Uses a Random Forest model for Python and language-specific heuristic classification for Java and C++.
- **Complexity Estimation:** Provides rule-based Big-O time-complexity estimates.
- **AI-Powered Learning Feedback:** Generates programming explanations and improvement suggestions using the Groq API.
- **Transparent Analysis:** Displays classification method and available confidence information.
- **Interactive Interface:** Presents analysis results through a React-based dashboard.

## System Architecture

```text
                 USER
                  |
                  v
        React + Vite Frontend
                  |
                  | HTTP POST /analyze
                  v
          FastAPI Backend
                  |
                  v
        Tree-sitter Parsing
                  |
          Syntax Validation
                  |
                  v
        Structural Feature Extraction
             (17 Features)
                  |
          +-------+--------+
          |                |
          v                v
       Python            Java / C++
          |                |
          v                v
     Random Forest      Heuristic
     + Narrow AST       Classification
        Rule                 |
          |                  |
          +--------+---------+
                   |
                   v
          Complexity Analysis
             (Big-O Rules)
                   |
                   v
          AI Feedback Generation
             Groq API
       openai/gpt-oss-120b
                   |
                   v
            JSON Response
                   |
                   v
          React Results Dashboard
```

## Technology Stack

### Frontend
- React 19
- Vite
- JavaScript
- CSS
- Lucide React

### Backend
- Python
- FastAPI
- Uvicorn
- Tree-sitter
- Python AST
- Pydantic

### Machine Learning and Analysis
- Scikit-learn
- Random Forest Classifier
- NumPy
- Pandas
- Rule-based heuristic analysis

### AI Integration
- Groq API
- `openai/gpt-oss-120b`

## How CodeMentor Works

The application follows a structured analysis pipeline.

### 1. Source Code Submission

The user selects a programming language and submits source code through the React frontend.

### 2. Syntax Parsing and Validation

The FastAPI backend receives the request and uses the appropriate Tree-sitter grammar to parse the submitted code.

If syntax errors are detected, the application returns an error response and stops the normal analysis pipeline.

### 3. Structural Feature Extraction

After successful parsing, the system extracts structural characteristics of the source code.

The Python machine-learning pipeline uses the following 17 features:

| Feature | Description |
|---|---|
| function_count | Number of function definitions |
| for_loop_count | Number of for loops |
| while_loop_count | Number of while loops |
| if_count | Number of conditional statements |
| function_calls | Function-call count |
| recursion | Recursion indicator |
| list_usage | List usage |
| dict_usage | Dictionary usage |
| sorting_usage | Sorting-related usage |
| max_loop_depth | Maximum nested-loop depth |
| indexing_usage | Indexing operations |
| range_usage | Range usage |
| append_usage | Append operations |
| string_method_usage | String-method usage |
| set_usage | Set usage |
| membership_usage | Membership operations |
| comparison_usage | Comparison expressions |

### 4. Algorithm Classification

CodeMentor uses language-specific classification approaches.

**Python**
- Random Forest classifier.
- 15 algorithm categories.
- 17 structural input features.
- A narrow AST-based rule for recognizing running maximum/minimum array-scan patterns.

**Java and C++**
- Language-specific structural feature extraction.
- Rule-based heuristic classification.
- The Python-trained Random Forest model is not directly applied to these languages.

The supported algorithm categories include:

1. Array
2. Dynamic Programming
3. Graph
4. Greedy
5. Hashing
6. Linked List
7. Queue
8. Recursion
9. Searching
10. Sliding Window
11. Sorting
12. Stack
13. String
14. Tree
15. Two Pointer

### 5. Complexity Analysis

The system estimates time complexity using structural and heuristic analysis.

Examples of supported complexity notations include:

- O(1) – Constant
- O(log n) – Logarithmic
- O(n) – Linear
- O(n log n) – Linearithmic
- O(n²) – Quadratic

The output is an informed estimate based on detected patterns, not a formal mathematical proof of complexity.

### 6. AI-Powered Learning Feedback

After static analysis, CodeMentor sends the submitted code and its analysis report to the configured Groq API model.

The AI feedback is organized into six sections:

1. Explanation
2. Algorithm
3. Complexity
4. Hint
5. Improvement
6. Next Step

The AI module acts as an educational assistant. Algorithm classification and complexity estimation are handled separately by the analysis pipeline.

---

## Project Structure

```text
CodeMentor/
│
├── backend/
│   ├── main.py
│   ├── analyzer.py
│   ├── complexity_analyzer.py
│   ├── feature_extractor.py
│   ├── multilang_parser.py
│   ├── multilang_feature_extractor.py
│   ├── multilang_complexity_analyzer.py
│   ├── multilang_classifier.py
│   ├── syntax_validator.py
│   ├── llm_feedback.py
│   ├── train_model.py
│   ├── predict.py
│   ├── dataset_features.py
│   ├── generate_multilang_dataset.py
│   ├── generate_java_cpp_dataset.py
│   ├── algorithm_classifier.pkl
│   ├── dataset.csv
│   ├── extracted_features.csv
│   ├── multilang_dataset.csv
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── CodeEditor.jsx
│   │   │   ├── Header.jsx
│   │   │   └── Results.jsx
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.css
│   │
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── .env.example
│
├── .gitignore
└── README.md
```

*The structure above describes the principal project files. Keep the actual repository tree synchronized with the files included in your final submission.*

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.9 or later
- Node.js and npm
- Git
- A Groq API key for AI feedback functionality

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CodeMentor.git
cd CodeMentor
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Backend Environment Variables

Create a `.env` file inside the backend directory.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own API key.

**Security:** Never commit your actual `.env` file or expose API keys in public repositories.

### 4. Start the Backend Server

From the backend directory:

```bash
uvicorn main:app --reload
```

The backend should be available at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file inside the frontend directory:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the development server:

```bash
npm run dev
```

The frontend should be available at:

```text
http://localhost:5173
```

---

## API Overview

### Analyze Source Code

**Endpoint**

```http
POST /analyze
```

**Example request**

```json
{
  "code": "def find_max(arr):\n    maximum = arr[0]\n    for x in arr:\n        if x > maximum:\n            maximum = x\n    return maximum",
  "language": "python"
}
```

The backend processes the submitted code and returns the analysis results.

Depending on the language and analysis outcome, the response can contain:

- Syntax validation status
- Algorithm category
- Classification method
- Available classification confidence
- Estimated time complexity
- Complexity explanation
- Structural features
- Detected patterns and issues
- AI feedback and feedback status

Refer to the FastAPI documentation at `/docs` for the actual request and response schema.

---

## Dataset and Machine Learning

The current Python Random Forest model uses a controlled, generated dataset containing 1,500 samples across 15 algorithm categories.

The multilingual experimental dataset contains 90 generated examples:

- 30 Python examples
- 30 Java examples
- 30 C++ examples

These datasets support development and experimentation.

The current training data contains duplicate code examples, so the initial synthetic evaluation results should not be interpreted as evidence of reliable real-world generalization.

The Java and C++ classification components currently use heuristic rules rather than the Python-trained Random Forest model.

---

## Limitations

CodeMentor is an educational code-analysis prototype, not a complete compiler or formal code-verification system.

Current limitations include:

- The submitted programs are not compiled or executed.
- Syntax validation does not guarantee logical correctness.
- Complexity analysis is heuristic-based and may not accurately handle every loop-bound or recursion pattern.
- Algorithm classification may be inaccurate for ambiguous or unusual implementations.
- The Python training dataset is generated and contains duplicate examples.
- Java and C++ currently use heuristic classification.
- AI-generated feedback may contain inaccuracies.
- Overall real-world classification accuracy has not been established.

---

## Future Enhancements

Potential improvements include:

1. Building larger, independently labelled real-world datasets.
2. Training dedicated Random Forest models for Java and C++.
3. Improving feature extraction and algorithm classification.
4. Adding control-flow and data-flow analysis.
5. Improving loop-bound and recursion complexity estimation.
6. Introducing sandboxed compilation and execution.
7. Improving train, validation and test data separation.
8. Calibrating prediction confidence.
9. Adding automated unit-test generation.
10. Evaluating AI feedback for correctness and usefulness.

---

## Academic Project

**Project:** CodeMentor  
**Project Type:** Minor Project – Computer Science and Engineering  
**Institute:** Birla Institute of Technology, Mesra – Off-Campus Deoghar  
**Department:** Computer Science and Engineering  
**Project Guide:** Dr. Apurvanand Sahay

### Contributors

- Subhrank Priya
- Rohan Kumar

---

**CodeMentor – Understand Code. Discover Algorithms. Learn Better.**
