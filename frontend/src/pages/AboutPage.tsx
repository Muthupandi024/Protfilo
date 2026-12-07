export default function AboutPage() {
  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">ABOUT</span>
        <h2>Professional story</h2>
      </div>

      <div className="two-column-layout">
        <div className="portrait-panel">
          <img src="/profile.jpg" alt="Muthupandi C" className="profile-portrait large" />
        </div>

        <div className="story-block">
          <div className="story-intro">
            <p>
              I am a B.Tech Information Technology student focused on building secure, scalable and efficient software.
              My work spans Python, Java, React.js, Flask, FastAPI, MySQL and REST API design, while applying that
              knowledge to AI, cybersecurity, and digital systems.
            </p>
            <div className="story-highlights">
              <span className="highlight-pill">DSA</span>
              <span className="highlight-pill">OOP</span>
              <span className="highlight-pill">DBMS</span>
              <span className="highlight-pill">AI Systems</span>
            </div>
          </div>

          <div className="stats-grid">
            <div className="stat-card"><strong>9.17</strong><span>CGPA</span></div>
            <div className="stat-card"><strong>4+</strong><span>Projects</span></div>
            <div className="stat-card"><strong>2</strong><span>Internships</span></div>
            <div className="stat-card"><strong>1</strong><span>Achievement</span></div>
          </div>

          <div className="about-pillar-grid">
            <div className="about-pillar">
              <h3>Product engineering</h3>
              <p>Building end-to-end digital experiences with clear product thinking, maintainable architecture and measurable outcomes.</p>
            </div>
            <div className="about-pillar">
              <h3>AI & automation</h3>
              <p>Exploring data-driven workflows, intelligent interfaces and systems that amplify product capabilities.</p>
            </div>
            <div className="about-pillar">
              <h3>Secure systems</h3>
              <p>Designing resilient software with validation, access control thinking and secure API patterns.</p>
            </div>
          </div>

          <ul className="bullet-list">
            <li>Strong foundation in DSA, OOP and DBMS.</li>
            <li>Interested in secure product development and full-stack engineering.</li>
            <li>Motivated to build intelligent, scalable software for digital experiences.</li>
          </ul>
        </div>
      </div>
    </section>
  )
}
