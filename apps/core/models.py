from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class UserProfile(models.Model):
    """Extended user profile with additional fields"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.full_name


class Coach(models.Model):
    """Coach information model"""
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to='coach_images/', blank=True, null=True)
    vision = models.TextField(help_text="Institute vision statement")
    mission = models.TextField(help_text="Institute mission statement")
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    facebook = models.URLField(blank=True, help_text="Facebook page URL")
    twitter = models.URLField(blank=True, help_text="Twitter profile URL")
    instagram = models.URLField(blank=True, help_text="Instagram profile URL")
    linkedin = models.URLField(blank=True, help_text="LinkedIn profile URL")
    office_hours_mon_fri = models.CharField(max_length=50, default="6:00 AM - 8:00 PM", help_text="Monday - Friday office hours")
    office_hours_saturday = models.CharField(max_length=50, default="6:00 AM - 4:00 PM", help_text="Saturday office hours")
    office_hours_sunday = models.CharField(max_length=50, default="Closed", help_text="Sunday office hours")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Coach"
        verbose_name_plural = "Coach"


class Event(models.Model):
    """Event model for institute events"""
    STATUS_CHOICES = [
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('upcoming', 'Upcoming'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='event_images/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-date']


class SuccessStory(models.Model):
    """Success story model for student achievements"""
    student_name = models.CharField(max_length=100)
    achievement = models.CharField(max_length=200, help_text="Job details or achievement")
    description = models.TextField(help_text="Student's success journey")
    batch = models.CharField(max_length=20, help_text="Batch year (e.g., 2023)")
    image = models.ImageField(upload_to='success_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.student_name} - {self.achievement}"
    
    class Meta:
        ordering = ['-created_at']


class Infrastructure(models.Model):
    """Infrastructure model for institute facilities"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='infrastructure_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['id']


class JobNotification(models.Model):
    """Job notification model for recent job openings"""
    role = models.CharField(max_length=200)
    registration_link = models.URLField()
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.role
    
    class Meta:
        ordering = ['-created_at']
