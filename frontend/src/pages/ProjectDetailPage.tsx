import { useQuery } from '@tanstack/react-query'
import { useParams } from 'react-router-dom'

import api from '../lib/api'
import type { ProjectItem } from '../types'

export default function ProjectDetailPage() {
  const { slug } = useParams()

  const { data: project } = useQuery({
    queryKey: ['project', slug],
    queryFn: async () => (await api.get(`/projects/${slug}`)).data as ProjectItem,
    enabled: Boolean(slug),
  })

  if (!project) {
    return <section className="container section-spacing">Loading project...</section>
  }

  const techTags = (project.tech_stack ?? '').split(',').filter(Boolean)

  return (
    <section className="container section-spacing page-section">
      <div className="project-detail-header">
        <span className="eyebrow">PROJECT</span>
        <h1>{project.title}</h1>
        <p>{project.short_description}</p>
      </div>

      <div className="project-detail-grid">
        <div className="story-block">
          <div className="panel-box highlight-panel">
            <h3>Overview</h3>
            <p>{project.long_description ?? 'Detailed product description available from the CMS.'}</p>
          </div>

          <div className="panel-box">
            <h3>Core focus</h3>
            <ul className="detail-list">
              <li>System design for real user workflows and business needs.</li>
              <li>Secure, maintainable implementation across backend and frontend layers.</li>
              <li>Product thinking centered around clarity, performance, and usability.</li>
            </ul>
          </div>

          <div className="panel-box">
            <h3>Tech stack</h3>
            <div className="tag-row">
              {techTags.map((item) => (
                <span key={item} className="tag">{item.trim()}</span>
              ))}
            </div>
          </div>
        </div>

        <div className="project-aside">
          <div className="panel-box">
            <h3>Project snapshot</h3>
            <div className="detail-meta-row">
              <span>Category</span>
              <strong>{project.category ?? 'Product'}</strong>
            </div>
            <div className="detail-meta-row">
              <span>Feature</span>
              <strong>Portfolio-ready system</strong>
            </div>
            <div className="detail-meta-row">
              <span>Status</span>
              <strong>Production-oriented</strong>
            </div>
          </div>

          <div className="panel-box">
            <h3>Links</h3>
            <div className="detail-link-list">
              <a href={project.github_url ?? '#'} target="_blank" rel="noreferrer">GitHub</a>
              <a href={project.live_url ?? '#'} target="_blank" rel="noreferrer">Live Demo</a>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}
