from django.db import models


class Service(models.Model):
    """A weekly worship service time (e.g. Sunday 10:30 AM)."""
    day = models.CharField(max_length=20)
    time = models.CharField(max_length=20)
    label = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.day} {self.time} — {self.label}"


class Sermon(models.Model):
    """A recorded/preached sermon shown in the sermon rotator."""
    title = models.CharField(max_length=200)
    scripture = models.CharField(max_length=100)
    speaker = models.CharField(max_length=100)
    date = models.DateField()
    duration = models.CharField(max_length=20, help_text="e.g. 44 min")
    image_url = models.URLField(
        blank=True, help_text="Thumbnail image URL (e.g. an Unsplash link)"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-date"]

    def __str__(self):
        return self.title


class Ministry(models.Model):
    """A ministry / small-group area of the church."""
    icon = models.CharField(max_length=10, help_text="An emoji, e.g. 🕊️")
    name = models.CharField(max_length=100)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "Ministries"

    def __str__(self):
        return self.name


class Event(models.Model):
    """An upcoming church event."""
    date_label = models.CharField(max_length=20, help_text="e.g. Jul 13")
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=150)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    @property
    def date_month(self):
        return self.date_label.split(" ")[0].upper()

    @property
    def date_day(self):
        parts = self.date_label.split(" ")
        return parts[1] if len(parts) > 1 else ""


class BibleVerse(models.Model):
    """A scripture verse shown in the verse rotator."""
    text = models.TextField()
    reference = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Bible verse"

    def __str__(self):
        return self.reference


class ContactMessage(models.Model):
    """A message submitted through the site contact form."""
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} — {self.created_at:%Y-%m-%d}"
