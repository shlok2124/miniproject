from django.db import models

class Rumour(models.Model):

    CATEGORY_CHOICES = [
        ('academics', 'Academics'),
        ('faculty', 'Faculty'),
        ('campus', 'Campus Event'),
        ('other', 'Other'),
    ]

    status = models.CharField(
    max_length=10,
    choices=[
        ('pending', 'Pending'),
        ('true', 'Correct'),
        ('false', 'Incorrect')
    ],
    default='pending'
)

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    image = models.ImageField(upload_to='rumours/', null=True, blank=True)

    name = models.CharField(max_length=100, blank=True, null=True)

    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    # 🔥 Better display in admin & shell
    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"

    # 🔥 Latest rumours first automatically
    class Meta:
        ordering = ['-created_at']