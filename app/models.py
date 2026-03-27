from django.db import models

# Create your models here.
class Country(models.Model):
    Country_id=models.IntegerField(primary_key=True)
    Country_name=models.CharField()
    Country_currency=models.IntegerField()
    def __str__(self):
        return str(self.Country_id)
 
class Capital(models.Model):
    Country_id=models.OneToOneField(Country,on_delete=models.CASCADE)
    capital_id=models.IntegerField(primary_key=True)
    capital_name=models.CharField(unique=True)
    