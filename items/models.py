from django.db import models
from django.contrib.auth.models import User

class LostItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='items/')
    date_posted = models.DateTimeField(auto_now_add=True)
    is_claimed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Claim(models.Model):
    item = models.ForeignKey(LostItem, on_delete=models.CASCADE)
    claimant = models.ForeignKey(User, on_delete=models.CASCADE)
    date_claimed = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.claimant.username} claimed {self.item.title}"