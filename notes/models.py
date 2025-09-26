from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
from taggit.managers import TaggableManager

class Note(models.Model):
  title = models.CharField(max_length=100)
  content = RichTextField()
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  tags = TaggableManager()
  author = models.ForeignKey(User, on_delete=models.CASCADE)
  
  def __str__(self):
    return self.title
