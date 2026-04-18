from django.contrib.auth.models import User
from rest_framework import serializers

from .models import UserProfile, Pet, Swipe, Chat, Message, Notification


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('id', 'user_type', 'display_name', 'avatar', 'bio', 'city', 'phone', 'created_at')
        read_only_fields = ('id', 'created_at')


class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'profile')
        read_only_fields = ('id',)


class LoginSerializer(serializers.Serializer):
    """Сериализатор для входа — логин без пароля (demo-режим)."""
    username = serializers.CharField(max_length=150)

    def validate_username(self, value):
        if not value.strip():
            raise serializers.ValidationError('Имя пользователя не может быть пустым.')
        return value.strip()


class PetListSerializer(serializers.ModelSerializer):
    """Краткая анкета для ленты."""
    owner_name = serializers.CharField(source='owner.profile.display_name', read_only=True)
    animal_type_display = serializers.CharField(source='get_animal_type_display', read_only=True)
    gender_display = serializers.CharField(source='get_gender_display', read_only=True)
    size_display = serializers.CharField(source='get_size_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    likes_count = serializers.SerializerMethodField()
    is_liked_by_me = serializers.SerializerMethodField()

    class Meta:
        model = Pet
        fields = (
            'id', 'name', 'animal_type', 'animal_type_display', 'breed',
            'gender', 'gender_display', 'age', 'size', 'size_display',
            'description', 'photo', 'status', 'status_display',
            'city', 'owner_name', 'created_at', 'likes_count', 'is_liked_by_me',
        )

    def get_likes_count(self, obj):
        return obj.swipes.filter(direction='right').count()

    def get_is_liked_by_me(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.swipes.filter(user=request.user, direction='right').exists()
        return False


class PetDetailSerializer(PetListSerializer):
    """Полная анкета питомца."""
    owner = UserSerializer(read_only=True)

    class Meta(PetListSerializer.Meta):
        fields = PetListSerializer.Meta.fields + ('owner', 'updated_at')


class PetCreateSerializer(serializers.ModelSerializer):
    """Создание анкеты питомца."""

    class Meta:
        model = Pet
        fields = (
            'id', 'name', 'animal_type', 'breed', 'gender', 'age',
            'size', 'description', 'photo', 'status', 'city',
        )
        read_only_fields = ('id',)

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)


class SwipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Swipe
        fields = ('id', 'pet', 'direction', 'created_at')
        read_only_fields = ('id', 'created_at')

    def validate(self, data):
        request = self.context['request']
        if Swipe.objects.filter(user=request.user, pet=data['pet']).exists():
            raise serializers.ValidationError('Вы уже свайпнули эту анкету.')
        return data

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.profile.display_name', read_only=True)

    class Meta:
        model = Message
        fields = ('id', 'chat', 'sender', 'sender_name', 'text', 'is_read', 'created_at')
        read_only_fields = ('id', 'sender', 'created_at')


class ChatListSerializer(serializers.ModelSerializer):
    """Список чатов для пользователя."""
    pet_name = serializers.CharField(source='pet.name', read_only=True)
    pet_photo = serializers.ImageField(source='pet.photo', read_only=True)
    requester_name = serializers.CharField(source='requester.profile.display_name', read_only=True)
    owner_name = serializers.CharField(source='owner.profile.display_name', read_only=True)
    last_message = serializers.SerializerMethodField()
    unread_count = serializers.SerializerMethodField()

    class Meta:
        model = Chat
        fields = (
            'id', 'pet', 'pet_name', 'pet_photo',
            'requester', 'requester_name',
            'owner', 'owner_name',
            'created_at', 'last_message', 'unread_count',
        )

    def get_last_message(self, obj):
        last = obj.messages.last()
        if last:
            return MessageSerializer(last, context=self.context).data
        return None

    def get_unread_count(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.messages.filter(is_read=False).exclude(sender=request.user).count()
        return 0


class ChatDetailSerializer(ChatListSerializer):
    """Детали чата с сообщениями."""
    messages = MessageSerializer(many=True, read_only=True)

    class Meta(ChatListSerializer.Meta):
        fields = ChatListSerializer.Meta.fields + ('messages',)


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = (
            'id', 'notification_type', 'title', 'body',
            'pet', 'chat', 'is_read', 'created_at',
        )
        read_only_fields = ('id', 'created_at')
