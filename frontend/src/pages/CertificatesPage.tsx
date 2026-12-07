import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'
import type { CertificateItem } from '../types'

export default function CertificatesPage() {
  const { data: certificates = [] } = useQuery({
    queryKey: ['certificates'],
    queryFn: async () => (await api.get('/certificates')).data as CertificateItem[],
  })

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">CERTIFICATES</span>
        <h2>Credentials</h2>
      </div>

      <div className="card-grid three-up">
        {certificates.map((item) => (
          <article key={item.id} className="project-card">
            <div className="project-cover certificate-cover" />
            <div className="project-body">
              <span className="pill">{item.issuer ?? 'Issuer'}</span>
              <h3>{item.title}</h3>
              <p>{item.issued_date ?? 'Issued date available in CMS'}</p>
              <a href={item.credential_url ?? '#'} target="_blank" rel="noreferrer">View credential</a>
            </div>
          </article>
        ))}
      </div>
    </section>
  )
}
