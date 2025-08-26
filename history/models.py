from django.db import models
from django.contrib.auth.models import User

class History(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="histories")
    method = models.CharField(max_length=10)  # e.g., "POST"
    # Use app-label string to avoid import cycles
    tweet = models.ForeignKey('tweet.Tweet', on_delete=models.CASCADE, related_name="histories")
    date = models.DateTimeField(auto_now_add=True)  # when the history entry was created
    summary = models.TextField()

    def __str__(self):
        return f"{self.user.username} - {self.method} - {self.date:%Y-%m-%d %H:%M:%S}"
