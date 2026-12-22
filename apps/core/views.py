from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import UserProfile, Event, SuccessStory, Coach, Infrastructure, JobNotification
from .forms import RegistrationForm, EventForm, SuccessStoryForm, CoachForm, InfrastructureForm, JobNotificationForm, ContactDetailsForm


# ==================== Health Check ====================

def health_check(request):
    """Health check endpoint returning JSON status"""
    return JsonResponse({"status": "ok"})


# ==================== Public Pages ====================

def home(request):
    """Home page with hero section and overview"""
    events = Event.objects.filter(status='ongoing')[:3]
    success_stories = SuccessStory.objects.all()[:3]
    coach = Coach.objects.first()
    job_notifications = JobNotification.objects.all()[:5]
    
    context = {
        'events': events,
        'success_stories': success_stories,
        'coach': coach,
        'job_notifications': job_notifications,
    }
    return render(request, 'home.html', context)


def about(request):
    """About page with institute information"""
    coach = Coach.objects.first()
    context = {
        'coach': coach,
    }
    return render(request, 'about.html', context)


def events(request):
    """Events page listing all events"""
    events = Event.objects.all()
    ongoing_events = events.filter(status='ongoing')
    completed_events = events.filter(status='completed')
    upcoming_events = events.filter(status='upcoming')
    
    context = {
        'ongoing_events': ongoing_events,
        'completed_events': completed_events,
        'upcoming_events': upcoming_events,
    }
    return render(request, 'events.html', context)


def infrastructure(request):
    """Infrastructure page listing all infrastructure items"""
    infrastructure = Infrastructure.objects.all()
    
    context = {
        'infrastructure': infrastructure,
    }
    return render(request, 'infrastructure.html', context)


def job_notifications(request):
    """Job notifications page listing all job notifications"""
    job_notifications = JobNotification.objects.all()
    
    context = {
        'job_notifications': job_notifications,
    }
    return render(request, 'job_notifications.html', context)


def success_stories(request):
    """Success stories page grouped by batch"""
    stories = SuccessStory.objects.all()
    
    # Group stories by batch
    grouped_stories = {}
    for story in stories:
        batch = story.batch if story.batch else 'Unknown'
        if batch not in grouped_stories:
            grouped_stories[batch] = []
        grouped_stories[batch].append(story)
    
    # Create a list of tuples (batch, stories) sorted by batch in descending order
    batch_groups = []
    for batch in sorted(grouped_stories.keys(), reverse=True):
        batch_groups.append((batch, grouped_stories[batch]))
    
    context = {
        'batch_groups': batch_groups,
    }
    return render(request, 'success_stories.html', context)


def contact(request):
    """Contact page"""
    coach = Coach.objects.first()
    context = {
        'coach': coach,
    }
    return render(request, 'contact.html', context)


# ==================== Authentication Views ====================

def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_superuser:
                login(request, user)
                return redirect('admin_dashboard')
            else:
                login(request, user)
                return redirect('user_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')


def user_logout(request):
    """User logout view (POST-only for CSRF safety in Django 5)"""
    if request.method != 'POST':
        return redirect('home')
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


# ==================== Admin Dashboard Views ====================

@login_required
def admin_dashboard(request):
    """Admin dashboard with statistics and management"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    total_users = User.objects.filter(is_superuser=False).count()
    total_events = Event.objects.count()
    total_stories = SuccessStory.objects.count()
    total_infrastructure = Infrastructure.objects.count()
    total_jobs = JobNotification.objects.count()
    coach = Coach.objects.first()
    users = User.objects.filter(is_superuser=False)
    events = Event.objects.all()
    stories = SuccessStory.objects.all()
    infrastructure = Infrastructure.objects.all()
    job_notifications = JobNotification.objects.all()
    
    # Motivational quotes
    quotes = [
        "The only way to do great work is to love what you do.",
        "Success is not final, failure is not fatal: it is the courage to continue that counts.",
        "Believe you can and you're halfway there.",
        "The future belongs to those who believe in the beauty of their dreams.",
        "Education is the most powerful weapon which you can use to change the world.",
    ]
    
    context = {
        'total_users': total_users,
        'total_events': total_events,
        'total_stories': total_stories,
        'total_infrastructure': total_infrastructure,
        'total_jobs': total_jobs,
        'coach': coach,
        'users': users,
        'events': events,
        'stories': stories,
        'infrastructure': infrastructure,
        'job_notifications': job_notifications,
        'quote': quotes[hash(request.user.username) % len(quotes)],
    }
    return render(request, 'admin_dashboard.html', context)


@login_required
@require_POST
def delete_user(request, user_id):
    """Delete a user account (superuser only, POST-only AJAX endpoint)"""
    if not request.user.is_superuser:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)

    target_user = get_object_or_404(User, id=user_id)
    if target_user.is_superuser or target_user == request.user:
        return JsonResponse(
            {'success': False, 'error': 'Cannot delete a superuser or your own account'},
            status=400
        )

    target_user.delete()
    return JsonResponse({'success': True, 'message': 'User deleted successfully'})


@login_required
def add_event(request):
    """Add a new event (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event added successfully!')
            return redirect('admin_dashboard')
    else:
        form = EventForm()
    
    return render(request, 'event_form.html', {'form': form, 'action': 'Add'})


@login_required
def edit_event(request, event_id):
    """Edit an existing event (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    event = get_object_or_404(Event, id=event_id)
    
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully!')
            return redirect('admin_dashboard')
    else:
        form = EventForm(instance=event)
    
    return render(request, 'event_form.html', {'form': form, 'action': 'Edit'})


@login_required
@require_POST
def delete_event(request, event_id):
    """Delete an event (superuser only, POST-only AJAX endpoint)"""
    if not request.user.is_superuser:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)

    event = get_object_or_404(Event, id=event_id)
    event.delete()
    return JsonResponse({'success': True, 'message': 'Event deleted successfully'})


@login_required
def add_story(request):
    """Add a new success story (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = SuccessStoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Success story added successfully!')
            return redirect('admin_dashboard')
    else:
        form = SuccessStoryForm()
    
    return render(request, 'story_form.html', {'form': form, 'action': 'Add'})


@login_required
def edit_story(request, story_id):
    """Edit an existing success story (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    story = get_object_or_404(SuccessStory, id=story_id)
    
    if request.method == 'POST':
        form = SuccessStoryForm(request.POST, request.FILES, instance=story)
        if form.is_valid():
            form.save()
            messages.success(request, 'Success story updated successfully!')
            return redirect('admin_dashboard')
    else:
        form = SuccessStoryForm(instance=story)
    
    return render(request, 'story_form.html', {'form': form, 'action': 'Edit'})


@login_required
@require_POST
def delete_story(request, story_id):
    """Delete a success story (superuser only, POST-only AJAX endpoint)"""
    if not request.user.is_superuser:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)

    story = get_object_or_404(SuccessStory, id=story_id)
    story.delete()
    return JsonResponse({'success': True, 'message': 'Success story deleted successfully'})


@login_required
def manage_coach(request):
    """Manage coach information (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    coach = Coach.objects.first()
    
    if request.method == 'POST':
        if coach:
            form = CoachForm(request.POST, request.FILES, instance=coach)
        else:
            form = CoachForm(request.POST, request.FILES)
        
        if form.is_valid():
            form.save()
            messages.success(request, 'Coach information updated successfully!')
            return redirect('admin_dashboard')
    else:
        if coach:
            form = CoachForm(instance=coach)
        else:
            form = CoachForm()
    
    return render(request, 'coach_form.html', {'form': form, 'coach': coach})


@login_required
def edit_contact_details(request):
    """Edit contact details only (superuser only; requires an existing Coach)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')

    coach = Coach.objects.first()
    if coach is None:
        messages.warning(
            request,
            'No coach profile found. Please create the Coach profile first '
            'before editing contact details.'
        )
        return redirect('manage_coach')

    if request.method == 'POST':
        form = ContactDetailsForm(request.POST, instance=coach)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contact details updated successfully!')
            return redirect('admin_dashboard')
    else:
        form = ContactDetailsForm(instance=coach)

    return render(request, 'contact_details_form.html', {'form': form, 'coach': coach})


@login_required
def add_infrastructure(request):
    """Add a new infrastructure item (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = InfrastructureForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Infrastructure item added successfully!')
            return redirect('admin_dashboard')
    else:
        form = InfrastructureForm()
    
    return render(request, 'infrastructure_form.html', {'form': form, 'action': 'Add'})


@login_required
def edit_infrastructure(request, infrastructure_id):
    """Edit an existing infrastructure item (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    infrastructure = get_object_or_404(Infrastructure, id=infrastructure_id)
    
    if request.method == 'POST':
        form = InfrastructureForm(request.POST, request.FILES, instance=infrastructure)
        if form.is_valid():
            form.save()
            messages.success(request, 'Infrastructure item updated successfully!')
            return redirect('admin_dashboard')
    else:
        form = InfrastructureForm(instance=infrastructure)
    
    return render(request, 'infrastructure_form.html', {'form': form, 'action': 'Edit', 'infrastructure': infrastructure})


@login_required
@require_POST
def delete_infrastructure(request, infrastructure_id):
    """Delete an infrastructure item (superuser only, POST-only AJAX endpoint)"""
    if not request.user.is_superuser:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)

    infrastructure = get_object_or_404(Infrastructure, id=infrastructure_id)
    infrastructure.delete()
    return JsonResponse({'success': True, 'message': 'Infrastructure item deleted successfully'})


@login_required
def add_job_notification(request):
    """Add a new job notification (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = JobNotificationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job notification added successfully!')
            return redirect('admin_dashboard')
    else:
        form = JobNotificationForm()
    
    return render(request, 'job_notification_form.html', {'form': form, 'action': 'Add'})


@login_required
def edit_job_notification(request, job_id):
    """Edit an existing job notification (admin only)"""
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    job = get_object_or_404(JobNotification, id=job_id)
    
    if request.method == 'POST':
        form = JobNotificationForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job notification updated successfully!')
            return redirect('admin_dashboard')
    else:
        form = JobNotificationForm(instance=job)
    
    return render(request, 'job_notification_form.html', {'form': form, 'action': 'Edit', 'job': job})


@login_required
@require_POST
def delete_job_notification(request, job_id):
    """Delete a job notification (superuser only, POST-only AJAX endpoint)"""
    if not request.user.is_superuser:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)

    job = get_object_or_404(JobNotification, id=job_id)
    job.delete()
    return JsonResponse({'success': True, 'message': 'Job notification deleted successfully'})


# ==================== User Dashboard Views ====================

@login_required
def user_dashboard(request):
    """User dashboard for logged-in students"""
    if request.user.is_superuser:
        return redirect('admin_dashboard')
    
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = None
    
    coach = Coach.objects.first()
    ongoing_events = Event.objects.filter(status='ongoing')
    completed_events = Event.objects.filter(status='completed')
    stories = SuccessStory.objects.all()
    
    context = {
        'profile': profile,
        'coach': coach,
        'ongoing_events': ongoing_events,
        'completed_events': completed_events,
        'stories': stories,
    }
    return render(request, 'user_dashboard.html', context)
