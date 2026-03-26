from django.db import models

# Create your models here.

class Destination(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    description = models.TextField()
    rating = models.CharField(max_length=50, null=True, blank=True)
    type = models.CharField(max_length=50, null=True, blank=True)
    image = models.ImageField(upload_to='activity_images/', null=True, blank=True)
    deleted=models.BooleanField(default=False)
    def __str__(self):
        return self.name


class Activity(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='activity_images/', null=True, blank=True)
    price=models.IntegerField()
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='activities',
        null=True,
        blank=True
    )
    deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.name
