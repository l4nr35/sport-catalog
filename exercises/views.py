from django.views.generic import ListView, DetailView
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect, HttpResponseNotFound
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator
from django.urls import reverse
from django.contrib.auth import login
from django.contrib.auth import logout  # 👈 ДОБАВЛЯЕМ logout
from rest_framework import generics

from .models import Exercise
from .forms import ExerciseForm, RegisterForm
from .serializers import ExerciseSerializer


# ==================== ПУБЛИЧНАЯ ЧАСТЬ ====================

class ExerciseListView(ListView):
    model = Exercise
    template_name = 'exercises/exercise_list.html'
    context_object_name = 'exercises'
    paginate_by = 9

    def get_queryset(self):
        queryset = super().get_queryset()
        muscle = self.request.GET.get('muscle')
        if muscle:
            queryset = queryset.filter(muscle_group=muscle)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_muscle'] = self.request.GET.get('muscle', '')
        return context


class ExerciseDetailView(DetailView):
    model = Exercise
    template_name = 'exercises/exercise_detail.html'
    context_object_name = 'exercise'


# ==================== CRUD ДЛЯ АДМИНИСТРАТОРА ====================

@staff_member_required
def edit_exercises(request):
    exercises = Exercise.objects.all()
    return render(request, 'exercises/edit_exercises.html', {'exercises': exercises})


@staff_member_required
def add_exercise(request):
    if request.method == 'POST':
        form = ExerciseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('edit-exercises')
    else:
        form = ExerciseForm()
    return render(request, 'exercises/exercise_form.html', {'form': form, 'title': 'Добавить упражнение'})


@staff_member_required
def edit_exercise(request, id):
    exercise = get_object_or_404(Exercise, id=id)
    if request.method == 'POST':
        form = ExerciseForm(request.POST, request.FILES, instance=exercise)
        if form.is_valid():
            form.save()
            return redirect('edit-exercises')
    else:
        form = ExerciseForm(instance=exercise)
    return render(request, 'exercises/exercise_form.html', {'form': form, 'title': 'Редактировать упражнение'})


@staff_member_required
def delete_exercise(request, id):
    try:
        exercise = Exercise.objects.get(id=id)
        exercise.delete()
        return HttpResponseRedirect('/edit/')
    except Exercise.DoesNotExist:
        return HttpResponseNotFound("<h2>Упражнение не найдено</h2>")


# ==================== РЕГИСТРАЦИЯ ====================

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('exercise-list')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


# ==================== ВЫХОД (ДОБАВЛЕНО) ====================

def custom_logout(request):
    logout(request)
    return render(request, 'registration/logged_out.html')   # ✅ ПОКАЗЫВАЕМ СТРАНИЦУ НАПРЯМУЮ

# ==================== API ====================

class ExerciseAPIList(generics.ListAPIView):
    queryset = Exercise.objects.all()
    serializer_class = ExerciseSerializer


class ExerciseAPIDetail(generics.RetrieveAPIView):
    queryset = Exercise.objects.all()
    serializer_class = ExerciseSerializer