from django.db import models

class UserOTP(models.Model):
    mobile = models.CharField(max_length=10)
    otp = models.CharField(max_length=6)

    def __str__(self):
        return self.mobile