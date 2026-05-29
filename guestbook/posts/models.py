from django.db import models



class Post(models.Model):
    writer = models.CharField(max_length=20)
    title = models.CharField(max_length=100)
    content = models.TextField()
    password = models.CharField(max_length=128)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title