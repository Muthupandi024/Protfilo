from sqlalchemy import select

from app.core.config import settings
from app.core.security import hash_password
from app.db.base import Base
from app.db.session import AsyncSessionLocal, engine
from app.models import Achievement, BlogPost, Certificate, Education, Experience, Project, SiteSetting, Skill, SkillCategory, SocialLink, User


async def seed_data():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        existing_user = (await db.execute(select(User).where(User.email == settings.admin_email.lower()))).scalar_one_or_none()
        if not existing_user:
            db.add(User(email=settings.admin_email.lower(), full_name='Muthupandi C', password_hash=hash_password(settings.admin_password), is_admin=True))

        settings_list = [
            ('site_name', 'Muthupandi C', 'Portfolio site name'),
            ('professional_title', 'Aspiring Software Developer | Full-Stack Web Development | Python & Java', 'Professional title'),
            ('location', 'Sivakasi, Tamil Nadu, India', 'Location'),
            ('phone', '+91 8015899931', 'Phone'),
            ('email', 'cmuthupandi302@gmail.com', 'Email'),
            ('summary', 'B.Tech Information Technology student skilled in Python, Java, React.js, Flask, FastAPI, MySQL and RESTful API development, with hands-on experience in full-stack, AI and cybersecurity projects. Strong foundation in DSA, OOP and DBMS, seeking a Software Developer role to build scalable, secure and reliable software solutions.', 'Professional summary'),
        ]
        for key, value, description in settings_list:
            existing = (await db.execute(select(SiteSetting).where(SiteSetting.key == key))).scalar_one_or_none()
            if not existing:
                db.add(SiteSetting(key=key, value=value, description=description))

        if not (await db.execute(select(SkillCategory).where(SkillCategory.name == 'Languages'))).scalar_one_or_none():
            languages = SkillCategory(name='Languages', order=1)
            frameworks = SkillCategory(name='Frameworks', order=2)
            concepts = SkillCategory(name='Core Concepts', order=3)
            tools = SkillCategory(name='Tools', order=4)
            db.add_all([languages, frameworks, concepts, tools])
            await db.flush()
            db.add_all([
                Skill(name='Python', category_id=languages.id, sort_order=1),
                Skill(name='Java', category_id=languages.id, sort_order=2),
                Skill(name='SQL', category_id=languages.id, sort_order=3),
                Skill(name='JavaScript', category_id=languages.id, sort_order=4),
                Skill(name='HTML5', category_id=languages.id, sort_order=5),
                Skill(name='CSS3', category_id=languages.id, sort_order=6),
                Skill(name='React.js', category_id=frameworks.id, sort_order=1),
                Skill(name='Flask', category_id=frameworks.id, sort_order=2),
                Skill(name='FastAPI', category_id=frameworks.id, sort_order=3),
                Skill(name='NumPy', category_id=frameworks.id, sort_order=4),
                Skill(name='Pandas', category_id=frameworks.id, sort_order=5),
                Skill(name='scikit-learn', category_id=frameworks.id, sort_order=6),
                Skill(name='DSA', category_id=concepts.id, sort_order=1),
                Skill(name='OOP', category_id=concepts.id, sort_order=2),
                Skill(name='REST APIs', category_id=concepts.id, sort_order=3),
                Skill(name='DBMS', category_id=concepts.id, sort_order=4),
                Skill(name='JWT', category_id=concepts.id, sort_order=5),
                Skill(name='RBAC', category_id=concepts.id, sort_order=6),
                Skill(name='Cybersecurity', category_id=concepts.id, sort_order=7),
                Skill(name='AI/ML', category_id=concepts.id, sort_order=8),
                Skill(name='UI/UX', category_id=concepts.id, sort_order=9),
                Skill(name='IoT', category_id=concepts.id, sort_order=10),
                Skill(name='Git', category_id=tools.id, sort_order=1),
                Skill(name='GitHub', category_id=tools.id, sort_order=2),
                Skill(name='MySQL', category_id=tools.id, sort_order=3),
                Skill(name='SQLite', category_id=tools.id, sort_order=4),
                Skill(name='Power BI', category_id=tools.id, sort_order=5),
                Skill(name='Excel', category_id=tools.id, sort_order=6),
                Skill(name='Figma', category_id=tools.id, sort_order=7),
                Skill(name='Postman', category_id=tools.id, sort_order=8),
                Skill(name='VS Code', category_id=tools.id, sort_order=9),
                Skill(name='PyCharm', category_id=tools.id, sort_order=10),
                Skill(name='IntelliJ IDEA', category_id=tools.id, sort_order=11),
                Skill(name='Jupyter', category_id=tools.id, sort_order=12),
                Skill(name='Google Colab', category_id=tools.id, sort_order=13),
            ])

        if not (await db.execute(select(Experience).where(Experience.company == 'EI Systems / Robokwik'))).scalar_one_or_none():
            db.add_all([
                Experience(company='EI Systems / Robokwik', role='Web Design Intern', start_date='Oct 2025', end_date='Nov 2025', location='Remote', sort_order=1),
                Experience(company='Edunet Foundation', role='AI & ML Intern', start_date='Jul 2025', end_date='Aug 2025', location='Remote', sort_order=2),
            ])

        if not (await db.execute(select(Education).where(Education.institution == 'AAA College of Engineering and Technology'))).scalar_one_or_none():
            db.add(Education(institution='AAA College of Engineering and Technology', degree='B.Tech Information Technology', start_year='June 2023', end_year='June 2027', grade='CGPA 9.17', sort_order=1))
            db.add(Education(institution='Kalaimagal Hr. Sec. School', degree='HSC', grade='83%', sort_order=2))

        if not (await db.execute(select(Certificate).where(Certificate.title == 'Oracle Cloud Infrastructure 2025 Certified AI Foundations Associate'))).scalar_one_or_none():
            db.add_all([
                Certificate(title='Oracle Cloud Infrastructure 2025 Certified AI Foundations Associate', issuer='Oracle', issued_date='2025', credential_url='#', sort_order=1),
                Certificate(title='IBM SkillsBuild – Web Development Fundamentals', issuer='IBM SkillsBuild', issued_date='2025', credential_url='#', sort_order=2),
                Certificate(title='GUVI – Python Programming', issuer='GUVI', issued_date='2025', credential_url='#', sort_order=3),
                Certificate(title='Udemy – HTML, Python & Flask', issuer='Udemy', issued_date='2025', credential_url='#', sort_order=4),
                Certificate(title='Great Learning – Artificial Intelligence Fundamentals', issuer='Great Learning', issued_date='2025', credential_url='#', sort_order=5),
            ])

        if not (await db.execute(select(Achievement).where(Achievement.title == '1st Place – LINKED Event'))).scalar_one_or_none():
            db.add(Achievement(title='1st Place – LINKED Event', organization='Vortex \'26', event_name='NIT Tiruchirappalli', award_detail='₹2,500 Cash Prize', sort_order=1))

        if not (await db.execute(select(Project).where(Project.slug == 'hospital-management-system'))).scalar_one_or_none():
            db.add_all([
                Project(title='Hospital Management System', slug='hospital-management-system', short_description='Healthcare workflow management platform', long_description='A healthcare platform to manage appointments, patient records, and scheduling.', category='Full Stack', tech_stack='Python, React, MySQL, FastAPI', cover_image='https://example.com/hospital.jpg', github_url='https://github.com/example', live_url='https://example.com', featured=True, sort_order=1),
                Project(title='AI-Driven Cyber Digital Twin Platform', slug='ai-driven-cyber-digital-twin-platform', short_description='Digital twin platform for cybersecurity insights', long_description='A cybersecurity digital twin enabling simulation and monitoring of enterprise systems.', category='AI & Cybersecurity', tech_stack='Python, FastAPI, React, MySQL', cover_image='https://example.com/twin.jpg', github_url='https://github.com/example', live_url='https://example.com', featured=True, sort_order=2),
                Project(title='AI Career Navigator System', slug='ai-career-navigator-system', short_description='Career planning assistant', long_description='An AI-powered advisor helping students plan educational and professional growth.', category='AI', tech_stack='Python, React, Flask, MySQL', cover_image='https://example.com/career.jpg', github_url='https://github.com/example', live_url='https://example.com', featured=True, sort_order=3),
                Project(title='AI Disaster Relief Digital Twin Platform', slug='ai-disaster-relief-digital-twin-platform', short_description='Simulation and resource mapping for disaster response', long_description='A digital twin system for crisis monitoring and response planning.', category='AI & Systems', tech_stack='Python, React, MySQL, FastAPI', cover_image='https://example.com/disaster.jpg', github_url='https://github.com/example', live_url='https://example.com', featured=True, sort_order=4),
            ])

        if not (await db.execute(select(SocialLink).where(SocialLink.platform == 'GitHub'))).scalar_one_or_none():
            db.add_all([
                SocialLink(platform='GitHub', url='https://github.com/', icon='github'),
                SocialLink(platform='LinkedIn', url='https://linkedin.com/', icon='linkedin'),
                SocialLink(platform='Email', url='mailto:cmuthupandi302@gmail.com', icon='mail'),
            ])

        if not (await db.execute(select(BlogPost).where(BlogPost.slug == 'getting-started-with-fastapi'))).scalar_one_or_none():
            db.add(BlogPost(title='Getting Started with FastAPI', slug='getting-started-with-fastapi', content='FastAPI is a modern Python framework... ', cover_image='', tags='fastapi,python', is_published=True, sort_order=1))

        await db.commit()


if __name__ == '__main__':
    import asyncio
    asyncio.run(seed_data())
    print('Seed data loaded')
