from django.db import models 

class Teacher(models.Model):
  name = models.CharField(max_length=100)
  email_id = models.EmailField(max_length=100)
  city = models.CharField(max_length=100)
  contact_no = models.IntegerField()

  def __str__(self):
    return self.name

