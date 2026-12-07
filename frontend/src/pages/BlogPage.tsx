import { useQuery } from '@tanstack/react-query'

import api from '../lib/api'

export default function BlogPage() {
  const { data: posts = [] } = useQuery({
    queryKey: ['blog'],
    queryFn: async () => (await api.get('/blog')).data,
  })

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">BLOG</span>
        <h2>Writing and notes</h2>
      </div>

      <div className="card-grid two-up">
        {posts.map((post: { id: number; title: string; slug: string; content?: string; tags?: string }) => (
          <article key={post.id} className="project-card">
            <div className="project-cover blog-cover" />
            <div className="project-body">
              <span className="pill">{post.tags ?? 'Article'}</span>
              <h3>{post.title}</h3>
              <p>{post.content?.slice(0, 120) ?? 'Article summary from CMS.'}</p>
              <a href={`/blog/${post.slug}`}>Read article</a>
            </div>
          </article>
        ))}
      </div>
    </section>
  )
}
