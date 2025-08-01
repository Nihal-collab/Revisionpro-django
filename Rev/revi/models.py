from django.db import models

class Movies(models.Model):
    director_id=models.ForeignKey("Director", on_delete=models.CASCADE,null=True, related_name="director")
    name=models.CharField(max_length=100)
    genre=models.CharField(max_length=100)
    rating=models.DecimalField(decimal_places=1,max_digits=2)
    language=models.CharField(max_length=100)
    re_date=models.DateField()
    


class Collection(models.Model):
    movie=models.OneToOneField(Movies,on_delete=models.SET_NULL,null=True)
    collection=models.DecimalField(decimal_places=2,max_digits=5)
    netcollection=models.DecimalField(decimal_places=2,max_digits=5)
    distributionshare=models.DecimalField(decimal_places=2,max_digits=5)
    budget=models.DecimalField(decimal_places=2,max_digits=5)
    profit=models.DecimalField(decimal_places=2,max_digits=5)

    
class Director(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
