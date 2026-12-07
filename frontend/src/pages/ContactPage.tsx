import { useMutation } from '@tanstack/react-query'
import { useState, type ChangeEvent, type FormEvent } from 'react'

import api from '../lib/api'

type ContactFormState = {
  name: string
  email: string
  subject: string
  message: string
}

const initialState: ContactFormState = {
  name: '',
  email: '',
  subject: '',
  message: '',
}

export default function ContactPage() {
  const [form, setForm] = useState<ContactFormState>(initialState)

  const mutation = useMutation({
    mutationFn: async (payload: ContactFormState) => {
      const response = await api.post('/contact', payload)
      return response.data
    },
    onSuccess: () => {
      setForm(initialState)
    },
  })

  const handleChange = (event: ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value } = event.target
    setForm((current) => ({ ...current, [name]: value }))
  }

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    mutation.mutate(form)
  }

  return (
    <section className="container section-spacing page-section">
      <div className="section-head left">
        <span className="eyebrow">CONTACT</span>
        <h2>Let’s build something valuable</h2>
      </div>

      <div className="contact-grid">
        <div className="contact-card">
          <h3>Contact details</h3>
          <div className="contact-quick-list">
            <div className="contact-item">
              <span>Email</span>
              <a href="mailto:cmuthupandi302@gmail.com">cmuthupandi302@gmail.com</a>
            </div>
            <div className="contact-item">
              <span>Phone</span>
              <a href="tel:+918015899931">+91 8015899931</a>
            </div>
            <div className="contact-item">
              <span>Location</span>
              <p>Sivakasi, Tamil Nadu, India</p>
            </div>
          </div>

          <div className="contact-cta-row">
            <a href="mailto:cmuthupandi302@gmail.com" className="button primary small">Email me</a>
            <a href="/resume.pdf" className="button secondary small">Resume</a>
          </div>
        </div>

        <form className="contact-form" onSubmit={handleSubmit}>
          <label>
            Name
            <input type="text" name="name" value={form.name} onChange={handleChange} placeholder="Your name" required />
          </label>
          <label>
            Email
            <input type="email" name="email" value={form.email} onChange={handleChange} placeholder="Your email" required />
          </label>
          <label>
            Subject
            <input type="text" name="subject" value={form.subject} onChange={handleChange} placeholder="Project or opportunity" required />
          </label>
          <label>
            Message
            <textarea name="message" rows={5} value={form.message} onChange={handleChange} placeholder="Tell me about your idea" required />
          </label>

          {mutation.isSuccess ? (
            <div className="form-message success">Thanks — your message was sent successfully.</div>
          ) : null}

          {mutation.isError ? (
            <div className="form-message error">Something went wrong while sending the message. Please try again.</div>
          ) : null}

          <button type="submit" className="button primary" disabled={mutation.isPending}>
            {mutation.isPending ? 'Sending...' : 'Send message'}
          </button>
        </form>
      </div>
    </section>
  )
}
