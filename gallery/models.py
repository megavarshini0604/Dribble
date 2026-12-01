from django.db import models


class Shot(models.Model):
    title = models.CharField(max_length=120)
    designer = models.CharField(max_length=80)
    category = models.CharField(max_length=60, default="Discover")
    image_url = models.URLField()
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.title} by {self.designer}"