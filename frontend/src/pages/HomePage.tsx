import { motion } from 'framer-motion'
import { ArrowRight, Briefcase, Code2, ShieldCheck, Sparkles } from 'lucide-react'
import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'
import type { ExperienceItem, ProjectItem, SiteSetting } from '../types'

export default function HomePage() {
  const { data: settings = [] } = useQuery({
    queryKey: ['settings'],
    queryFn: async () => (await api.get('/settings')).data as SiteSetting[],
  })

  const { data: projects = [] } = useQuery({
    queryKey: ['projects'],
    queryFn: async () => (await api.get('/projects')).data as ProjectItem[],
  })

  const { data: experience = [] } = useQuery({
    queryKey: ['experience'],
    queryFn: async () => (await api.get('/experience')).data as ExperienceItem[],
  })

  const meta = Object.fromEntries((settings ?? []).map((item) => [item.key, item.value]))
  const featuredProjects = (projects ?? []).slice(0, 3)

  return (
    <>
      <section className="hero-section container section-spacing">
        <motion.div
          className="hero-copy"
          initial={{ opacity: 0, y: 32 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7, ease: 'easeOut' }}
        >
          <span className="eyebrow">OPEN TO SOFTWARE ENGINEERING OPPORTUNITIES</span>
          <h1>
            MUTHUPANDI C
            <span>Building Intelligent Digital Systems.</span>
          </h1>
          <p className="hero-subtitle">Full-Stack Development • AI • Cybersecurity</p>
          <p className="lead">
            {meta.summary ??
              'B.Tech Information Technology student skilled in Python, Java, React.js, Flask, FastAPI, MySQL and RESTful API development.'}
          </p>
          <div className="cta-row">
            <a href="/projects" className="button primary">
              VIEW PROJECTS <ArrowRight size={16} />
            </a>
            <a href="/resume.pdf" className="button secondary">
              DOWNLOAD RESUME
            </a>
            <a href="/contact" className="button secondary">
              CONTACT ME
            </a>
          </div>
          <div className="hero-badges" aria-label="Core focus areas">
            <span className="focus-tag">AI systems</span>
            <span className="focus-tag">Secure APIs</span>
            <span className="focus-tag">Product engineering</span>
          </div>
        </motion.div>

        <motion.div
          className="hero-visual"
          initial={{ opacity: 0, scale: 0.96 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, ease: 'easeOut', delay: 0.15 }}
        >
          <div className="visual-shell">
            <div className="orbital-grid" />
            <div className="core-glow" />
            <div className="floating-badge badge-top">Available for roles</div>
            <div className="floating-badge badge-right">AI • Security</div>
            <div className="floating-badge badge-bottom">Full-Stack</div>
            <img src="/profile.jpg" alt="Muthupandi C portrait" className="profile-portrait" />
          </div>
        </motion.div>
      </section>

      <section className="section container section-spacing compact-top">
        <div className="stats-grid hero-stats">
          <div className="stat-card stat-feature">
            <strong>6+</strong>
            <span>Core stacks</span>
          </div>
          <div className="stat-card stat-feature">
            <strong>10+</strong>
            <span>Projects</span>
          </div>
          <div className="stat-card stat-feature">
            <strong>3</strong>
            <span>Focus areas</span>
          </div>
          <div className="stat-card stat-feature">
            <strong>24/7</strong>
            <span>Builder mindset</span>
          </div>
        </div>
      </section>

      <section className="section container section-spacing">
        <div className="section-head">
          <span className="eyebrow">WHAT I BUILD</span>
          <h2>Selected projects</h2>
        </div>
        <div className="card-grid three-up">
          {featuredProjects.map((project) => (
            <motion.article key={project.slug} className="project-card" whileHover={{ y: -6 }}>
              <div className="project-cover" style={{ background: project.featured ? 'linear-gradient(135deg, rgba(0,200,150,0.2), rgba(214,183,122,0.18))' : 'linear-gradient(135deg, rgba(17,17,17,0.8), rgba(17,17,17,0.2))' }} />
              <div className="project-body">
                <span className="pill">{project.category ?? 'Project'}</span>
                <h3>{project.title}</h3>
                <p>{project.short_description}</p>
                <div className="tag-row">
                  {(project.tech_stack ?? '').split(',').slice(0, 3).map((tag) => (
                    <span key={tag} className="tag">{tag.trim()}</span>
                  ))}
                </div>
                <div className="card-actions">
                  <a href={`/projects/${project.slug}`}>View project</a>
                  <a href={project.github_url ?? '#'} target="_blank" rel="noreferrer">GitHub</a>
                </div>
              </div>
            </motion.article>
          ))}
        </div>
      </section>

      <section className="section container section-spacing">
        <div className="section-head">
          <span className="eyebrow">TECH STACK</span>
          <h2>Technology universe</h2>
        </div>
        <div className="feature-grid">
          <div className="feature-card">
            <Code2 size={22} />
            <h3>Frontend</h3>
            <p>React, Vite, TypeScript, Framer Motion, Tailwind and modern product UI patterns.</p>
          </div>
          <div className="feature-card">
            <Sparkles size={22} />
            <h3>AI & systems</h3>
            <p>Full-stack data-driven products, intelligent workflows, and digital twins.</p>
          </div>
          <div className="feature-card">
            <ShieldCheck size={22} />
            <h3>Cybersecurity</h3>
            <p>Secure APIs, validation, RBAC principles, and resilient engineering mindset.</p>
          </div>
          <div className="feature-card">
            <Briefcase size={22} />
            <h3>Product thinking</h3>
            <p>Designing scalable interfaces and backend flows with measurable engineering outcomes.</p>
          </div>
        </div>
      </section>

      <section className="section container section-spacing">
        <div className="section-head">
          <span className="eyebrow">EXPERIENCE</span>
          <h2>Professional timeline</h2>
        </div>
        <div className="timeline">
          {experience.map((item) => (
            <div key={item.id} className="timeline-item">
              <div className="timeline-dot" />
              <div className="timeline-card">
                <span className="timeline-date">{item.start_date} – {item.end_date}</span>
                <h3>{item.role}</h3>
                <p className="timeline-company">{item.company}</p>
                <p>{item.description ?? 'Hands-on engineering work and digital product development.'}</p>
              </div>
            </div>
          ))}
        </div>
      </section>
    </>
  )
}
