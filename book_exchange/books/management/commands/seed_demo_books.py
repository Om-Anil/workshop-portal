from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from books.models import Book


# title, author, ISBN, edition, copies, availability, description
DEMO_BOOKS = [
    ('Clean Code', 'Robert C. Martin', '9780132350884', 1, 3, 'Available', 'A practical guide to writing readable, maintainable software and improving code quality.'),
    ('Introduction to Algorithms', 'Thomas H. Cormen', '9780262046305', 4, 2, 'Reserved', 'A comprehensive textbook covering core algorithms, data structures, and analysis techniques.'),
    ('Python Crash Course', 'Eric Matthes', '9781718502703', 3, 4, 'Available', 'A project-based introduction to Python with hands-on exercises and practical applications.'),
    ('Design Patterns', 'Erich Gamma', '9780201633610', 1, 1, 'Borrowed', 'The classic catalogue of reusable object-oriented software design patterns.'),
    ('The Pragmatic Programmer', 'David Thomas', '9780135957059', 2, 3, 'Available', 'Timeless advice and techniques for becoming a more effective and adaptable programmer.'),
    ('Database System Concepts', 'Abraham Silberschatz', '9780078022159', 7, 2, 'Reserved', 'A detailed introduction to database architecture, relational models, SQL, and transactions.'),
    ('Artificial Intelligence: A Modern Approach', 'Stuart Russell', '9780134610993', 4, 2, 'Available', 'An overview of artificial intelligence concepts, search, reasoning, learning, and applications.'),
    ('Computer Networks', 'Andrew S. Tanenbaum', '9780132126953', 5, 1, 'Borrowed', 'A broad introduction to network architecture, protocols, security, and communication systems.'),
    ('Fluent Python', 'Luciano Ramalho', '9781492056355', 2, 3, 'Available', 'Explore Python language features and idioms for writing expressive, efficient applications.'),
    ('Introduction to Machine Learning', 'Ethem Alpaydin', '9780262043793', 4, 2, 'Reserved', 'An accessible foundation in machine learning methods, evaluation, and practical modeling.'),
    ('Operating System Concepts', 'Abraham Silberschatz', '9781119800361', 10, 3, 'Available', 'Study processes, memory, storage, concurrency, and other core operating system concepts.'),
    ('Structure and Interpretation of Computer Programs', 'Harold Abelson', '9780262510875', 2, 1, 'Borrowed', 'A foundational text exploring programming abstractions and the structure of computation.'),
    ('Learning Web Design', 'Jennifer Niederst Robbins', '9781491960202', 5, 4, 'Available', 'Learn the fundamentals of HTML, CSS, responsive design, and modern website construction.'),
    ('Computer Organization and Design', 'David A. Patterson', '9780128201091', 6, 2, 'Reserved', 'An introduction to processor design, instruction sets, performance, and computer architecture.'),
    ('Refactoring', 'Martin Fowler', '9780134757599', 2, 2, 'Available', 'A practical guide to improving the design of existing code through small, safe transformations.'),
    ('The Linux Command Line', 'William E. Shotts Jr.', '9781593279523', 2, 1, 'Borrowed', 'Learn shell navigation, file management, scripting, and command-line tools on Linux.'),
    ('Hands-On Data Analysis with Pandas', 'Stefanie Molin', '9781800208096', 2, 3, 'Available', 'A practical guide to cleaning, transforming, visualizing, and analyzing data with Python.'),
    ('Computer Security', 'William Stallings', '9780134794105', 3, 2, 'Reserved', 'An introduction to security principles, cryptography, network defense, and system protection.'),
    ('Eloquent JavaScript', 'Marijn Haverbeke', '9781593279509', 3, 4, 'Available', 'Explore JavaScript programming through clear explanations, examples, and coding projects.'),
    ('A Common-Sense Guide to Data Structures and Algorithms', 'Jay Wengrow', '9781680507225', 2, 2, 'Available', 'Build a practical understanding of algorithms and data structures with approachable examples.'),
]


class Command(BaseCommand):
    help = 'Create up to 20 sample books for demonstrating the book exchange.'

    def handle(self, *args, **options):
        User = get_user_model()
        owner, created = User.objects.get_or_create(
            username='demo_reader',
            defaults={'email': 'demo-reader@example.com'},
        )
        if created:
            owner.set_unusable_password()
            owner.save(update_fields=['password'])

        existing_count = Book.objects.count()
        created_count = 0
        for title, author, isbn, edition, copies, status, description in DEMO_BOOKS:
            if Book.objects.count() >= 20:
                break
            _, was_created = Book.objects.get_or_create(
                title=title,
                defaults={
                    'author': author,
                    'isbn': isbn,
                    'edition': edition,
                    'copy_count': copies,
                    'availability_status': status,
                    'description': description,
                    'owner': owner,
                },
            )
            created_count += int(was_created)

        self.stdout.write(self.style.SUCCESS(
            f'Added {created_count} books. Total books: {Book.objects.count()} '
            f'(before command: {existing_count}).'
        ))
