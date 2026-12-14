import { Activity, Code2 } from "lucide-react";

export default function Header({ apiStatus }) {
  const statusConfig = {
    checking: {
      label: "Checking API",
      className: "status-checking",
    },

    online: {
      label: "API Ready",
      className: "status-online",
    },

    offline: {
      label: "API Offline",
      className: "status-offline",
    },
  };

  const status =
    statusConfig[apiStatus] || statusConfig.checking;

  return (
    <header className="topbar">
      <div className="topbar-inner">

        {/* BRAND */}
        <div className="brand">

          <div
            className="brand-mark"
            aria-hidden="true"
          >
            <Code2
              size={22}
              strokeWidth={2.2}
            />
          </div>

          <div>
            <div className="brand-name">
              CodeMentor
            </div>

            <div className="brand-subtitle">
              Intelligent Programming Feedback
            </div>
          </div>

        </div>

        {/* API STATUS */}
        <div
          className={`api-status ${status.className}`}
          aria-live="polite"
        >

          <span className="status-dot" />

          <Activity size={14} />

          <span>
            {status.label}
          </span>

        </div>

      </div>
    </header>
  );
}