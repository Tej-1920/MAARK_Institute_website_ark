from django.urls import path
from . import views

urlpatterns = [
    # Health Check
    path('health/', views.health_check, name='health_check'),

    # Public Pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('events/', views.events, name='events'),
    path('success-stories/', views.success_stories, name='success_stories'),
    path('infrastructure/', views.infrastructure, name='infrastructure'),
    path('job-notifications/', views.job_notifications, name='job_notifications'),
    path('contact/', views.contact, name='contact'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Admin Dashboard
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('dashboard/add-event/', views.add_event, name='add_event'),
    path('dashboard/edit-event/<int:event_id>/', views.edit_event, name='edit_event'),
    path('dashboard/delete-event/<int:event_id>/', views.delete_event, name='delete_event'),
    path('dashboard/add-story/', views.add_story, name='add_story'),
    path('dashboard/edit-story/<int:story_id>/', views.edit_story, name='edit_story'),
    path('dashboard/delete-story/<int:story_id>/', views.delete_story, name='delete_story'),
    path('dashboard/manage-coach/', views.manage_coach, name='manage_coach'),
    path('dashboard/edit-contact-details/', views.edit_contact_details, name='edit_contact_details'),
    path('dashboard/add-infrastructure/', views.add_infrastructure, name='add_infrastructure'),
    path('dashboard/edit-infrastructure/<int:infrastructure_id>/', views.edit_infrastructure, name='edit_infrastructure'),
    path('dashboard/delete-infrastructure/<int:infrastructure_id>/', views.delete_infrastructure, name='delete_infrastructure'),
    path('dashboard/add-job/', views.add_job_notification, name='add_job_notification'),
    path('dashboard/edit-job/<int:job_id>/', views.edit_job_notification, name='edit_job_notification'),
    path('dashboard/delete-job/<int:job_id>/', views.delete_job_notification, name='delete_job_notification'),
    
    # User Dashboard
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
]
