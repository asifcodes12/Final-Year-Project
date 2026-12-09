import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowLeft, CheckCircle2, CircleAlert } from "lucide-react";

export default function Match() {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function compare() {
      const analysis = JSON.parse(sessionStorage.getItem("resumeAnalysis") || "null");
      const job = JSON.parse(sessionStorage.getItem("selectedJob") || "null");
      if (!analysis || !job) {
        setError("Upload a resume and select a job before comparing.");
        setLoading(false);
        return;
      }
      try {
        const response = await fetch("/api/match", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            resumeText: analysis.text,
            jobText: `${job.title} ${job.description} ${job.requiredSkills.join(" ")}`,
            category: analysis.category,
            jobCategory: job.category,
          }),
        });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || "Matching failed.");
        setData({ ...result, job, category: analysis.category });
      } catch (requestError) {
        setError(requestError.message);
      } finally {
        setLoading(false);
      }
    }
    compare();
  }, []);

  if (loading) return <section className="page"><div className="loading">Calculating match score...</div></section>;
  if (error) return <section className="page"><div className="alert"><CircleAlert size={18} /> {error} <Link to="/analyze">Analyze resume</Link></div></section>;

  return (
    <section className="page">
      <Link className="back-link" to="/jobs"><ArrowLeft size={17} /> Back to jobs</Link>
      <div className="match-layout">
        <div className="card match-score">
          <span>Your match score</span>
          <div className="score-ring large"><div><strong>{Math.round(data.matchScore)}</strong><span>%</span></div></div>
          <h2>{data.job.title}</h2>
          <p>{data.category.replaceAll("-", " ")} resume</p>
        </div>
        <div className="card skill-results">
          <section><h3><CheckCircle2 size={20} /> Matched skills</h3><div className="skill-list">{data.matchedSkills.length ? data.matchedSkills.map((skill) => <span className="matched" key={skill}>{skill}</span>) : <p>No direct skill matches found.</p>}</div></section>
          <section><h3><CircleAlert size={20} /> Skills to improve</h3><div className="skill-list">{data.missingSkills.length ? data.missingSkills.map((skill) => <span className="missing" key={skill}>{skill}</span>) : <p>No missing job skills detected.</p>}</div></section>
        </div>
      </div>
    </section>
  );
}
