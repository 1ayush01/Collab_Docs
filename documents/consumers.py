import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Document

class DocumentConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.doc_id = self.scope['url_route']['kwargs']['doc_id']
        self.room_group_name = f'document_{self.doc_id}'
        self.username = self.scope['user'].username

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'presence_update',
                'action': 'join',
                'username': self.username
            }
        )

    async def disconnect(self, close_code):
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'presence_update',
                'action': 'leave',
                'username': self.username
            }
        )
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)

        if data['type'] == 'document_update':
            content = data['content']

            await self.save_document(content)
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'document_update',
                    'content': content,
                }
            )

    @database_sync_to_async
    def save_document(self, content):
        Document.objects.filter(id=self.doc_id).update(content=content)

    async def document_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'document_update',
            'content': event['content']
        }))

    async def presence_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'presence',
            'action': event['action'],
            'username': event['username']
        }))


    