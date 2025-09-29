from django.db import models
from Authentication.models import CustomUser   # adjust app name to where CustomUser is defined

class Notification(models.Model):
    user = models.ForeignKey(
        CustomUser,                 
        on_delete=models.CASCADE,
        related_name="notifications"
    )
    title = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} -> {self.user.email}"