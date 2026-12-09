import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { ArrowRight, CheckCircle2, FileText, Upload } from "lucide-react";

export default function Analyzer() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  async function analyze(event) {
    event.preventDefault();
    if (!file) {
      setError("Choose a PDF resume to continue.");
      return;
    }
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const form = new FormData();
      form.append("file", file);
      const response = await fetch("/api/analyze", { method: "POST", body: form });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Resume analysis failed.");
      setResult(data);
      sessionStorage.setItem("resumeAnalysis", JSON.stringify(data));
    } catch (requestError) {
      setError(requestError.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="page">
      <div className="page-heading">
        <span className="eyebrow">Step 1 of 2</span>
        <h1>Analyze your resume</h1>
        <p>Upload a PDF resume to identify its role category and extracted skills.</p>
      </div>
      <div className="analyzer-layout">
        <form className="card upload-card" onSubmit={analyze}>
          <label className={file ? "dropzone selected" : "dropzone"}>
            <input type="file" accept="application/pdf,.pdf" onChange={(event) => setFile(event.target.files[0] || null)} />
            {file ? <CheckCircle2 size={36} /> : <Upload size={36} />}
            <b>{file ? file.name : "Drop or choose a PDF"}</b>
            <span>{file ? `${(file.size / 1024).toFixed(0)} KB` : "Maximum file size: 10 MB"}</span>
          </label>
          {error && <div className="alert">{error}</div>}
          <button className="button primary full" disabled={loading}>{loading ? "Analyzing..." : "Analyze resume"} <ArrowRight size={18} /></button>
        </form>
        <div className="card result-card">
          {!result ? (
            <div className="empty-state"><FileText size={42} /><h3>Results appear here</h3><p>Your category and skills will be displayed after analysis.</p></div>
          ) : (
            <>
              <div className="result-header"><span>Predicted category</span><b>{result.category.replaceAll("-", " ")}</b></div>
              <h3>Extracted skills</h3>
              <div className="skill-list">{result.skills.length ? result.skills.map((skill) => <span key={skill}>{skill}</span>) : <p>No known skills detected.</p>}</div>
              <button className="button primary full" onClick={() => navigate("/jobs")}>Find matching jobs <ArrowRight size={18} /></button>
            </>
          )}
        </div>
      </div>
    </section>
  );
}
