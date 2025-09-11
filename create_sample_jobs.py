"""
Script to populate sample job postings for testing
"""

from app.core.database import SessionLocal
from app.models.job_posting import JobPosting, JobType, ExperienceLevel, JobStatus
from app.models.user import User, UserType
from app.core.security import get_password_hash
from datetime import datetime, date

def create_sample_data():
    db = SessionLocal()
    
    try:
        # Create sample users
        # Employer 1
        employer1 = User(
            email="empresa1@meufree.com",
            username="empresa1",
            full_name="Tech Solutions Ltda",
            hashed_password=get_password_hash("123456"),
            user_type=UserType.EMPLOYER.value,
            phone="11999999999",
            document="12345678000199",
            is_active=True,
            is_verified=True
        )
        
        # Employer 2
        employer2 = User(
            email="empresa2@meufree.com",
            username="empresa2",
            full_name="Digital Marketing Corp",
            hashed_password=get_password_hash("123456"),
            user_type=UserType.EMPLOYER.value,
            phone="11988888888",
            document="98765432000188",
            is_active=True,
            is_verified=True
        )
        
        # Job Seeker
        job_seeker = User(
            email="candidato@meufree.com",
            username="candidato1",
            full_name="João Silva",
            hashed_password=get_password_hash("123456"),
            user_type=UserType.JOB_SEEKER.value,
            phone="11977777777",
            document="12345678901",
            is_active=True,
            is_verified=True
        )
        
        # Admin
        admin = User(
            email="admin@meufree.com",
            username="admin",
            full_name="Administrator",
            hashed_password=get_password_hash("admin123"),
            user_type=UserType.ADMIN.value,
            phone="11966666666",
            document="99999999999",
            is_active=True,
            is_verified=True
        )
        
        db.add_all([employer1, employer2, job_seeker, admin])
        db.commit()
        db.refresh(employer1)
        db.refresh(employer2)
        
        # Create sample job postings
        jobs = [
            JobPosting(
                title="Desenvolvedor Python Sênior",
                company_name="Tech Solutions Ltda",
                description="Buscamos um desenvolvedor Python experiente para liderar projetos de desenvolvimento web. Experiência com FastAPI, Django e bancos de dados relacionais é essencial.",
                requirements="- 5+ anos de experiência com Python\n- Conhecimento em FastAPI ou Django\n- Experiência com bancos de dados (PostgreSQL, MySQL)\n- Conhecimento em Git e Docker\n- Inglês intermediário",
                responsibilities="- Desenvolver APIs RESTful\n- Liderar uma equipe de 3 desenvolvedores\n- Realizar code reviews\n- Participar da arquitetura do sistema",
                job_type=JobType.FULL_TIME.value,
                experience_level=ExperienceLevel.SENIOR.value,
                location="São Paulo, SP",
                remote_work=True,
                salary_min=8000.0,
                salary_max=12000.0,
                benefits=["Vale alimentação", "Plano de saúde", "Home office", "Horário flexível"],
                application_deadline=date(2024, 12, 31),
                contact_email="rh@techsolutions.com",
                tags=["Python", "FastAPI", "Django", "PostgreSQL", "Docker"],
                employer_id=employer1.id,
                status=JobStatus.ACTIVE.value
            ),
            JobPosting(
                title="Designer UX/UI Pleno",
                company_name="Digital Marketing Corp",
                description="Procuramos um designer UX/UI criativo para criar experiências digitais incríveis. Você será responsável por todo o processo de design, desde a pesquisa até a entrega final.",
                requirements="- 3+ anos de experiência em UX/UI\n- Domínio do Figma e Adobe Creative Suite\n- Conhecimento em prototipagem\n- Portfolio atualizado\n- Conhecimento básico de HTML/CSS",
                responsibilities="- Criar wireframes e protótipos\n- Desenvolver interfaces de usuário\n- Realizar pesquisas com usuários\n- Colaborar com desenvolvedores\n- Manter design system",
                job_type=JobType.FULL_TIME.value,
                experience_level=ExperienceLevel.MID.value,
                location="Rio de Janeiro, RJ",
                remote_work=False,
                salary_min=5000.0,
                salary_max=8000.0,
                benefits=["Vale refeição", "Plano de saúde", "Vale transporte", "Cursos e certificações"],
                application_deadline=date(2024, 11, 30),
                contact_email="recrutamento@digitalmarketing.com",
                tags=["UX", "UI", "Figma", "Design", "Prototipagem"],
                employer_id=employer2.id,
                status=JobStatus.ACTIVE.value
            ),
            JobPosting(
                title="Analista de Marketing Digital Júnior",
                company_name="Digital Marketing Corp",
                description="Oportunidade para iniciar carreira em marketing digital. Você irá apoiar campanhas de marketing online e análise de métricas.",
                requirements="- Formação em Marketing, Publicidade ou áreas relacionadas\n- Conhecimento básico em Google Analytics\n- Interesse em redes sociais\n- Excel intermediário\n- Inglês básico",
                responsibilities="- Apoiar criação de campanhas\n- Monitorar métricas de performance\n- Criar relatórios\n- Gerenciar redes sociais\n- Pesquisa de mercado",
                job_type=JobType.FULL_TIME.value,
                experience_level=ExperienceLevel.JUNIOR.value,
                location="Rio de Janeiro, RJ",
                remote_work=True,
                salary_min=3000.0,
                salary_max=4500.0,
                benefits=["Vale alimentação", "Plano de saúde", "Home office", "Treinamentos"],
                application_deadline=date(2024, 12, 15),
                contact_email="vagas@digitalmarketing.com",
                tags=["Marketing Digital", "Google Analytics", "Redes Sociais", "Excel"],
                employer_id=employer2.id,
                status=JobStatus.ACTIVE.value
            ),
            JobPosting(
                title="Desenvolvedor Frontend React",
                company_name="Tech Solutions Ltda",
                description="Desenvolvedor frontend para criar interfaces modernas e responsivas usando React e tecnologias relacionadas.",
                requirements="- 2+ anos de experiência com React\n- Conhecimento em JavaScript ES6+\n- Experiência com CSS3 e HTML5\n- Conhecimento em Redux ou Context API\n- Git/GitHub",
                responsibilities="- Desenvolver componentes React\n- Integrar com APIs REST\n- Garantir responsividade\n- Otimizar performance\n- Manter código limpo",
                job_type=JobType.FULL_TIME.value,
                experience_level=ExperienceLevel.MID.value,
                location="São Paulo, SP",
                remote_work=True,
                salary_min=5500.0,
                salary_max=8500.0,
                benefits=["Vale alimentação", "Plano de saúde", "Home office", "Setup home office"],
                application_deadline=date(2024, 12, 20),
                contact_email="dev@techsolutions.com",
                tags=["React", "JavaScript", "Frontend", "CSS", "HTML"],
                employer_id=employer1.id,
                status=JobStatus.ACTIVE.value
            ),
            JobPosting(
                title="Estágio em Desenvolvimento Web",
                company_name="Tech Solutions Ltda",
                description="Oportunidade de estágio para estudantes de ciência da computação, sistemas de informação ou áreas relacionadas.",
                requirements="- Cursando ciência da computação ou áreas relacionadas\n- Conhecimento básico em HTML, CSS, JavaScript\n- Interesse em aprender Python\n- Disponibilidade de 6 horas diárias",
                responsibilities="- Apoiar desenvolvimento de funcionalidades\n- Participar de reuniões de equipe\n- Aprender tecnologias modernas\n- Realizar testes\n- Documentar código",
                job_type=JobType.INTERNSHIP.value,
                experience_level=ExperienceLevel.ENTRY.value,
                location="São Paulo, SP",
                remote_work=False,
                salary_min=1500.0,
                salary_max=2000.0,
                benefits=["Vale transporte", "Vale refeição", "Mentoria", "Certificados"],
                application_deadline=date(2024, 11, 25),
                contact_email="estagio@techsolutions.com",
                tags=["Estágio", "HTML", "CSS", "JavaScript", "Python"],
                employer_id=employer1.id,
                status=JobStatus.ACTIVE.value
            ),
            JobPosting(
                title="Freelancer - Criação de Logo",
                company_name="Digital Marketing Corp",
                description="Projeto pontual para criação de logo e identidade visual para nova marca. Prazo de 2 semanas.",
                requirements="- Portfolio com logos criados\n- Experiência em branding\n- Domínio do Illustrator\n- Criatividade e proatividade",
                responsibilities="- Briefing com cliente\n- Criação de conceitos\n- Desenvolvimento do logo\n- Entrega de arquivos finais\n- 2 rodadas de revisão",
                job_type=JobType.FREELANCE.value,
                experience_level=ExperienceLevel.MID.value,
                location="Remoto",
                remote_work=True,
                salary_min=1500.0,
                salary_max=3000.0,
                benefits=["Pagamento por projeto", "Portfolio"],
                application_deadline=date(2024, 10, 30),
                contact_email="projetos@digitalmarketing.com",
                tags=["Logo", "Branding", "Illustrator", "Freelance", "Design"],
                employer_id=employer2.id,
                status=JobStatus.ACTIVE.value
            )
        ]
        
        db.add_all(jobs)
        db.commit()
        
        print(f"Created {len(jobs)} sample job postings successfully!")
        print("Sample users created:")
        print("- Employer 1: empresa1@meufree.com / 123456")
        print("- Employer 2: empresa2@meufree.com / 123456")
        print("- Job Seeker: candidato@meufree.com / 123456")
        print("- Admin: admin@meufree.com / admin123")
        
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()