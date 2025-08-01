from rest_framework import serializers
from .models import *

class Director_Ser(serializers.ModelSerializer):
    class Meta:
        model=Director
        fields="__all__"


class MovieSerializers(serializers.ModelSerializer):
    director_ids = serializers.PrimaryKeyRelatedField(  # For POST/PUT
        queryset=Director.objects.all(),
        source='director_id',  # This tells Django to save to the `director` field
        write_only=True
    )
    director = Director_Ser(source="director_id",read_only=True)
    class Meta:
        model=Movies
        fields = ["director", "director_ids", "name", "genre", "rating", "language", "re_date"]


    




class Collection_Ser(serializers.ModelSerializer):
    movie=MovieSerializers()
    class Meta:
        model=Collection
        fields=["movie","collection","netcollection","distributionshare","budget","profit"]


    def create(self, validated_data):
        print(validated_data)
        movie_data = validated_data.pop('movie')
        print(validated_data)
        movie_instance, movieCreated = Movies.objects.get_or_create(**movie_data)
        if movieCreated:
            collection_instance = Collection.objects.create(movie=movie_instance, **validated_data)
        return collection_instance
    

