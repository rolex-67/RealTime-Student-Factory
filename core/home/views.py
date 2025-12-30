
from django.shortcuts import render
import time
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.http import JsonResponse
import json
from .thread import *
# Create your views here.

async def home(request):
    for i in range(1,10):
        # This loop runs on every page refresh. 
        # Warning: time.sleep() here blocks the entire page from loading!
        channel_layer = get_channel_layer()
        
        # Just send one test notification to see if it works
        data = {'count': i}
        await channel_layer.group_send(
            'new_consumer_group', {
                'type': 'send_notification',
                'value': json.dumps(data)
            }
        )
        time.sleep(1)
    
    return render(request, 'home.html')

def generate_students_data(request):
    total=request.GET.get('total', )
    CreateStudentThread(int(total)).start()

    return JsonResponse({'status': 'success', 'total': total})

