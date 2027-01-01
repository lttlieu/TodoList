from django.db import models

class CongViec(models.Model):
    ten = models.CharField(max_length=200)
    da_xong = models.BooleanField(default=False)

    def __str__(self):
        return self.ten
