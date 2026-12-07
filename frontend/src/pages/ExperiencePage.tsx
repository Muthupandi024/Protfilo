import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'
import type { ExperienceItem } from '../types'

export default function ExperiencePage() {
  const { data: experience = [] } = useQuery({
    queryKey: ['experience'],
    queryFn: async () => (await api.get('/experience')).data as ExperienceItem[],
  })

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">EXPERIENCE</span>
        <h2>Career journey</h2>
      </div>

      <div className="experience-summary">
        <div className="experience-note">
          <span className="eyebrow subtle">Build + learn</span>
          <h3>Focused on product-minded engineering, secure systems, and real-world software execution.</h3>
        </div>
        <div className="experience-stat-grid">
          <div className="stat-card">
            <strong>2</strong>
            <span>Internships</span>
          </div>
          <div className="stat-card">
            <strong>8+</strong>
            <span>Dashboards</span>
          </div>
          <div className="stat-card">
            <strong>100%</strong>
            <span>Hands-on</span>
          </div>
        </div>
      </div>

      <div className="timeline large">
        {experience.map((item) => (
          <div key={item.id} className="timeline-item">
            <div className="timeline-dot" />
            <div className="timeline-card">
              <span className="timeline-date">{item.start_date} – {item.end_date}</span>
              <h3>{item.role}</h3>
              <p className="timeline-company">{item.company}</p>
              <p>{item.description ?? 'Hands-on experience in digital design, AI, and full-stack product workflows.'}</p>
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
