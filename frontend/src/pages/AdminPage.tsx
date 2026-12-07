import { ArrowUpRight, BarChart3, FileText, MessageSquareText, Settings2, UploadCloud } from 'lucide-react'

const stats = [
  { label: 'Total visits', value: '12.8K', trend: '+18.2%' },
  { label: 'Messages', value: '34', trend: '+6 this week' },
  { label: 'Projects live', value: '8', trend: '3 featured' },
  { label: 'Inbox health', value: '94%', trend: 'Responsive' },
]

const modules = [
  { title: 'Portfolio content', detail: 'Update projects, projects detail, certificates, and education.', icon: FileText },
  { title: 'Messages', detail: 'Review contact submissions and outreach conversations.', icon: MessageSquareText },
  { title: 'Analytics', detail: 'Track traffic, visits, and portfolio engagement patterns.', icon: BarChart3 },
  { title: 'Assets', detail: 'Manage uploads, media, and site resources.', icon: UploadCloud },
]

const activities = [
  'Updated project overview and portfolio sections.',
  'New contact message received from a hiring inquiry.',
  'Resume files and profile content synced for distribution.',
  'Security and access settings reviewed for admin flows.',
]

export default function AdminPage() {
  return (
    <section className="container section-spacing page-section admin-page-shell">
      <div className="section-head left">
        <span className="eyebrow">ADMIN</span>
        <h2>Portfolio command center</h2>
      </div>

      <div className="admin-shell">
        <aside className="admin-sidebar">
          <div className="brand-block">
            <span className="brand admin-brand">MC</span>
            <div>
              <strong>Muthupandi C</strong>
              <small>Portfolio admin</small>
            </div>
          </div>

          <nav className="sidebar-nav" aria-label="Admin navigation">
            <button type="button" className="nav-pill active">Overview</button>
            <button type="button" className="nav-pill">Content</button>
            <button type="button" className="nav-pill">Messages</button>
            <button type="button" className="nav-pill">Analytics</button>
            <button type="button" className="nav-pill">Settings</button>
          </nav>

          <div className="sidebar-card">
            <div className="sidebar-card-row">
              <Settings2 size={16} />
              <span>System health</span>
            </div>
            <strong>Operational</strong>
            <small>Backend, CMS, and site telemetry are running normally.</small>
          </div>
        </aside>

        <main className="admin-main">
          <div className="admin-topbar">
            <div>
              <span className="eyebrow subtle">Dashboard</span>
              <h3>Overview</h3>
            </div>
            <button type="button" className="button primary small">Publish updates</button>
          </div>

          <div className="dashboard-grid">
            {stats.map((stat) => (
              <div key={stat.label} className="dashboard-card">
                <span>{stat.label}</span>
                <strong>{stat.value}</strong>
                <small>{stat.trend}</small>
              </div>
            ))}
          </div>

          <div className="admin-panels">
            <div className="panel-block wide">
              <div className="panel-header">
                <h4>Core modules</h4>
                <a href="#" className="inline-link">
                  Manage <ArrowUpRight size={14} />
                </a>
              </div>

              <div className="module-grid">
                {modules.map(({ title, detail, icon: Icon }) => (
                  <div key={title} className="module-card">
                    <div className="module-icon">
                      <Icon size={18} />
                    </div>
                    <h5>{title}</h5>
                    <p>{detail}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="panel-block">
              <div className="panel-header">
                <h4>Recent activity</h4>
              </div>
              <ul className="activity-list">
                {activities.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
          </div>
        </main>
      </div>
    </section>
  )
}
