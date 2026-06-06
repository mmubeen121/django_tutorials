from django.db import models

# Create your models here.


class Contact(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    email = models.EmailField(max_length=100, null=False, unique=True)
    phone_number = models.CharField(max_length=20, null=False, unique=True)

    def __str__(self):
        return self.name
