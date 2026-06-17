from rest_framework import serializers
from .models import Exercise


class ExerciseSerializer(serializers.ModelSerializer):
    muscle_group_display = serializers.CharField(source='get_muscle_group_display', read_only=True)
    gif_url = serializers.SerializerMethodField()

    class Meta:
        model = Exercise
        fields = ['id', 'title', 'description', 'muscle_group', 'muscle_group_display', 'gif_url']

    def get_gif_url(self, obj):
        if obj.gif:
            return obj.gif.url
        return None