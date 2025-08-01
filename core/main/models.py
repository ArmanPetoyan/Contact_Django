from django.db import models

# Create your models here.
class Contact(models.Model):

    name = models.CharField('Contact Name', max_length=60)
    phone = models.TextField('Contact Phone')
    email = models.EmailField('Contact Email')
    subject = models.TextField('Contact Subject')

    def __str__(self):
        return self.name