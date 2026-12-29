from rest_framework import serializers

from .models import Film

class FilmSerializer(serializers.ModelSerializer):
    class Meta:
        model = Film
        # fields = ['id', 'title', 'rating', 'release_year', 'updated']
        # fields = '__all__'
        fields = 'id title rating is_hit'.split()
        # exclude = ('text', 'rating')

class FilmSerializerDetail(serializers.ModelSerializer):
    class Meta:
        model = Film
        fields = '__all__'