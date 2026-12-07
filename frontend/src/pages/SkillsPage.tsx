import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'
import type { SkillGroup } from '../types'

export default function SkillsPage() {
  const { data: skillGroups = [] } = useQuery({
    queryKey: ['skills'],
    queryFn: async () => (await api.get('/skills')).data as SkillGroup[],
  })

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">SKILLS</span>
        <h2>Core capabilities</h2>
      </div>

      <div className="skill-hero">
        <div className="skill-hero-card">
          <span className="eyebrow subtle">Engineering focus</span>
          <h3>Full-stack thinking, secure APIs, and AI-enabled product delivery.</h3>
        </div>
        <div className="skill-hero-card muted">
          <span>Tooling</span>
          <strong>Python • Java • JavaScript • SQL • React • FastAPI • MySQL</strong>
        </div>
      </div>

      <div className="skill-stack">
        {skillGroups.map((group) => (
          <div key={group.id} className="skill-group">
            <h3>{group.name}</h3>
            <div className="skill-list">
              {group.skills.map((skill) => (
                <div key={skill.id} className="skill-item">
                  <div className="skill-meta">
                    <span>{skill.name}</span>
                    {skill.proficiency ? <span>{skill.proficiency}%</span> : null}
                  </div>
                  {skill.proficiency ? <div className="progress"><span style={{ width: `${skill.proficiency}%` }} /></div> : null}
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </section>
  )
}
