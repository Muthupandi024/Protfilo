from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.site_setting import SiteSetting
from app.schemas.settings import SiteSettingCreate, SiteSettingRead

router = APIRouter(prefix='/settings', tags=['settings'])


@router.get('', response_model=list[SiteSettingRead])
async def list_settings(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SiteSetting))
    return result.scalars().all()


@router.post('', response_model=SiteSettingRead, status_code=status.HTTP_201_CREATED)
async def create_setting(data: SiteSettingCreate, db: AsyncSession = Depends(get_db)):
    setting = SiteSetting(**data.model_dump())
    db.add(setting)
    await db.commit()
    await db.refresh(setting)
    return setting


@router.get('/{key}', response_model=SiteSettingRead)
async def read_setting(key: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(SiteSetting).where(SiteSetting.key == key))
    setting = result.scalar_one_or_none()
    if not setting:
        raise HTTPException(status_code=404, detail='Setting not found')
    return setting
