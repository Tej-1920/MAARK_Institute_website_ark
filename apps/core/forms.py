import os

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import UserProfile, Event, SuccessStory, Coach, Infrastructure, JobNotification

MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB
ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}


def validate_image_field(file_field, form):
    """Enforce max size (5 MB) and allowed extensions on an ImageField upload."""
    uploaded = form.cleaned_data.get(file_field)
    if uploaded:
        name, ext = os.path.splitext(uploaded.name.lower())
        if ext not in ALLOWED_IMAGE_EXTENSIONS:
            raise ValidationError(
                'Only .jpg, .jpeg, .png and .webp image files are allowed.'
            )
        size = len(uploaded.read())
        uploaded.seek(0)
        if size > MAX_IMAGE_SIZE:
            raise ValidationError(
                'The image must be no larger than 5 MB.'
            )


class RegistrationForm(UserCreationForm):
    """User registration form with additional fields"""
    full_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15, required=False)
    
    class Meta:
        model = User
        fields = ['username', 'full_name', 'email', 'phone_number', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            # Create user profile
            UserProfile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                phone_number=self.cleaned_data['phone_number']
            )
        return user


class EventForm(forms.ModelForm):
    """Form for creating and editing events"""
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'image', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_image(self):
        validate_image_field('image', self)
        return self.cleaned_data.get('image')


class SuccessStoryForm(forms.ModelForm):
    """Form for creating and editing success stories"""
    class Meta:
        model = SuccessStory
        fields = ['student_name', 'achievement', 'description', 'batch', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_image(self):
        validate_image_field('image', self)
        return self.cleaned_data.get('image')


class CoachForm(forms.ModelForm):
    """Form for creating and editing coach information"""
    class Meta:
        model = Coach
        fields = ['name', 'designation', 'bio', 'image', 'vision', 'mission']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'vision': forms.Textarea(attrs={'rows': 3}),
            'mission': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_image(self):
        validate_image_field('image', self)
        return self.cleaned_data.get('image')


class ContactDetailsForm(forms.ModelForm):
    """Form for editing contact details only"""
    class Meta:
        model = Coach
        fields = ['email', 'phone', 'address', 'facebook', 'twitter', 'instagram', 'linkedin', 
                  'office_hours_mon_fri', 'office_hours_saturday', 'office_hours_sunday']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }


class InfrastructureForm(forms.ModelForm):
    """Form for creating and editing infrastructure items"""
    class Meta:
        model = Infrastructure
        fields = ['title', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_image(self):
        validate_image_field('image', self)
        return self.cleaned_data.get('image')


class JobNotificationForm(forms.ModelForm):
    """Form for creating and editing job notifications"""
    class Meta:
        model = JobNotification
        fields = ['role', 'registration_link', 'start_date', 'end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }
