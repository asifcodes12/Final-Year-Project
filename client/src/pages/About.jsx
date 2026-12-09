export default function About() {
  return (
    <section className="page about-page">
      <div className="page-heading"><span className="eyebrow">About the project</span><h1>Built for evidence-based career decisions</h1></div>
      <div className="card about-card">
        <p>CareerMatch AI combines PDF text extraction, a locally trained resume category classifier, TF-IDF and Doc2Vec similarity, and a trained XGBoost matcher to turn resume and job text into practical insights.</p>
        <div className="tech-grid">
          <div><b>React</b><span>Interactive web interface</span></div>
          <div><b>Express</b><span>API and file proxy</span></div>
          <div><b>Flask</b><span>Local ML service</span></div>
          <div><b>Scikit-learn</b><span>Classification and text processing</span></div>
          <div><b>Gensim</b><span>Doc2Vec embeddings</span></div>
          <div><b>XGBoost</b><span>Match scoring model</span></div>
        </div>
      </div>
    </section>
  );
}
