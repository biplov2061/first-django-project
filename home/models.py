from django.db import models

# Create your models here.



#make migration means changes and store in a file

class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.CharField(max_length=122)
    phone = models.CharField(max_length=10)
    date = models.DateField()

    def __str__(self):
        return self.name
