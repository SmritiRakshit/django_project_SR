from django.db import models

# Create your models here.
class UserProfile(models.Model):
    fname = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    username = models.CharField(max_length=100)
    passward = models.CharField(max_length=100)
    name = models.CharField(max_length=100)

    def _str_(self):
        return self.fname

class profile_create(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/')
    cv = models.FileField(upload_to='cv')

    def _str_(self):
        return self.name
    
class productmodel(models.Model):
    pname = models.CharField(max_length=100)
    pbrand = models.CharField(max_length=100)
    pprice = models.DecimalField(max_digits=10, decimal_places=2)
    
    def _str_(self):
        return self.pname
    