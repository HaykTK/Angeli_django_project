from django.db import models

# Create your models here.
class Robot(models.Model):
    name = models.CharField(max_length=100)
    program = models.CharField(max_length=100)
    proccessor = models.CharField(max_length=100)
    material = models.CharField(max_length=100)

    def __str__(self):
        return self.name