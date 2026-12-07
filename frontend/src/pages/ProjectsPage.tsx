import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'
import type { ProjectItem } from '../types'

export default function ProjectsPage() {
  const { data: projects = [] } = useQuery({
    queryKey: ['projects'],
    queryFn: async () => (await api.get('/projects')).data as ProjectItem[],
  })

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">PROJECTS</span>
        <h2>Selected work</h2>
      </div>

      <div className="card-grid three-up">
        {projects.map((project) => (
          <article key={project.id} className="project-card large">
            <div className="project-cover" style={{ background: 'linear-gradient(135deg, rgba(0,200,150,0.18), rgba(214,183,122,0.12))' }} />
            <div className="project-body">
              <span className="pill">{project.category ?? 'Project'}</span>
              <h3>{project.title}</h3>
              <p>{project.short_description}</p>
              <div className="tag-row">
                {(project.tech_stack ?? '').split(',').map((tag) => (
                  <span key={tag} className="tag">{tag.trim()}</span>
                ))}
              </div>
              <div className="card-actions">
                <a href={`/projects/${project.slug}`}>Details</a>
                <a href={project.github_url ?? '#'} target="_blank" rel="noreferrer">GitHub</a>
              </div>
            </div>
          </article>
        ))}
      </div>
    </section>
  )
}
