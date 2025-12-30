from django.db import models
from django.contrib.auth.models import User
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json

# Create your models here.



class Informations(models.Model):
    text = models.CharField(max_length=100)
    json_data = models.TextField(default="{}")

class Images(models.Model):
    image = models.ImageField(upload_to='images')



class Students(models.Model):
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(max_length=100)
    address = models.CharField(max_length=100)
    age = models.IntegerField()
    
    def __str__(self):
        return self.student_name




class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    notification_text = models.TextField(max_length=100) # Renamed to avoid confusion with class name
    is_seen = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        # 1. Call super().save() FIRST so the object exists in the DB
        super(Notification, self).save(*args, **kwargs)
        
        # 2. Setup Channel Layer
        channel_layer = get_channel_layer()
        
        # 3. Use .filter() instead of .all() for conditions
        notification_count = Notification.objects.filter(is_seen=False).count()
        
        data = {
            'count': notification_count,
            'current_notification': self.notification_text
        }
        
        # 4. Send to group
        async_to_sync(channel_layer.group_send)(
            'test_consumer_group', {
                'type': 'send_notification', # This must be a method in your consumer
                'value': json.dumps(data)
            }
        )