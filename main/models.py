from os import link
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
class Banner(models.Model) :
    title = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='banner_images/')
    link = models.URLField(max_length=200)
    
    def __str__(self) : 
        return self.title

class Youtube_video(models.Model):
    link = models.URLField(max_length=200)

    def __str__(self) : 
        return self.link

class Reception_info(models.Model):
    title = models.TextField()
    theme = models.TextField()
    description = models.TextField()
    link = models.URLField(max_length=200)

    def __str__(self) : 
        return self.title       

class CompanyInfo(models.Model):
    address = models.TextField()
    email_1 = models.EmailField(max_length=200, blank=True, null=True)
    email_2 = models.EmailField(max_length=200, blank=True, null=True)
    phone_1 = models.CharField(max_length=20, blank=True, null=True)
    phone_2 = models.CharField(max_length=20, blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Company Information"

    def __str__(self):
        return "Company Information"

class SocialMediaLink(models.Model):
    PLATFORM_CHOICES = [
        ('whatsapp', 'WhatsApp'),
        ('instagram', 'Instagram'),
        ('facebook', 'Facebook'),
        ('twitter', 'Twitter'),
    ]
    platform = models.CharField(max_length=50, choices=PLATFORM_CHOICES)
    link = models.URLField(max_length=200)

    def __str__(self):
        return self.get_platform_display()

class FooterCategory(models.Model):
    name = models.CharField(max_length=100)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name_plural = "Footer Categories"

    def __str__(self):
        return self.name

class FooterLink(models.Model):
    category = models.ForeignKey(FooterCategory, on_delete=models.CASCADE, related_name='links')
    name = models.CharField(max_length=100)
    link = models.URLField(max_length=200, blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} ({self.category.name})"

class ExpirienceSection(models.Model):
    title = models.TextField()
    description = models.TextField()

    def __str__(self) : 
        return self.title   

class ExpirienceSectionSub(models.Model):
    theme = models.TextField()
    title = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='expirience_images/')
    link_text = models.CharField(max_length=200)
    link = models.URLField(max_length=200)

    def __str__(self) : 
        return self.title             


class Range_Text(models.Model):
    theme = models.TextField()
    title = models.TextField()
    description = models.TextField()

    def __str__(self) : 
        return self.title    

class Range_Cards(models.Model):
    title = models.TextField()
    image = models.ImageField(upload_to='range_images/')
    link_text = models.CharField(max_length=200)
    link = models.URLField(max_length=200)

    def __str__(self) : 
        return self.title             

class TeaTrace(models.Model):
    batch_code = models.CharField(max_length=100, unique=True, help_text="Batch code or Barcode for the tea pack")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Trace Code: {self.batch_code}"

class Kindness_Card(models.Model):
    theme = models.TextField()
    title = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='kindness_images/')
    link_text = models.CharField(max_length=200)
    link = models.URLField(max_length=200)

    def __str__(self) : 
        return self.title             

