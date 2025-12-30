import json
from channels.generic.websocket import WebsocketConsumer
from channels.generic.websocket import AsyncJsonWebsocketConsumer
from asgiref.sync import async_to_sync

class TestConsumer(WebsocketConsumer):
    def connect(self):
        self.room_group_name = "test_consumer_group"
        
        # Fixed the indentation here
        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name, 
            self.channel_name
        )
        self.accept()
        self.send(text_data=json.dumps({'status': 'connected'}))

    def receive(self, text_data):
        print(text_data)
        self.send(text_data=json.dumps({"status": "connected from django channels"}))
        
    def disconnect(self, close_code):
        # Clean up group membership on disconnect
        async_to_sync(self.channel_layer.group_discard)(
            self.room_group_name,
            self.channel_name
        )
        print("disconnected")

    def send_notification(self, event):
        # event.get('value') is a JSON string from your models.py
        self.send(text_data=json.dumps({
            'payload': json.loads(event.get('value'))
        }))
        print("notification sent")


class NewConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.room_group_name = "new_consumer_group"
        
        # Correct: await the function, NOT the variables
        await self.channel_layer.group_add(
            self.room_group_name, 
            self.channel_name
        )

        await self.accept()
        await self.send_json({'status': 'connected async'})

    async def receive(self, text_data):
        # AsyncJsonWebsocketConsumer uses receive_json usually, 
        # but if using receive, use await self.send
        print(text_data)
        await self.send(text_data=json.dumps({"status": "connected from django channels"}))
    
    async def disconnect(self, close_code):
        # FIX: Removed await from strings and removed async_to_sync
        # In an async def, we just use await directly on the channel_layer method
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
        print("disconnected")

    async def send_notification(self, event):
        # The thread already stringified the data into 'value'
        # We send it directly so the frontend only has to parse it ONCE
        await self.send(text_data=json.dumps({
            'payload': event.get('value') 
        }))
        