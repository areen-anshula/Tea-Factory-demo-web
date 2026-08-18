from django.db.models import Model
from django.db import models

# Create your models here.
class NavItems(models.Model) :
    name = models.CharField(max_length=200)
    link = models.URLField(max_length=200)    
    order = models.IntegerField(default=0)
    parent = models.ForeignKey('self', null=True, blank=True, related_name='children', on_delete=models.CASCADE)

    class Meta:
        ordering = ['order']
    
    def __str__(self) : 
        return self.name
