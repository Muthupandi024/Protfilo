from pydantic import BaseModel, EmailStr, Field

from app.schemas.common import OrmModel


class SocialLinkRead(OrmModel):
    id: int
    platform: str
    url: str
    icon: str | None = None


class SkillRead(OrmModel):
    id: int
    name: str
    category_id: int | None = None
    description: str | None = None
    sort_order: int = 0
    icon: str | None = None
    proficiency: int | None = None


class SkillCategoryRead(OrmModel):
    id: int
    name: str
    order: int = 0


class ExperienceRead(OrmModel):
    id: int
    company: str
    role: str
    start_date: str | None = None
    end_date: str | None = None
    description: str | None = None
    location: str | None = None
    sort_order: int = 0


class ProjectRead(OrmModel):
    id: int
    title: str
    slug: str
    short_description: str | None = None
    long_description: str | None = None
    category: str | None = None
    tech_stack: str | None = None
    cover_image: str | None = None
    gallery: str | None = None
    github_url: str | None = None
    live_url: str | None = None
    featured: bool = False
    is_visible: bool = True
    sort_order: int = 0


class EducationRead(OrmModel):
    id: int
    institution: str
    degree: str
    field_of_study: str | None = None
    start_year: str | None = None
    end_year: str | None = None
    grade: str | None = None
    description: str | None = None
    sort_order: int = 0


class CertificateRead(OrmModel):
    id: int
    title: str
    issuer: str | None = None
    issued_date: str | None = None
    credential_url: str | None = None
    image_url: str | None = None
    description: str | None = None
    sort_order: int = 0


class AchievementRead(OrmModel):
    id: int
    title: str
    organization: str | None = None
    event_name: str | None = None
    award_detail: str | None = None
    description: str | None = None
    sort_order: int = 0


class BlogPostRead(OrmModel):
    id: int
    title: str
    slug: str
    content: str | None = None
    cover_image: str | None = None
    tags: str | None = None
    is_published: bool = False
    sort_order: int = 0


class ContactMessageCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=200)
    email: EmailStr
    subject: str | None = Field(default=None, max_length=255)
    message: str = Field(..., min_length=10, max_length=4000)


class ContactMessageRead(OrmModel):
    id: int
    name: str
    email: str
    subject: str | None = None
    message: str
    is_read: bool = False


class TrackVisitRequest(BaseModel):
    path: str = Field(..., min_length=1, max_length=255)
    user_agent: str | None = None


class AnalyticsSummary(BaseModel):
    total_visits: int
    unique_visitors: int
    top_pages: list[dict]
    recent_visits: list[dict]


class UploadResponse(BaseModel):
    filename: str
    path: str
    url: str
