from django.db import models

class Contact(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="")
    email = models.EmailField(verbose_name="")
    phone_number = models.CharField(max_length=20, verbose_name="")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="")

    class Meta:
        verbose_name = ""
        verbose_name_plural = ""
        ordering = ['-created_at']

    def __str__(self):
        return self.full_name