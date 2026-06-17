from django.urls import path
from . import views
from .views import custom_logout

urlpatterns = [
    path('logout/', custom_logout, name='logout'),
    path('', views.ExerciseListView.as_view(), name='exercise-list'),
    path('exercise/<int:pk>/', views.ExerciseDetailView.as_view(), name='exercise-detail'),
    path('edit/', views.edit_exercises, name='edit-exercises'),
    path('add/', views.add_exercise, name='add-exercise'),
    path('edit/<int:id>/', views.edit_exercise, name='edit-exercise'),
    path('delete/<int:id>/', views.delete_exercise, name='delete-exercise'),
    path('register/', views.register, name='register'),
    path('api/exercises/', views.ExerciseAPIList.as_view(), name='api-exercise-list'),
    path('api/exercises/<int:pk>/', views.ExerciseAPIDetail.as_view(), name='api-exercise-detail'),
]