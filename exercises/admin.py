from django.contrib import admin
from .models import Exercise


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ('title', 'muscle_group', 'show_gif_preview')
    list_filter = ('muscle_group',)
    search_fields = ('title', 'description')

    def show_gif_preview(self, obj):
        if obj.gif:
            return f'<img src="{obj.gif.url}" width="50" height="50" />'
        return "Нет GIF"

    show_gif_preview.allow_tags = True
    show_gif_preview.short_description = 'Превью'