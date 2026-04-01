from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from content.models import UserProfile, JobPosting

class Command(BaseCommand):
    help = 'Imports sample data into the database'

    def handle(self, *args, **kwargs):
        # Create sample users
        users_data = [
            {"username": "free_user", "email": "free@example.com", "password": "password123", "is_premium": False},
            {"username": "premium_user", "email": "premium@example.com", "password": "password123", "is_premium": True},
        ]

        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data["username"],
                defaults={
                    "email": user_data["email"],
                }
            )
            if created:
                user.set_password(user_data["password"])
                user.save()

            # Create or update user profile
            profile, created = UserProfile.objects.get_or_create(
                user=user,
                defaults={"has_active_subscription": user_data["is_premium"]}
            )
            if not created:
                profile.has_active_subscription = user_data["is_premium"]
                profile.save()

        # Create sample job postings
        jobs = [
            {
                "title": "Senior Python Developer",
                "description": "We are looking for an experienced Python developer to join our team...",
                "location": "San Francisco, CA",
                "company_name": "TechCorp Inc.",
                "salary_range": "$120,000 - $160,000",
                "application_link": "https://techcorp.com/careers/python-dev"
            },
            {
                "title": "Full Stack Engineer",
                "description": "Join our dynamic team to build amazing web applications...",
                "location": "New York, NY",
                "company_name": "StartupXYZ",
                "salary_range": "$100,000 - $140,000",
                "application_link": "https://startupxyz.com/jobs/fullstack"
            },
            {
                "title": "DevOps Engineer",
                "description": "Help us scale our infrastructure and improve deployment processes...",
                "location": "Austin, TX",
                "company_name": "CloudTech Solutions",
                "salary_range": "$110,000 - $150,000",
                "application_link": "https://cloudtech.com/careers/devops"
            },
            {
                "title": "Frontend Developer",
                "description": "Create beautiful and responsive user interfaces...",
                "location": "Remote",
                "company_name": "DigitalAgency Pro",
                "salary_range": "$90,000 - $130,000",
                "application_link": "https://digitalagency.com/jobs/frontend"
            },
            {
                "title": "Data Scientist",
                "description": "Analyze large datasets and build machine learning models...",
                "location": "Seattle, WA",
                "company_name": "DataDriven Corp",
                "salary_range": "$130,000 - $170,000",
                "application_link": "https://datadriven.com/careers/data-scientist"
            },
            {
                "title": "Mobile App Developer",
                "description": "Develop native iOS and Android applications...",
                "location": "Los Angeles, CA",
                "company_name": "AppWorks Studio",
                "salary_range": "$95,000 - $135,000",
                "application_link": "https://appworks.com/jobs/mobile-dev"
            }
        ]

        for data in jobs:
            JobPosting.objects.get_or_create(**data)

        self.stdout.write(self.style.SUCCESS('Successfully imported sample data.'))