from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from workshops.models import Workshop


# title, speaker, venue, seat limit, description
DEMO_WORKSHOPS = [
    ("AI & Machine Learning Workshop", "Dr. Ananya Rao", "Innovation Lab, Block A", 40,
     "Explore supervised learning, model evaluation, and practical ways to build a first machine-learning project with Python."),
    ("Django Full Stack Development", "Karthik Menon", "Computer Lab 2", 35,
     "Build a complete web application using Django models, forms, views, templates, authentication, and SQLite."),
    ("ReactJS Bootcamp", "Meera Iyer", "Seminar Hall 1", 45,
     "Learn components, props, state, hooks, and API integration by building a small responsive React application."),
    ("Cyber Security Fundamentals", "Rahul Deshpande", "Cyber Lab, Block C", 30,
     "An introduction to common web threats, secure passwords, network safety, and responsible security practices."),
    ("Data Science with Python", "Dr. Farah Khan", "Data Science Lab", 40,
     "Work through data cleaning, visualization, and exploratory analysis using Python and popular data science tools."),
    ("Cloud Computing using AWS", "Arjun Nair", "Seminar Hall 2", 50,
     "Understand cloud computing concepts and see how compute, storage, and networking services fit together."),
    ("Docker & Kubernetes Essentials", "Sanjay Kulkarni", "Computer Lab 1", 32,
     "Package an application in containers, learn core Docker commands, and understand the basics of Kubernetes workloads."),
    ("Deep Learning Applications", "Dr. Nisha Varma", "AI Research Lab", 28,
     "Discover neural network fundamentals and discuss practical image and text classification examples."),
    ("Generative AI Workshop", "Priya Shah", "Innovation Lab, Block A", 36,
     "Learn how generative models work, practice prompt design, and review responsible use of AI tools."),
    ("Database Design & SQL", "Vikram Joshi", "Database Lab", 40,
     "Design normalized relational schemas and write SQL queries for filtering, joining, and summarizing data."),
    ("Mobile App Development", "Sneha Patil", "Mobile Computing Lab", 34,
     "Plan a mobile user interface and learn the app development workflow from screens to device testing."),
    ("REST API Development", "Aditya Bose", "Computer Lab 3", 38,
     "Design resource-based endpoints, exchange JSON, validate requests, and document a REST API."),
    ("Git & GitHub Masterclass", "Neha Reddy", "Seminar Hall 1", 55,
     "Practice commits, branches, merges, pull requests, and collaborative workflows with Git and GitHub."),
    ("DevOps Fundamentals", "Manoj Thomas", "Systems Lab", 30,
     "Explore continuous integration, delivery pipelines, version control, and monitoring in a DevOps workflow."),
    ("UI/UX Design Workshop", "Aisha Fernandes", "Design Studio", 25,
     "Practice user research, wireframing, accessibility checks, and prototyping for a simple digital product."),
    ("Blockchain Basics", "Rohan Gupta", "Seminar Hall 2", 42,
     "Understand distributed ledgers, blocks, consensus, and common blockchain use cases through demonstrations."),
    ("IoT Systems Workshop", "Lavanya Krishnan", "Electronics Lab", 26,
     "Connect a microcontroller and sensor, collect readings, and discuss how IoT devices communicate."),
    ("Python Programming Masterclass", "Gaurav Sethi", "Computer Lab 2", 45,
     "Strengthen Python fundamentals with functions, collections, modules, exceptions, and small coding exercises."),
    ("Software Testing Techniques", "Pooja Menon", "Quality Lab", 32,
     "Compare manual and automated testing, write test cases, and learn the purpose of unit and integration tests."),
    ("Research Methodology Seminar", "Dr. S. Mukherjee", "Central Seminar Hall", 60,
     "Plan a research question, review literature, choose a method, and discuss citations and research ethics."),
]


class Command(BaseCommand):
    help = "Add demo workshops until the database contains 20 workshop records."

    def handle(self, *args, **options):
        target_count = 20
        created_count = 0
        today = timezone.localdate()

        for index, (title, speaker, venue, seats, description) in enumerate(
            DEMO_WORKSHOPS, start=1
        ):
            if Workshop.objects.count() >= target_count:
                break

            _, created = Workshop.objects.get_or_create(
                title=title,
                defaults={
                    "speaker_name": speaker,
                    "session_date": today + timedelta(days=index * 3),
                    "venue": venue,
                    "seat_limit": seats,
                    "description": description,
                },
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Added {created_count} demo workshops. "
                f"Total workshop records: {Workshop.objects.count()}."
            )
        )
