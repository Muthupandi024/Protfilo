import { useQuery } from '@tanstack/react-query'
import { Link, useParams } from 'react-router-dom'

import api from '../lib/api'

type BlogPost = {
  id: number
  title: string
  slug: string
  content?: string | null
  tags?: string | null
  cover_image?: string | null
}

export default function BlogDetailPage() {
  const { slug } = useParams()

  const { data: post, isLoading } = useQuery({
    queryKey: ['blog', slug],
    queryFn: async () => (await api.get(`/blog/${slug}`)).data as BlogPost,
    enabled: Boolean(slug),
  })

  if (isLoading) {
    return (
      <section className="container section-spacing page-section">
        <div className="loading-panel">Loading article...</div>
      </section>
    )
  }

  if (!post) {
    return (
      <section className="container section-spacing page-section">
        <div className="not-found-box">
          <span className="eyebrow">BLOG</span>
          <h2>Article not found</h2>
          <p>The requested post is unavailable or has been removed.</p>
          <Link to="/blog" className="button primary small">Back to blog</Link>
        </div>
      </section>
    )
  }

  const paragraphs = (post.content ?? '').split(/\n{2,}/).filter(Boolean)

  return (
    <section className="container section-spacing page-section blog-detail-shell">
      <div className="blog-detail-header">
        <span className="eyebrow">ARTICLE</span>
        <h1>{post.title}</h1>
        {post.tags ? <span className="pill">{post.tags}</span> : null}
      </div>

      <div className="blog-detail-layout">
        <article className="blog-detail-card">
          {post.cover_image ? (
            <div className="blog-detail-cover" style={{ backgroundImage: `url(${post.cover_image})` }} />
          ) : (
            <div className="blog-detail-cover fallback" />
          )}

          <div className="blog-detail-body">
            {paragraphs.length > 0 ? (
              paragraphs.map((paragraph, index) => (
                <p key={`${paragraph}-${index}`}>{paragraph}</p>
              ))
            ) : (
              <p>Article content is being prepared for publication.</p>
            )}
          </div>
        </article>

        <aside className="panel-box blog-aside">
          <h3>Explore more</h3>
          <ul className="detail-list">
            <li>Technical notes from product engineering work.</li>
            <li>Security, architecture, and system design reflections.</li>
            <li>Practical experiments around AI and digital products.</li>
          </ul>
          <Link to="/blog" className="button secondary small">Return to blog</Link>
        </aside>
      </div>
    </section>
  )
}
