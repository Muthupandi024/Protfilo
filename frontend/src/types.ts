export type ThemeMode = 'dark' | 'light'

export interface SiteSetting {
  key: string
  value: string
  description?: string | null
}

export interface ProjectItem {
  id: number
  title: string
  slug: string
  short_description?: string | null
  long_description?: string | null
  category?: string | null
  tech_stack?: string | null
  cover_image?: string | null
  github_url?: string | null
  live_url?: string | null
  featured?: boolean
  is_visible?: boolean
  sort_order?: number
}

export interface ExperienceItem {
  id: number
  company: string
  role: string
  start_date?: string | null
  end_date?: string | null
  description?: string | null
  location?: string | null
  sort_order?: number
}

export interface SkillGroup {
  id: number
  name: string
  order: number
  skills: Array<{
    id: number
    name: string
    description?: string | null
    icon?: string | null
    proficiency?: number | null
    sort_order?: number
  }>
}

export interface EducationItem {
  id: number
  institution: string
  degree: string
  field_of_study?: string | null
  start_year?: string | null
  end_year?: string | null
  grade?: string | null
}

export interface CertificateItem {
  id: number
  title: string
  issuer?: string | null
  issued_date?: string | null
  credential_url?: string | null
  image_url?: string | null
}
