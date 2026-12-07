import { Link } from 'react-router-dom'

export default function NotFoundPage() {
  return (
    <section className="container section-spacing page-section centered">
      <div className="not-found-box">
        <span className="eyebrow">404</span>
        <h1>Lost in the system.</h1>
        <Link to="/" className="button primary">Return Home</Link>
      </div>
    </section>
  )
}
