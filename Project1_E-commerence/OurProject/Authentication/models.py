from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


# Create your models here.
class CustomUser(models.Model):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    password = models.CharField(max_length=128)
    phone = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=50, default='user')  # Example roles: user, admin -> default is 'user'
    photo = models.ImageField(upload_to='user_photos/')
    date_joined = models.DateTimeField(auto_now_add=True)
    # make userName field both first_name and last_name and id
    userName = models.CharField(max_length=100, unique=True)


    def __str__(self):
        return self.email

@receiver(post_save, sender=CustomUser)
def set_username(sender, instance, created, **kwargs):
    if created:  # only when a new user is created
        instance.userName = f"{instance.first_name}{instance.last_name}{instance.id}"
        instance.save()