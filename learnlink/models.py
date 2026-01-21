from django.db import models
from django.contrib.auth.models import User


class Subject(models.Model):
    """Model for storing subject information"""
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    # store semester as an integer (1..8). Not unique so multiple subjects can belong to same semester.
    semester = models.IntegerField()
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"Semester - {self.semester} - {self.code} - {self.name}"


class Topic(models.Model):
    """Model for storing topic information"""
    name = models.CharField(max_length=200)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='topics')
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Resource(models.Model):
    """Model for storing learning resources"""
    RESOURCE_TYPES = [
        ('notes', 'Notes'),
        ('video', 'Video'),
        ('question_paper', 'Question Paper'),
        ('slides', 'Slides'),
        ('book', 'Book'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    
    # Either file upload or video URL
    file = models.FileField(upload_to='resources/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    
    # Relationships
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='resources')
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Metadata
    is_important = models.BooleanField(default=False)
    upload_date = models.DateTimeField(auto_now_add=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    rating_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-upload_date']
    
    def __str__(self):
        return self.title
    
    def get_resource_link(self):
        """Returns the appropriate link for the resource"""
        if self.file:
            return self.file.url
        elif self.video_url:
            return self.video_url
        return None
