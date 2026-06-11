from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from .models import *


class RegisterForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}))
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'}))

    class Meta:
        model = CustomUserModel
        fields = ['username', 'email', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))
    
    class Meta:
        model = CustomUserModel
        fields = ['username','password1']


class ParticipantForm(forms.ModelForm):
    class Meta:
        model = ParticipantModel
        exclude = ['user']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'student_class': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Class'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'institution': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Institution'}),
        }


class QuizForm(forms.ModelForm):
    class Meta:
        model = QuizModel
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Quiz Title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Description', 'rows': 4}),
        }


class QuestionForm(forms.ModelForm):
    class Meta:
        model = QuestionModel
        fields = ['quiz', 'question']
        widgets = {
            'quiz': forms.Select(attrs={'class': 'form-control'}),
            'question': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter Question', 'rows': 3}),
        }


class OptionForm(forms.ModelForm):
    class Meta:
        model = OptionModel
        fields = ['question', 'option', 'is_correct']
        widgets = {
            'question': forms.Select(attrs={'class': 'form-control'}),
            'option': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Option Text'}),
            'is_correct': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }