from django.db import models
from django.utils import timezone

class MessageReceived(models.Model):
    phone_number = models.CharField(max_length=20)
    message_text = models.TextField()
    sent_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.phone_number}: {self.message_text[:30]}"
    
class MessageSent(models.Model):
    phone_number = models.CharField(max_length=20)
    message_text = models.TextField()
    sent_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.phone_number}: {self.message_text[:30]}"

class Participant(models.Model):
    phone_number = models.CharField(max_length=20, unique=True)
    consent_given = models.BooleanField(default=False)
    consent_date = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.phone_number} - Consented: {self.consent_given}"