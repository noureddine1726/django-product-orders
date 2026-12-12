from enum import auto
from django.utils import  timezone
from django.db import models

class Product(models.Model):
    id_prd= models.AutoField(primary_key=True)
    name= models.CharField(max_length=50)
    price= models.FloatField(max_length=10)
    created_id=models.DateTimeField(auto_now_add=True)
    cat=models.ForeignKey(category,on_delete=models.CASCADE SET_NULL)
    ings=models.ManyToManyField(ingredient,related_name='Prds')
     class Commande(models.Model): 
Description_cmd = models.CharField(max_length=50) 
Date_cmd = models.DateField(default=timezone.now) # Defaults to the current date 
Produit_cmd = models.ForeignKey(Product, on_delete=models.CASCADE) 
def __str__(self): 
return self.Description_cmd 