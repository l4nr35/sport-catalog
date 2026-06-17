from django import forms
from .models import Exercise
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Например: Отжимания'}),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Опишите технику выполнения...'}),
            'muscle_group': forms.Select(attrs={'class': 'form-select'}),
            'gif': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Название упражнения',
            'description': 'Описание и техника выполнения',
            'muscle_group': 'Группа мышц',
            'gif': 'GIF-изображение',
        }


# ========== ФОРМА РЕГИСТРАЦИИ ==========
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']