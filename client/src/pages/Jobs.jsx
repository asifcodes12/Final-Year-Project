import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { MapPin, Search, SlidersHorizontal } from "lucide-react";

export default function Jobs() {
  const [jobs, setJobs] = useState([]);
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("");
  const [location, setLocation] = useState("");
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    async function loadJobs() {
      setLoading(true);
      const params = new URLSearchParams();
      if (search) params.set("search", search);
      if (category) params.set("category", category);
      if (location) params.set("location", location);
      const response = await fetch(`/api/jobs?${params}`);
      const data = await response.json();
      setJobs(data.jobs || []);
      setLoading(false);
    }
    const timer = setTimeout(loadJobs, 250);
    return () => clearTimeout(timer);
  }, [search, category, location]);

  function compareJob(job) {
    const analysis = JSON.parse(sessionStorage.getItem("resumeAnalysis") || "null");
    sessionStorage.setItem("selectedJob", JSON.stringify(job));
    if (analysis) {
      navigate("/match");
    } else {
      navigate("/analyze");
    }
  }

  const categories = [...new Set(jobs.map((job) => job.category))].sort();

  return (
    <section className="page">
      <div className="page-heading">
        <span className="eyebrow">Step 2 of 2</span>
        <h1>Explore job matches</h1>
        <p>Search seed opportunities and compare any role against your resume.</p>
      </div>
      <div className="filters">
        <label className="search-field"><Search size={18} /><input value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Search title or skill" /></label>
        <label><SlidersHorizontal size={17} /><select value={category} onChange={(event) => setCategory(event.target.value)}><option value="">All categories</option>{categories.map((item) => <option key={item} value={item}>{item.replaceAll("-", " ")}</option>)}</select></label>
        <label><MapPin size={17} /><select value={location} onChange={(event) => setLocation(event.target.value)}><option value="">All locations</option>{["Remote", "Mumbai", "Bangalore", "Delhi", "Chennai"].map((item) => <option key={item} value={item}>{item}</option>)}</select></label>
      </div>
      {loading ? <div className="loading">Loading opportunities...</div> : (
        <div className="job-grid">
          {jobs.map((job, index) => (
            <article className="card job-card" key={`${job.title}-${index}`}>
              <div className="job-meta"><span>{job.type}</span><span>{job.location}</span></div>
              <h3>{job.title}</h3>
              <p>{job.description}</p>
              <div className="skill-list compact">{job.requiredSkills.slice(0, 5).map((skill) => <span key={skill}>{skill}</span>)}</div>
              <button className="button secondary full" onClick={() => compareJob(job)}>Compare resume</button>
            </article>
          ))}
          {!jobs.length && <div className="empty-state wide">No jobs match these filters.</div>}
        </div>
      )}
    </section>
  );
}
