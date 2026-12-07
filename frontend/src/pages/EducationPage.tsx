import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'
import type { EducationItem } from '../types'

export default function EducationPage() {
  const { data: education = [] } = useQuery({
    queryKey: ['education'],
    queryFn: async () => (await api.get('/education')).data as EducationItem[],
  })

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">EDUCATION</span>
        <h2>Academic background</h2>
      </div>

      <div className="timeline large">
        {education.map((entry) => (
          <div key={entry.id} className="timeline-item">
            <div className="timeline-dot" />
            <div className="timeline-card">
              <span className="timeline-date">{entry.start_year} – {entry.end_year}</span>
              <h3>{entry.degree}</h3>
              <p className="timeline-company">{entry.institution}</p>
              <p>{entry.grade ?? 'Academic performance tracked in the CMS.'}</p>
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
