import { ArrowRight, BarChart3, ScanSearch, Target } from "lucide-react";
import { Link } from "react-router-dom";

export default function Home() {
  return (
    <>
      <section className="hero">
        <div className="hero-copy">
          <span className="eyebrow">AI-powered career intelligence</span>
          <h1>Turn your resume into a <em>career advantage.</em></h1>
          <p>Analyze a resume, discover its best-fit role, extract skills, and compare it against real job listings.</p>
          <div className="hero-actions">
            <Link className="button primary" to="/analyze">Analyze my resume <ArrowRight size={18} /></Link>
            <Link className="button secondary" to="/jobs">Explore jobs</Link>
          </div>
        </div>
        <div className="hero-panel">
          <div className="panel-heading"><span>Career fit</span><b>92%</b></div>
          <div className="score-ring"><div><strong>92</strong><span>match</span></div></div>
          <div className="panel-skills">
            <span>Python</span><span>React</span><span>SQL</span><span>Machine Learning</span>
          </div>
        </div>
      </section>
      <section className="feature-grid">
        <article><ScanSearch /><h3>Resume analysis</h3><p>Extract text, identify your category, and surface the skills that matter.</p></article>
        <article><Target /><h3>Job matching</h3><p>Compare your profile with job requirements and reveal missing skills.</p></article>
        <article><BarChart3 /><h3>Actionable insights</h3><p>Get a clear score so you know where to improve before applying.</p></article>
      </section>
    </>
  );
}
