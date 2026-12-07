from datetime import datetime

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy import func, select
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
from app.models.user import User
from app.routers.auth import get_current_user
from app.schemas.settings import SiteSettingCreate, SiteSettingRead

router = APIRouter(prefix='/admin', tags=['admin'])


async def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Admin access required')
    return current_user


@router.get('/dashboard')
async def dashboard(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    totals = {
        'projects': await db.scalar(select(func.count(Project.id))),
        'skills': await db.scalar(select(func.count(Skill.id))),
        'certificates': await db.scalar(select(func.count(Certificate.id))),
        'messages': await db.scalar(select(func.count(Message.id))),
        'unread_messages': await db.scalar(select(func.count(Message.id)).where(Message.is_read.is_(False))),
        'visitors': await db.scalar(select(func.count(func.distinct(PageView.hashed_ip)))),
    }
    return totals


@router.get('/analytics')
async def analytics(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    total_visits = await db.scalar(select(func.count(PageView.id)))
    unique_visitors = await db.scalar(select(func.count(func.distinct(PageView.hashed_ip))))
    top_pages = await db.execute(
        select(PageView.path, func.count(PageView.id).label('count'))
        .group_by(PageView.path)
        .order_by(func.count(PageView.id).desc())
        .limit(10)
    )
    recent = await db.execute(select(PageView).order_by(PageView.timestamp.desc()).limit(10))
    return {
        'total_visits': total_visits or 0,
        'unique_visitors': unique_visitors or 0,
        'top_pages': [{'path': row[0], 'count': row[1]} for row in top_pages.all()],
        'recent_visits': [
            {'path': item.path, 'timestamp': item.timestamp.isoformat(), 'hashed_ip': item.hashed_ip}
            for item in recent.scalars().all()
        ],
    }


@router.get('/messages')
async def list_messages(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(Message).order_by(Message.id.desc()))
    return result.scalars().all()


@router.patch('/messages/{message_id}')
async def update_message(message_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    message = await db.get(Message, message_id)
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Message not found')
    for key, value in payload.items():
        if hasattr(message, key) and key != 'id':
            setattr(message, key, value)
    await db.commit()
    await db.refresh(message)
    return message


@router.delete('/messages/{message_id}')
async def delete_message(message_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    message = await db.get(Message, message_id)
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Message not found')
    await db.delete(message)
    await db.commit()
    return {'detail': 'Message deleted'}


@router.get('/settings')
async def admin_settings(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(SiteSetting).order_by(SiteSetting.key))
    return result.scalars().all()


@router.post('/settings', response_model=SiteSettingRead, status_code=status.HTTP_201_CREATED)
async def create_setting(data: SiteSettingCreate, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = SiteSetting(**data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/settings/{key}')
async def update_setting(key: str, data: SiteSettingCreate, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = (await db.execute(select(SiteSetting).where(SiteSetting.key == key))).scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Setting not found')
    item.key = data.key
    item.value = data.value
    item.description = data.description
    await db.commit()
    await db.refresh(item)
    return item


@router.get('/social-links')
async def list_social_links(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(SocialLink).order_by(SocialLink.platform))
    return result.scalars().all()


@router.post('/social-links')
async def create_social_link(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = SocialLink(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/social-links/{link_id}')
async def update_social_link(link_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(SocialLink, link_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Link not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/social-links/{link_id}')
async def delete_social_link(link_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(SocialLink, link_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Link not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Link deleted'}


@router.get('/skills')
async def list_skills_admin(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(Skill).order_by(Skill.sort_order.asc()))
    return result.scalars().all()


@router.post('/skills')
async def create_skill(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = Skill(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/skills/{skill_id}')
async def update_skill(skill_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Skill, skill_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Skill not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/skills/{skill_id}')
async def delete_skill(skill_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Skill, skill_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Skill not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Skill deleted'}


@router.get('/projects')
async def list_projects_admin(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(Project).order_by(Project.sort_order.asc()))
    return result.scalars().all()


@router.post('/projects')
async def create_project(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = Project(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/projects/{project_id}')
async def update_project(project_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Project, project_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Project not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/projects/{project_id}')
async def delete_project(project_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Project, project_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Project not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Project deleted'}


@router.get('/blog')
async def list_blog_admin(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(BlogPost).order_by(BlogPost.sort_order.asc()))
    return result.scalars().all()


@router.post('/blog')
async def create_blog(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = BlogPost(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/blog/{post_id}')
async def update_blog(post_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(BlogPost, post_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Blog post not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/blog/{post_id}')
async def delete_blog(post_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(BlogPost, post_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Blog post not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Blog post deleted'}


@router.get('/education')
async def list_education_admin(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(Education).order_by(Education.sort_order.asc()))
    return result.scalars().all()


@router.post('/education')
async def create_education(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = Education(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/education/{education_id}')
async def update_education(education_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Education, education_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Education entry not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/education/{education_id}')
async def delete_education(education_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Education, education_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Education entry not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Education entry deleted'}


@router.get('/certificates')
async def list_certificates_admin(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(Certificate).order_by(Certificate.sort_order.asc()))
    return result.scalars().all()


@router.post('/certificates')
async def create_certificate(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = Certificate(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/certificates/{certificate_id}')
async def update_certificate(certificate_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Certificate, certificate_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Certificate not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/certificates/{certificate_id}')
async def delete_certificate(certificate_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Certificate, certificate_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Certificate not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Certificate deleted'}


@router.get('/achievements')
async def list_achievements_admin(db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    result = await db.execute(select(Achievement).order_by(Achievement.sort_order.asc()))
    return result.scalars().all()


@router.post('/achievements')
async def create_achievement(payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = Achievement(**payload)
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.patch('/achievements/{achievement_id}')
async def update_achievement(achievement_id: int, payload: dict, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Achievement, achievement_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Achievement not found')
    for key, value in payload.items():
        setattr(item, key, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/achievements/{achievement_id}')
async def delete_achievement(achievement_id: int, db: AsyncSession = Depends(get_db), _: User = Depends(require_admin)):
    item = await db.get(Achievement, achievement_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Achievement not found')
    await db.delete(item)
    await db.commit()
    return {'detail': 'Achievement deleted'}


@router.post('/upload/image')
async def upload_image(file: UploadFile = File(...), _: User = Depends(require_admin)):
    allowed_types = {'image/jpeg', 'image/png', 'image/webp'}
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Invalid image type')

    stream = file.file
    stream.seek(0, 2)
    size = stream.tell()
    stream.seek(0)
    if size > 5 * 1024 * 1024:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Image too large')

    from pathlib import Path
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    safe_name = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{file.filename.replace(' ', '_')}"
    file_path = upload_dir / safe_name
    with file_path.open('wb') as out:
        while True:
            chunk = file.file.read(1024 * 64)
            if not chunk:
                break
            out.write(chunk)
    return {'filename': file_path.name, 'path': str(file_path), 'url': f'/uploads/{file_path.name}'}


@router.post('/upload/resume')
async def upload_resume(file: UploadFile = File(...), _: User = Depends(require_admin)):
    allowed_types = {'application/pdf'}
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Invalid resume type')

    stream = file.file
    stream.seek(0, 2)
    size = stream.tell()
    stream.seek(0)
    if size > 10 * 1024 * 1024:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Resume too large')

    from pathlib import Path
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    safe_name = f"resume_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}.pdf"
    file_path = upload_dir / safe_name
    with file_path.open('wb') as out:
        while True:
            chunk = file.file.read(1024 * 64)
            if not chunk:
                break
            out.write(chunk)
    return {'filename': file_path.name, 'path': str(file_path), 'url': f'/uploads/{file_path.name}'}
