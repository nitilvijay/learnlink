"""
Sample data population script for LearnLink
Run this after migrations to populate the database with sample data
"""

from django.core.management.base import BaseCommand
from learnlink.models import Subject, Topic, Resource
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Populates the database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Populating database with sample data...')

        # We store semester as integer on Subject. Create sample subjects across semesters 1..8.
        subjects_data = [
            # semester 1
            ("CS101", "Introduction to Programming", 1),
            ("CS102", "Data Structures", 1),
            ("MATH101", "Calculus I", 1),
            # semester 2
            ("CS201", "Algorithms", 2),
            ("CS202", "Database Management Systems", 2),
            ("CS2003", "Object Oriented Programming", 2),
            # semester 3
            ("CS301", "Operating Systems", 3),
            ("CS302", "Computer Networks", 3),
            # semester 4
            ("CS401", "Software Engineering", 4),
            ("CS402", "Compiler Design", 4),
            # semester 5..8 (sample placeholders)
            ("CS501", "Advanced Topics I", 5),
            ("CS601", "Advanced Topics II", 6),
            ("CS701", "Elective I", 7),
            ("CS801", "Elective II", 8),
        ]

        created_subjects = {}
        for code, name, sem in subjects_data:
            subj, _ = Subject.objects.get_or_create(code=code, defaults={'name': name, 'semester': sem})
            created_subjects[code] = subj

        self.stdout.write(self.style.SUCCESS('✓ Subjects created'))

        # Create Topics for some subjects (example for Data Structures and Algorithms)
        cs102 = created_subjects.get('CS102')
        cs201 = created_subjects.get('CS201')
        cs202 = created_subjects.get('CS202')
        math101 = created_subjects.get('MATH101')

        if cs102:
            topics_cs102 = [
                'Introduction to Data Structures',
                'Arrays and Strings',
                'Linked Lists',
                'Stacks and Queues',
                'Trees and Binary Trees',
                'Graph Data Structures',
                'Sorting Algorithms',
                'Searching Algorithms',
                'Hash Tables',
            ]
            for topic_name in topics_cs102:
                Topic.objects.get_or_create(name=topic_name, defaults={'subject': cs102})

        if cs201:
            topics_cs201 = [
                'Algorithm Analysis',
                'Divide and Conquer',
                'Greedy Algorithms',
                'Dynamic Programming',
                'Graph Algorithms',
                'Backtracking',
            ]
            for topic_name in topics_cs201:
                Topic.objects.get_or_create(name=topic_name, defaults={'subject': cs201})

        if cs202:
            topics_cs202 = [
                'Introduction to Databases',
                'SQL Basics',
                'Normalization',
                'Transactions',
                'Indexing',
            ]
            for topic_name in topics_cs202:
                Topic.objects.get_or_create(name=topic_name, defaults={'subject': cs202})

        if math101:
            topics_math101 = [
                'Limits and Continuity',
                'Derivatives',
                'Integration',
                'Applications of Calculus',
            ]
            for topic_name in topics_math101:
                Topic.objects.get_or_create(name=topic_name, defaults={'subject': math101})

        self.stdout.write(self.style.SUCCESS('✓ Topics created'))

        # Create some sample resources (link them if the topic exists)
        try:
            arrays_topic = Topic.objects.get(name='Arrays and Strings', subject=cs102)
        except Exception:
            arrays_topic = None

        if arrays_topic:
            Resource.objects.get_or_create(
                title='Array Operations - Complete Guide',
                defaults={
                    'description': 'Comprehensive notes covering all array operations including insertion, deletion, searching, and sorting.',
                    'resource_type': 'notes',
                    'topic': arrays_topic,
                    'is_important': True,
                    'video_url': 'https://www.youtube.com/watch?v=example',
                    'rating': 4.5,
                    'rating_count': 10,
                }
            )

        try:
            linked_list_topic = Topic.objects.get(name='Linked Lists', subject=cs102)
        except Exception:
            linked_list_topic = None

        if linked_list_topic:
            Resource.objects.get_or_create(
                title='Linked Lists Tutorial',
                defaults={
                    'description': 'Video tutorial on linked list implementation and operations.',
                    'resource_type': 'video',
                    'topic': linked_list_topic,
                    'video_url': 'https://www.youtube.com/watch?v=example',
                    'rating': 4.7,
                    'rating_count': 15,
                }
            )

        if arrays_topic:
            Resource.objects.get_or_create(
                title='Data Structures Question Paper 2023',
                defaults={
                    'description': 'Previous year question paper for data structures course.',
                    'resource_type': 'question_paper',
                    'topic': arrays_topic,
                    'is_important': True,
                    'video_url': 'https://example.com/paper.pdf',
                    'rating': 4.2,
                    'rating_count': 8,
                }
            )

        self.stdout.write(self.style.SUCCESS('✓ Sample resources created'))

        self.stdout.write(self.style.SUCCESS('\n✅ Database populated successfully!'))
        self.stdout.write('\nYou can now:')
        self.stdout.write('1. Visit http://127.0.0.1:8000/ to see the app')
        self.stdout.write('2. Login to admin panel to add more data')
        self.stdout.write('3. Test viewing and adding resources')
