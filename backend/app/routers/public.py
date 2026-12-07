import hashlib
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy import and_, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.db.session import get_db
from app.models.achievement import Achievement
from app.models.blog_post import BlogPost
from app.models.certificate import Certificate
from app.models.education import Education
from app.models.experience import Experience
from app.models.message import Message
from app.models.page_view import PageView
from app.models.project import Project
from app.models.site_setting import SiteSetting
from app.models.skill import Skill, SkillCategory
from app.models.social_link import SocialLink
from app.schemas.portfolio import (
    AchievementRead,
    BlogPostRead,
    CertificateRead,
    ContactMessageCreate,
    EducationRead,
    ExperienceRead,
    ProjectRead,
    SkillCategoryRead,
    SkillRead,
    TrackVisitRequest,
)
from app.services.email_service import send_contact_email

router = APIRouter(tags=['public'])


def hash_ip(ip: str | None) -> str | None:
    if not ip:
        return None
    return hashlib.sha256(ip.encode('utf-8')).hexdigest()


def build_pagination_query(query, q: str | None, fields):
    if q:
        search = or_(*[field.ilike(f'%{q}%') for field in fields])
        query = query.where(search)
    return query


@router.get('/social-links', response_model=list[dict])
async def get_social_links(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SocialLink).order_by(SocialLink.platform))
    rows = result.scalars().all()
    return [{'id': item.id, 'platform': item.platform, 'url': item.url, 'icon': item.icon} for item in rows]


@router.get('/skills', response_model=list[dict])
async def get_skills(db: AsyncSession = Depends(get_db)):
    categories = (await db.execute(select(SkillCategory).order_by(SkillCategory.order))).scalars().all()
    skills = (await db.execute(select(Skill).order_by(Skill.sort_order))).scalars().all()
    skills_by_category = {}
    for skill in skills:
        skills_by_category.setdefault(skill.category_id, []).append({
            'id': skill.id,
            'name': skill.name,
            'description': skill.description,
            'icon': skill.icon,
            'proficiency': skill.proficiency,
            'sort_order': skill.sort_order,
        })

    return [
        {'id': category.id, 'name': category.name, 'order': category.order, 'skills': skills_by_category.get(category.id, [])}
        for category in categories
    ]


@router.get('/experience', response_model=list[ExperienceRead])
async def get_experience(
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    q: str | None = None,
):
    query = select(Experience)
    query = build_pagination_query(query, q, [Experience.company, Experience.role, Experience.location])
    query = query.order_by(Experience.sort_order.asc())
    query = query.offset((page - 1) * limit).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get('/projects', response_model=list[ProjectRead])
async def get_projects(
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    q: str | None = None,
):
    query = select(Project).where(Project.is_visible.is_(True))
    query = build_pagination_query(query, q, [Project.title, Project.category, Project.short_description])
    query = query.order_by(Project.sort_order.asc())
    query = query.offset((page - 1) * limit).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get('/projects/{slug}', response_model=ProjectRead)
async def get_project_by_slug(slug: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Project).where(Project.slug == slug, Project.is_visible.is_(True)))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Project not found')
    return project


@router.get('/education', response_model=list[EducationRead])
async def get_education(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Education).order_by(Education.sort_order.asc()))
    return result.scalars().all()


@router.get('/certificates', response_model=list[CertificateRead])
async def get_certificates(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Certificate).order_by(Certificate.sort_order.asc()))
    return result.scalars().all()


@router.get('/achievements', response_model=list[AchievementRead])
async def get_achievements(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Achievement).order_by(Achievement.sort_order.asc()))
    return result.scalars().all()


@router.get('/blog', response_model=list[BlogPostRead])
async def get_blog_posts(db: AsyncSession = Depends(get_db), q: str | None = None):
    query = select(BlogPost).where(BlogPost.is_published.is_(True))
    query = build_pagination_query(query, q, [BlogPost.title, BlogPost.tags])
    query = query.order_by(BlogPost.sort_order.asc())
    result = await db.execute(query)
    return result.scalars().all()


@router.get('/blog/{slug}', response_model=BlogPostRead)
async def get_blog_post(slug: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(BlogPost).where(BlogPost.slug == slug, BlogPost.is_published.is_(True)))
    post = result.scalar_one_or_none()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Blog post not found')
    return post


@router.post('/contact', status_code=status.HTTP_201_CREATED)
async def contact_us(payload: ContactMessageCreate, db: AsyncSession = Depends(get_db)):
    message = Message(
        name=payload.name,
        email=payload.email,
        subject=payload.subject,
        message=payload.message,
        is_read=False,
    )
    db.add(message)
    await db.commit()
    await db.refresh(message)

    sent = send_contact_email(payload.name, str(payload.email), payload.subject or 'Portfolio Enquiry', payload.message)
    return {'detail': 'Message sent successfully', 'email_sent': sent, 'id': message.id}


@router.post('/track-visit')
async def track_visit(payload: TrackVisitRequest, request: Request, db: AsyncSession = Depends(get_db)):
    ip = request.headers.get('x-forwarded-for') or request.client.host if request.client else None
    view = PageView(
        path=payload.path,
        timestamp=datetime.utcnow(),
        hashed_ip=hash_ip(ip),
        user_agent=payload.user_agent or request.headers.get('user-agent'),
    )
    db.add(view)
    await db.commit()
    return {'detail': 'Visit tracked'}

