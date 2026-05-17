from django.db import models
from django.core.validators import FileExtensionValidator


# Create your models here.

class Student(models.Model):
    full_name = models.CharField(max_length=255)
    birth_year = models.PositiveSmallIntegerField(null=True,blank=True)
    photo = models.ImageField(upload_to='students/',null=True,blank=True)

    def __str__(self):
        return self.full_name

class Course(models.Model):
    name = models.CharField(max_length=255)
    poster = models.ImageField(upload_to='course/images', null=True, blank=True)
    video = models.FileField(upload_to='course/videos', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'mov', 'avi'],
                                                                message='Faqat mp4, mov, avi formatlariga ruxsat berilgan')])
    description = models.TextField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    published_year = models.PositiveSmallIntegerField(null=True, blank=True,)
    students = models.ManyToManyField(Student)



