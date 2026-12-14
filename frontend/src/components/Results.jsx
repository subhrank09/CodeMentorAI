import "./Results.css";
import {
  AlertTriangle,
  ArrowRight,
  Brain,
  CheckCircle2,
  Clock3,
  Code2,
  Lightbulb,
  ShieldCheck,
  Sparkles,
  Wrench,
} from "lucide-react";

/* =========================================================
   FEATURE LABELS
========================================================= */

const LABELS = {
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
  EXPLANATION: {
    title: "Explanation",
    icon: Brain,
  },

  ALGORITHM: {
    title: "Algorithm",
    icon: Code2,
  },

  COMPLEXITY: {
    title: "Complexity",
    icon: Clock3,
  },

  HINT: {
    title: "Hint",
    icon: Lightbulb,
    highlight: true,
  },

  IMPROVEMENT: {
    title: "Improvement",
    icon: Wrench,
  },

  NEXT_STEP: {
    title: "Next Step",
    icon: ArrowRight,
  },
};

/* =========================================================
   PARSE AI FEEDBACK
========================================================= */

function formatFeedback(text) {
  if (!text) {
    return {};
  }

  const sections = {};

  const patterns = Object.keys(
    FEEDBACK_META
  );

  patterns.forEach(
    (section, index) => {
      const marker = `${section}:`;

      const start =
        text.indexOf(marker);

      if (start === -1) {
        return;
      }

      const contentStart =
        start + marker.length;

      let contentEnd =
        text.length;

      for (
        let i = index + 1;
        i < patterns.length;
        i += 1
      ) {
        const next =
          text.indexOf(
            `${patterns[i]}:`,
            contentStart
          );

        if (
          next !== -1 &&
          next < contentEnd
        ) {
          contentEnd = next;
        }
      }

      sections[section] =
        text
          .slice(
            contentStart,
            contentEnd
          )
          .trim();
    }
  );

  return sections;
}

/* =========================================================
   COMPLEXITY COLOR
========================================================= */

function complexityTone(
  complexity = ""
) {
  if (
    complexity.includes("O(1)")
  ) {
    return "tone-good";
  }

  if (
    complexity.includes(
      "O(n log"
    )
  ) {
    return "tone-medium";
  }

  if (
    complexity.includes("O(n²)") ||
    complexity.includes("2^n")
  ) {
    return "tone-warning";
  }

  if (
    complexity.includes(
      "unknown"
    )
  ) {
    return "tone-neutral";
  }

  if (
    complexity.includes("O(n)")
  ) {
    return "tone-good";
  }

  return "tone-neutral";
}

/* =========================================================
   CONFIDENCE COLOR
========================================================= */

function confidenceTone(
  level = ""
) {
  if (level === "High") {
    return "confidence-high";
  }

  if (level === "Moderate") {
    return "confidence-medium";
  }

  return "confidence-low";
}

/* =========================================================
   SECTION HEADER
========================================================= */

function SectionHeader({
  icon: Icon,
  eyebrow,
  title,
}) {
  return (
    <div className="section-title">

      <div className="section-title-icon">
        <Icon size={17} />
      </div>

      <div>

        {eyebrow && (
          <span className="section-eyebrow">
            {eyebrow}
          </span>
        )}

        <h3>
          {title}
        </h3>

      </div>

    </div>
  );
}

/* =========================================================
   SUMMARY CARD
========================================================= */

function SummaryCard({
  icon: Icon,
  label,
  children,
}) {
  return (
    <article className="summary-card">

      <div className="summary-icon">
        <Icon size={19} />
      </div>

      <div className="summary-content">

        <span>
          {label}
        </span>

        {children}

      </div>

    </article>
  );
}

/* =========================================================
   STRUCTURAL FEATURES
========================================================= */

function StructuralFeatures({
  features = {},
}) {
  return (
    <section className="surface result-section">

      <SectionHeader
        icon={Code2}
        eyebrow="STRUCTURE"
        title="Structural Features"
      />

      <div className="feature-grid">

        {Object.entries(
          features
        ).map(
          ([key, value]) => (
            <div
              className="feature-item"
              key={key}
            >

              <span>
                {LABELS[key] ||
                  key
                    .replaceAll(
                      "_",
                      " "
                    )
                    .replace(
                      /\b\w/g,
                      (char) =>
                        char.toUpperCase()
                    )}
              </span>

              <strong>
                {String(value)}
              </strong>

            </div>
          )
        )}

      </div>

    </section>
  );
}

/* =========================================================
   DETECTED ISSUES
========================================================= */

function Issues({
  issues = [],
}) {
  return (
    <section className="surface result-section">

      <SectionHeader
        icon={AlertTriangle}
        eyebrow="RULE CHECKS"
        title="Detected Issues"
      />

      {issues.length > 0 ? (
        <div className="issue-list">

          {issues.map(
            (issue, index) => (
              <div
                className="issue-item"
                key={`${issue}-${index}`}
              >

                <AlertTriangle
                  size={17}
                />

                <span>
                  {issue}
                </span>

              </div>
            )
          )}

        </div>
      ) : (
        <div className="empty-success">

          <CheckCircle2
            size={18}
          />

          <div>

            <strong>
              No basic issues detected
            </strong>

            <span>
              The configured rule
              checks did not flag
              this code.
            </span>

          </div>

        </div>
      )}

    </section>
  );
}


/* =========================================================
   SAFE INLINE MARKDOWN RENDERER
========================================================= */

function renderInlineMarkdown(value) {
  const parts = String(value ?? "").split(
    /(\*\*[\s\S]+?\*\*|(?<!\*)\*[^*\n]+?\*(?!\*)|`[^`\n]+`)/g
  );

  return parts.map((part, index) => {
    if (part.startsWith("**") && part.endsWith("**") && part.length > 4) {
      return <strong key={index}>{part.slice(2, -2)}</strong>;
    }

    if (part.startsWith("*") && part.endsWith("*") && part.length > 2) {
      return <em key={index}>{part.slice(1, -1)}</em>;
    }

    if (part.startsWith("`") && part.endsWith("`") && part.length > 2) {
      return <code key={index}>{part.slice(1, -1)}</code>;
    }

    return part.replace(/\*\*/g, "");
  });
}

/* =========================================================
   AI FEEDBACK
========================================================= */

function AIFeedback({
  feedback,
}) {
  /* ---------------------------------------
     AI unavailable
  --------------------------------------- */

  if (!feedback) {
    return (
      <section className="ai-panel">

        <div className="ai-heading">

          <div className="ai-icon">
            <Sparkles size={20} />
          </div>

          <div>

            <span className="section-eyebrow">
              LEARNING LAYER
            </span>

            <h3>
              AI Learning Feedback
            </h3>

            <p>
              Local analysis completed,
              but AI feedback is
              currently unavailable.
            </p>

          </div>

        </div>

        <div className="ai-unavailable">

          <AlertTriangle
            size={18}
          />

          <span>
            AI feedback could not
            be generated. The static
            analysis results above
            are still available.
          </span>

        </div>

      </section>
    );
  }

  const parsed =
    formatFeedback(feedback);

  return (
    <section className="ai-panel">

      {/* HEADER */}

      <div className="ai-heading">

        <div className="ai-icon">
          <Sparkles size={20} />
        </div>

        <div>

          <span className="section-eyebrow">
            LEARNING LAYER
          </span>

          <h3>
            AI Learning Feedback
          </h3>

          <p>
            Personalized explanation
            generated from the
            analysis report.
          </p>

        </div>

      </div>

      {/* FEEDBACK GRID */}

      <div className="feedback-grid">

        {Object.entries(
          FEEDBACK_META
        ).map(
          ([key, meta]) => {

            const content =
              parsed[key];

            if (!content) {
              return null;
            }

            const Icon =
              meta.icon;

            return (
              <article
                key={key}
                className={`feedback-card ${
                  meta.highlight
                    ? "highlight"
                    : ""
                }`}
              >

                <div className="feedback-card-title">

                  <Icon size={16} />

                  {meta.title}

                </div>

                <p>
                  {renderInlineMarkdown(content)}
                </p>

              </article>
            );
          }
        )}

      </div>

    </section>
  );
}

/* =========================================================
   MAIN RESULTS COMPONENT
========================================================= */

export default function Results({
  result,
}) {
  if (
    !result ||
    !result.analysis
  ) {
    return null;
  }

  const analysis =
    result.analysis;

  const confidenceAvailable =
  analysis.classification_confidence !== null &&
  analysis.classification_confidence !== undefined;

const confidence = confidenceAvailable
  ? Number(analysis.classification_confidence)
  : null;

const classificationMethod =
  analysis.classification_method ||
  "Rule-based heuristic";

  const confidenceLevel =
    analysis.confidence_level ||
    "Unknown";

  const complexity =
    analysis.time_complexity ||
    "O(unknown)";

  return (
    <section
      className="results"
      aria-live="polite"
    >

      {/* ====================================
          RESULTS HEADER
      ==================================== */}

      <div className="results-heading">

        <div>

          <span className="section-eyebrow">
            ANALYSIS REPORT
          </span>

          <h2>
            Results
          </h2>

          <p>
            Static analysis,
            classification and
            learning feedback for
            the submitted code.
          </p>

        </div>

        <div className="complete-badge">

          <ShieldCheck size={15} />

          Analysis Complete

        </div>

      </div>

      {/* ====================================
          SUMMARY
      ==================================== */}

      <div className="summary-grid">

        {/* ALGORITHM */}

        <SummaryCard
          icon={Brain}
          label="Algorithm Category"
        >

          <strong>
            {analysis.algorithm_category ||
              "Unknown"}
          </strong>

        </SummaryCard>

        {/* COMPLEXITY */}

        <SummaryCard
          icon={Clock3}
          label="Time Complexity"
        >

          <strong
            className={complexityTone(
              complexity
            )}
          >
            {complexity}
          </strong>

        </SummaryCard>

        {/* CONFIDENCE */}

        
        <SummaryCard
          icon={ShieldCheck}
          label={
            analysis.model_confidence != null
              ? "Random Forest Confidence"
              : confidenceAvailable
                ? "Classification Confidence"
                : "Complexity Confidence"
          }
        >
          <strong>
            {analysis.model_confidence != null
              ? `${Number(analysis.model_confidence).toFixed(1)}%`
              : confidenceAvailable
                ? `${confidence}%`
                : analysis.complexity_confidence || "N/A"}
          </strong>

          <span
            className={`confidence ${confidenceTone(
              analysis.model_confidence != null
                ? Number(analysis.model_confidence) >= 80
                  ? "High"
                  : Number(analysis.model_confidence) >= 50
                    ? "Moderate"
                    : "Low"
                : confidenceAvailable
                  ? confidenceLevel
                  : "Unknown"
            )}`}
          >
            {analysis.model_confidence != null
              ? Number(analysis.model_confidence) >= 80
                ? "High"
                : Number(analysis.model_confidence) >= 50
                  ? "Moderate"
                  : "Low"
              : confidenceAvailable
                ? confidenceLevel
                : "Heuristic"}
          </span>

          <small>
            Method: {classificationMethod}
          </small>

          {analysis.raw_model_prediction && (
            <small>
              Original ML prediction: {analysis.raw_model_prediction}
            </small>
          )}
        </SummaryCard>


      </div>

      {/* ====================================
          COMPLEXITY ANALYSIS
      ==================================== */}

      <section className="surface result-section">

        <SectionHeader
          icon={Clock3}
          eyebrow="RULE-BASED ANALYSIS"
          title="Complexity Analysis"
        />

        <p className="result-copy">
          {analysis.complexity_reason ||
            "No complexity explanation was returned."}
        </p>

      </section>

      {/* ====================================
          LOW CONFIDENCE
      ==================================== */}

      {confidenceLevel === "Low" &&
        analysis.classification_method === "Random Forest (ML)" && (
        <div className="confidence-notice">

          <AlertTriangle
            size={17}
          />

          <div>

            <strong>
              Low classification
              confidence
            </strong>

            <span>
              The algorithm category
              is a prototype ML
              prediction and should
              be treated as uncertain
              for this input.
            </span>

          </div>

        </div>
      )}

      {/* ====================================
          FEATURES
      ==================================== */}

      <StructuralFeatures
        features={
          analysis.structural_features
        }
      />

      {/* ====================================
          ISSUES
      ==================================== */}

      <Issues
        issues={
          analysis.detected_issues
        }
      />

      {/* ====================================
          AI
      ==================================== */}

      <AIFeedback
        feedback={
          result.ai_feedback
        }
      />

    </section>
  );
}