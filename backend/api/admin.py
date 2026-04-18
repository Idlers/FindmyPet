from django.contrib import admin

from .models import UserProfile, Pet, Swipe, Chat, Message, Notification


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('display_name', 'user_type', 'city', 'created_at')
    list_filter = ('user_type', 'city')
    search_fields = ('display_name', 'user__username')


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('name', 'animal_type', 'breed', 'status', 'owner', 'city', 'created_at')
    list_filter = ('animal_type', 'status', 'gender', 'size', 'city')
    search_fields = ('name', 'breed', 'description')
    raw_id_fields = ('owner',)


@admin.register(Swipe)
class SwipeAdmin(admin.ModelAdmin):
    list_display = ('user', 'pet', 'direction', 'created_at')
    list_filter = ('direction',)
    raw_id_fields = ('user', 'pet')


@admin.register(Chat)
class ChatAdmin(admin.ModelAdmin):
    list_display = ('id', 'pet', 'requester', 'owner', 'created_at')
    raw_id_fields = ('pet', 'requester', 'owner')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'chat', 'sender', 'text_truncated', 'is_read', 'created_at')
    list_filter = ('is_read',)
    raw_id_fields = ('chat', 'sender')

    def text_truncated(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    text_truncated.short_description = 'Текст'


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'notification_type', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read')
    raw_id_fields = ('user', 'pet', 'chat')