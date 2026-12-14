import { useCallback, useEffect, useState } from "react";
import Results from "./components/Results";

import {
  AlertTriangle,
  ArrowRight,
  Brain,
  CheckCircle2,
  Clock3,
  Code2,
  Lightbulb,
  Loader2,
  Play,
  RotateCcw,
  ShieldCheck,
  Sparkles,
  Wrench,
} from "lucide-react";

import "./App.css";

/* =========================================================
   API CONFIGURATION
========================================================= */
function normalizeAnalysisResponse(data) {
  if (!data?.analysis) return data;

  const analysis = data.analysis;

  if (data.language === "python" || analysis.algorithm_category) {
    return data;
  }

  const complexity = analysis.complexity_analysis?.analysis || {};
  const classification = analysis.algorithm_classification || {};

  return {
    ...data,
    analysis: {
      ...analysis,
      algorithm_category:
  classification.category || "Not classified",
classification_method:
  classification.method || "Not available",
      time_complexity:
        complexity.time_complexity || "O(unknown)",
      classification_confidence: null,
      confidence_level:
  classification.confidence_level || "Not available",
      complexity_reason:
        complexity.reason || "Heuristic analysis unavailable.",
      structural_features: analysis.structural_features || {},
      detected_issues: complexity.limitations || [],
    },
  };
}

const API_URL = (
  import.meta.env.VITE_API_URL ||
  "http://127.0.0.1:8000"
).replace(/\/$/, "");

/* =========================================================
   DEFAULT CODE
========================================================= */

const DEFAULT_CODE = `def find_max(arr):
    maximum = arr[0]

    for x in arr:
        if x > maximum:
            maximum = x

    return maximum`;

/* =========================================================
   FEATURE LABELS
========================================================= */

const FEATURE_LABELS = {
  function_count: "Function Count",
  for_loop_count: "For Loop Count",
  while_loop_count: "While Loop Count",
  if_count: "If Count",
  function_calls: "Function Calls",
  recursion: "Recursion",
  list_usage: "List Usage",
  dict_usage: "Dict Usage",
  sorting_usage: "Sorting Usage",
  max_loop_depth: "Max Loop Depth",
  indexing_usage: "Indexing Usage",
  range_usage: "Range Usage",
  append_usage: "Append Usage",
  string_method_usage: "String Method Usage",
  set_usage: "Set Usage",
  membership_usage: "Membership Usage",
  comparison_usage: "Comparison Usage",
};

/* =========================================================
   AI FEEDBACK CONFIG
========================================================= */

const FEEDBACK_META = {
  EXPLANATION: ["Explanation", Brain],
  ALGORITHM: ["Algorithm", Code2],
  COMPLEXITY: ["Complexity", Clock3],
  HINT: ["Hint", Lightbulb],
  IMPROVEMENT: ["Improvement", Wrench],
  NEXT_STEP: ["Next Step", ArrowRight],
};

/* =========================================================
   PARSE AI FEEDBACK
========================================================= */

function parseFeedback(feedback) {
  if (!feedback || typeof feedback !== "string") {
    return {};
  }

  const sections = {};
  const keys = Object.keys(FEEDBACK_META);

  keys.forEach((key, index) => {
    const marker = `${key}:`;
    const start = feedback.indexOf(marker);

    if (start === -1) {
      return;
    }

    const contentStart = start + marker.length;
    let contentEnd = feedback.length;

    for (let i = index + 1; i < keys.length; i += 1) {
      const next = feedback.indexOf(
        `${keys[i]}:`,
        contentStart
      );

      if (next !== -1 && next < contentEnd) {
        contentEnd = next;
      }
    }

    sections[key] = feedback
      .slice(contentStart, contentEnd)
      .trim();
  });

  return sections;
}

/* =========================================================
   COMPLEXITY COLOR
========================================================= */

function complexityClass(value = "") {
  if (value.includes("O(1)")) {
    return "good";
  }

  if (value.includes("O(n log")) {
    return "medium";
  }

  if (
    value.includes("O(n²)") ||
    value.includes("2^n")
  ) {
    return "warning";
  }

  if (value.includes("O(n)")) {
    return "good";
  }

  return "neutral";
}

/* =========================================================
   MAIN APP
========================================================= */

function App() {
  /* -------------------------------------------------------
     STATE
  ------------------------------------------------------- */

  const [code, setCode] = useState(DEFAULT_CODE);
  const [language, setLanguage] = useState("python");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [apiStatus, setApiStatus] = useState("checking");

  /* -------------------------------------------------------
     CHECK BACKEND
  ------------------------------------------------------- */

  const checkApi = useCallback(async () => {
    try {
      const response = await fetch(`${API_URL}/`);

      if (response.ok) {
        setApiStatus("online");
      } else {
        setApiStatus("offline");
      }
    } catch {
      setApiStatus("offline");
    }
  }, []);

  useEffect(() => {
    checkApi();
  }, [checkApi]);

  
  /* -------------------------------------------------------
     ANALYZE CODE
  ------------------------------------------------------- */

  const analyzeCode = async () => {
    const trimmedCode = code.trim();

    if (!trimmedCode) {
      setError(
        "Please enter code before starting the analysis."
      );
      setResult(null);
      return;
    }

setError("");
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(
        `${API_URL}/analyze`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            code: trimmedCode,
            language: language,
          }),
        }
      );

      let data;

      try {
        data = await response.json();
      } catch {
        throw new Error(
          "The API returned an invalid response."
        );
      }

      if (!response.ok) {
        throw new Error(
          data?.detail ||
            `Analysis failed with HTTP ${response.status}.`
        );
      }

      // Handle syntax validation errors
if (data?.success === false && data?.syntax_validation) {
  const validation = data.syntax_validation;

  const location = validation.line
    ? `Line ${validation.line}${
        validation.column
          ? `, Column ${validation.column}`
          : ""
      }: `
    : "";

  setError(`${location}${validation.error}`);
  setResult(null);
  setApiStatus("online");
  return;
}

// Handle valid Java/C++ syntax where analysis is pending
if (
  data?.analysis_status ===
  "syntax_validated_analysis_pending"
) {
  setResult(normalizeAnalysisResponse(data));
  setError("");
  setApiStatus("online");
  return;
}

// Handle complete Python analysis
if (data?.success && data?.analysis) {
  setResult(data);
  setError("");
  setApiStatus("online");
  return;
}

// Handle unexpected API response
throw new Error(
  "The API response did not contain a valid result."
);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to connect to the CodeMentor API."
      );

      setApiStatus("offline");
    } finally {
      setLoading(false);
    }
  };

  /* -------------------------------------------------------
     RESET
  ------------------------------------------------------- */

  const reset = () => {
  setCode(DEFAULT_CODE);
  setLanguage("python");
  setResult(null);
  setError("");
};
  /* -------------------------------------------------------
     DERIVED DATA
  ------------------------------------------------------- */

  const analysis = result?.analysis || null;

  const feedback = parseFeedback(
    result?.ai_feedback
  );

  const lines = Math.max(
    1,
    code.split("\n").length
  );

  const chars = code.length;

  /* -------------------------------------------------------
     RENDER
  ------------------------------------------------------- */

  return (
    <div className="app">

      {/* ===================================================
          HEADER
      =================================================== */}

      <header className="header">
        <div className="header-inner">

          <div className="brand">

            <div className="brand-icon">
              <Code2 size={22} />
            </div>

            <div>
              <strong>CodeMentor</strong>
              <span>
                Intelligent Programming Feedback
              </span>
            </div>

          </div>

          <div
            className={`api-status ${apiStatus}`}
            aria-live="polite"
          >
            <span />

            {apiStatus === "online"
              ? "API Ready"
              : apiStatus === "offline"
              ? "API Offline"
              : "Checking API"}
          </div>

        </div>
      </header>

      {/* ===================================================
          MAIN
      =================================================== */}

      <main className="container">

        {/* =================================================
            HERO
        ================================================= */}

        <section className="hero">

          <div className="kicker">
            <Brain size={15} />
            HYBRID CODE ANALYSIS
          </div>

          <h1>
            Analyze your code.
            <br />
            <span>Learn from it.</span>
          </h1>

          <p>
            CodeMentor combines static analysis,
            machine learning and AI-powered feedback
            to help you understand how your code works
            and how to improve it.
          </p>

          <div className="pipeline">
            <span>Parse</span>
            <i />
            <span>Classify</span>
            <i />
            <span>Analyze</span>
            <i />
            <span>Explain</span>
          </div>

        </section>

        {/* =================================================
            CODE EDITOR
        ================================================= */}

        <section className="card editor-card">

          <div className="section-head">

            <div>

              <div className="eyebrow">
                CODE INPUT
              </div>

              <h2>
                Analyze your {language === "cpp" ? "C++" : language === "java" ? "Java" : "Python"} code
              </h2>

              <p>
                Paste a function or algorithm for
                structural analysis and learning feedback.
              </p>

            </div>

            <button
              className="ghost-button"
              onClick={reset}
              type="button"
              disabled={loading}
            >
              <RotateCcw size={15} />
              Reset
            </button>

          </div>  
          <div className="language-selector">
  <label htmlFor="language">
    Programming Language
  </label>

  <select
    id="language"
    value={language}
    onChange={(event) => {
      setLanguage(event.target.value);
      setResult(null);
      setError("");
    }}
    disabled={loading}
  >
    <option value="python">Python</option>
    <option value="java">Java</option>
    <option value="cpp">C++</option>
  </select>
</div>
          <div className="editor-shell">

            <div className="editor-top">
  <span>
    {language === "python"
      ? "main.py"
      : language === "java"
      ? "Main.java"
      : "main.cpp"}
  </span>

  <b>
    {language === "python"
      ? "Python"
      : language === "java"
      ? "Java"
      : "C++"}
  </b>
</div>

            <div className="editor-area">

              <div className="gutter">
                {Array.from(
                  { length: lines },
                  (_, index) => (
                    <span key={index}>
                      {index + 1}
                    </span>
                  )
                )}
              </div>

              <textarea
                value={code}
                onChange={(event) =>
                  setCode(event.target.value)
                }
                spellCheck="false"
                autoCapitalize="off"
                autoCorrect="off"
                aria-label={`${language} code editor`}
placeholder={`Paste your ${
  language === "cpp" ? "C++" : language
} code here...`}
              />

            </div>

            <div className="editor-bottom">

              <div>
                {lines} lines
                <em />
                {chars} chars
              </div>

              <button
                className="primary-button"
                onClick={analyzeCode}
                disabled={
                  loading ||
                  !code.trim()
                }
                type="button"
              >

                {loading ? (
                  <>
                    <Loader2
                      size={17}
                      className="spin"
                    />
                    Analyzing...
                  </>
                ) : (
                  <>
                    <Play
                      size={17}
                      fill="currentColor"
                    />
                    Analyze Code
                  </>
                )}

              </button>

            </div>

          </div>

        </section>

        {/* =================================================
            ERROR
        ================================================= */}

        {error && (
          <div
            className="error-box"
            role="alert"
          >

            <AlertTriangle size={18} />

            <div>
              <strong>
                Analysis could not be completed
              </strong>

              <span>
                {error}
              </span>
            </div>

          </div>
        )}
        {result?.analysis_status ===
  "syntax_validated_analysis_pending" && (
  <div className="notice">
    <CheckCircle2 size={17} />

    <div>
      <strong>Syntax Validation Successful</strong>

      <span>
        {result.message}
      </span>
    </div>
  </div>
)}
        {result?.analysis && (
          <Results result={result} />
        )}

      </main>

      {/* =================================================
          FOOTER
      ================================================= */}

      <footer className="footer">

        <span>
          <strong>CodeMentor</strong>
          {" · "}
          Hybrid Static Analysis + ML + AI
        </span>

        <span>
          {language === "cpp" ? "C++" : language === "java" ? "Java" : "Python"} analysis prototype
        </span>

      </footer>

    </div>
  );
}

export default App;