from django.db import models 



class Collection(models.Model):
    name = models.CharField(max_length=100)
    user_email = models.EmailField(null=True, blank=True)

    def __str__(self):
        return self.name


class Bookmark(models.Model):
    title = models.CharField(max_length=255)
    video_id = models.CharField(max_length=100)
    thumbnail = models.URLField()
    user_email = models.EmailField(null=True, blank=True)


