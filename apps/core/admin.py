from django.contrib import admin
from .models import UserProfile, Coach, Event, SuccessStory, Infrastructure, JobNotification


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'user', 'phone_number', 'created_at']
    search_fields = ['full_name', 'user__username']
    list_filter = ['created_at']


@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ['name', 'designation', 'email', 'phone', 'created_at']
    search_fields = ['name', 'designation']
    list_filter = ['created_at']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'status', 'created_at']
    search_fields = ['title', 'description']
    list_filter = ['status', 'date', 'created_at']
    date_hierarchy = 'date'


@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'achievement', 'created_at']
    search_fields = ['student_name', 'achievement']
    list_filter = ['created_at']


@admin.register(Infrastructure)
class InfrastructureAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'updated_at']
    search_fields = ['title', 'description']
    list_filter = ['created_at']
    date_hierarchy = 'created_at'


@admin.register(JobNotification)
class JobNotificationAdmin(admin.ModelAdmin):
    list_display = ['role', 'start_date', 'end_date', 'created_at']
    search_fields = ['role', 'registration_link']
    list_filter = ['start_date', 'end_date', 'created_at']
