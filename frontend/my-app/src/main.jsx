import React from "react";
import ReactDOM from "react-dom/client";
import "./styles.css";


function App() {
  return (
    <main className="shell">
      <section className="card">
        <span className="eyebrow">Security dashboard</span>
        <h1>GhostLock <strong>Red Shield</strong></h1>
        <p>
          Review nearby networks, Bluetooth devices, and sensitive permission
          findings from one focused dashboard.
        </p>
        <button type="button">Run mock scan</button>
      </section>
    </main>
  );
}


ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
