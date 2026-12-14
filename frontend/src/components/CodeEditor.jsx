import {
  Code2,
  FileCode2,
  Loader2,
  Play,
  RotateCcw,
} from "lucide-react";

export default function CodeEditor({
  code,
  setCode,
  onAnalyze,
  onReset,
  loading,
}) {
  const lineCount = Math.max(
    1,
    code.split("\n").length
  );

  const characterCount = code.length;

  return (
    <section
      className="surface editor-panel"
      aria-labelledby="editor-title"
    >

      {/* ================================
          HEADER
      ================================= */}

      <div className="panel-heading">

        <div>

          <div className="eyebrow">
            <Code2 size={15} />
            CODE INPUT
          </div>

          <h2 id="editor-title">
            Analyze your Python code
          </h2>

          <p>
            Paste a function or algorithm and
            CodeMentor will inspect its structure,
            classify the approach, estimate supported
            complexity patterns, and generate
            learning feedback.
          </p>

        </div>

        {/* RESET */}

        <button
          type="button"
          className="ghost-button"
          onClick={onReset}
          disabled={loading}
          aria-label="Reset code"
        >
          <RotateCcw size={15} />
          Reset
        </button>

      </div>

      {/* ================================
          EDITOR
      ================================= */}

      <div className="editor-shell">

        {/* TOOLBAR */}

        <div className="editor-toolbar">

          <div className="file-pill">

            <FileCode2 size={14} />

            main.py

          </div>

          <span className="language-pill">
            Python
          </span>

        </div>

        {/* EDITOR BODY */}

        <div className="editor-body">

          {/* LINE NUMBERS */}

          <div
            className="line-gutter"
            aria-hidden="true"
          >

            {Array.from(
              {
                length: lineCount,
              },
              (_, index) => (
                <span key={index}>
                  {index + 1}
                </span>
              )
            )}

          </div>

          {/* TEXT AREA */}

          <textarea
            value={code}
            onChange={(event) =>
              setCode(event.target.value)
            }
            spellCheck="false"
            autoCapitalize="off"
            autoCorrect="off"
            aria-label="Python code editor"
            placeholder="Paste your Python code here..."
          />

        </div>

        {/* ================================
            FOOTER
        ================================= */}

        <div className="editor-footer">

          <div className="editor-meta">

            <span>
              {lineCount} lines
            </span>

            <span>
              {characterCount} chars
            </span>

          </div>

          {/* ANALYZE */}

          <button
            type="button"
            className="primary-button"
            onClick={onAnalyze}
            disabled={
              loading ||
              !code.trim()
            }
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
  );
}