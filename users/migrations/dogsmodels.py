from django.db import models


class Breed(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Dog(models.Model):
    name = models.CharField(max_length=100)
    breed = models.ForeignKey(Breed, on_delete=models.CASCADE)
    age = models.IntegerField()
    image = models.ImageField(upload_to='dog_images/')

    def __str__(self):
        return f"{self.name}, {self.breed}"