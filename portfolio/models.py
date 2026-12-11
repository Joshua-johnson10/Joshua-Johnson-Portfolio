from django.db import models
from django.urls import reverse

class Project(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=60)
    summary = models.TextField()
    problem = models.TextField()
    contribution = models.TextField()
    challenge = models.TextField()
    lessons = models.TextField()
    results = models.TextField()
    tools = models.JSONField(default=list)
    features = models.JSONField(default=list)
    image = models.CharField(max_length=240, blank=True)
    image_sideways = models.BooleanField(default=False)
    visuals = models.JSONField(default=list)
    video = models.CharField(max_length=240, blank=True)
    demo_url = models.URLField(blank=True)
    download = models.CharField(max_length=240, blank=True)
    order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('detail', args=[self.slug])
