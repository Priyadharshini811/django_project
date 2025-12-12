from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    img_url = models.ImageField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.title

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
#aboutus
class AboutUs(models.Model):
    content = models.TextField()