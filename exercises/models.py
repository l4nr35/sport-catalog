from django.db import models
from django.urls import reverse


class Exercise(models.Model):
    MUSCLE_GROUP_CHOICES = [
        ('chest', 'Грудные'),
        ('back', 'Спина'),
        ('legs', 'Ноги'),
        ('shoulders', 'Плечи'),
        ('arms', 'Руки'),
        ('abs', 'Пресс'),
    ]

    title = models.CharField(
        max_length=200,
        verbose_name="Название упражнения",
        help_text="Введите название упражнения"
    )
    description = models.TextField(
        verbose_name="Описание",
        help_text="Опишите технику выполнения"
    )
    muscle_group = models.CharField(
        max_length=20,
        choices=MUSCLE_GROUP_CHOICES,
        verbose_name="Группа мышц"
    )
    gif = models.ImageField(
        upload_to='exercise_gifs/',
        verbose_name="GIF-изображение",
        help_text="Загрузите GIF (или другое изображение)",
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('exercise-detail', args=[str(self.id)])

    class Meta:
        verbose_name = "Упражнение"
        verbose_name_plural = "Упражнения"
        ordering = ['title']