from django.contrib.auth import login
from django.contrib.auth.models import User
from django.db.models import Q
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Pet, Swipe, Chat, Message, Notification, UserProfile
from .serializers import (
    LoginSerializer,
    UserSerializer,
    PetListSerializer,
    PetDetailSerializer,
    PetCreateSerializer,
    SwipeSerializer,
    ChatListSerializer,
    ChatDetailSerializer,
    MessageSerializer,
    NotificationSerializer,
    UserProfileSerializer,
)


@method_decorator(csrf_exempt, name='dispatch')
class LoginView(APIView):
    """
    Вход по имени пользователя (без пароля — demo-режим).
    Если пользователя не существует — он создаётся автоматически.
    Также создаётся профиль, если его ещё нет.

    POST /api/auth/login/
    Body: { "username": "some_name" }
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        username = serializer.validated_data['username']

        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': f'{username}@demo.local'},
        )
        if created:
            user.set_unusable_password()
            user.save()
            # Создаём профиль по умолчанию
            UserProfile.objects.get_or_create(
                user=user,
                defaults={
                    'display_name': username,
                    'user_type': 'person',
                },
            )

        login(request, user)

        return Response({
            'user': UserSerializer(user).data,
            'message': 'Вход выполнен успешно' if not created else 'Пользователь создан и выполнен вход',
        }, status=status.HTTP_200_OK)


class CurrentUserView(APIView):
    """
    Получить данные текущего авторизованного пользователя.

    GET /api/auth/me/
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)


@method_decorator(csrf_exempt, name='dispatch')
class UpdateProfileView(APIView):
    """
    Обновить профиль текущего пользователя.

    PATCH /api/auth/profile/
    Body: { "display_name": "...", "user_type": "shelter", ... }
    """
    permission_classes = [IsAuthenticated]

    def patch(self, request):
        profile, _ = UserProfile.objects.get_or_create(
            user=request.user,
            defaults={'display_name': request.user.username},
        )
        serializer = UserProfileSerializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class PetFeedView(generics.ListAPIView):
    """
    Основная лента с анкетами питомцев.
    Показываются только питомцы со статусом «Ищет дом»,
    которых текущий пользователь ещё не свайпнул.

    GET /api/pets/feed/
    Query params:
      ?animal_type=dog      — фильтр по виду
      ?gender=male          — фильтр по полу
      ?size=small           — фильтр по размеру
      ?city=Москва          — фильтр по городу
      ?page=1               — пагинация
    """
    serializer_class = PetListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Pet.objects.filter(status='available').select_related('owner__profile')

        # Исключаем уже свайпнутых текущим пользователем
        swiped_pet_ids = Swipe.objects.filter(
            user=self.request.user,
        ).values_list('pet_id', flat=True)
        qs = qs.exclude(id__in=swiped_pet_ids)

        # Исключаем своих же питомцев
        qs = qs.exclude(owner=self.request.user)

        # Фильтры
        animal_type = self.request.query_params.get('animal_type')
        if animal_type:
            qs = qs.filter(animal_type=animal_type)

        gender = self.request.query_params.get('gender')
        if gender:
            qs = qs.filter(gender=gender)

        size = self.request.query_params.get('size')
        if size:
            qs = qs.filter(size=size)

        city = self.request.query_params.get('city')
        if city:
            qs = qs.filter(city__icontains=city)

        return qs


class PetListView(generics.ListAPIView):
    """
    Все питомцы (для поиска без свайпов).

    GET /api/pets/
    """
    serializer_class = PetListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Pet.objects.filter(status='available').select_related('owner__profile')

        animal_type = self.request.query_params.get('animal_type')
        if animal_type:
            qs = qs.filter(animal_type=animal_type)

        gender = self.request.query_params.get('gender')
        if gender:
            qs = qs.filter(gender=gender)

        city = self.request.query_params.get('city')
        if city:
            qs = qs.filter(city__icontains=city)

        return qs


class PetDetailView(generics.RetrieveAPIView):
    """
    Страничка животного — детальная информация по клику в ленте.

    GET /api/pets/<id>/
    """
    queryset = Pet.objects.select_related('owner__profile')
    serializer_class = PetDetailSerializer
    permission_classes = [IsAuthenticated]


@method_decorator(csrf_exempt, name='dispatch')
class PetCreateView(generics.CreateAPIView):
    """
    Создание анкеты животного.

    POST /api/pets/create/
    Content-Type: multipart/form-data
    Body: name, animal_type, description, photo, ...
    """
    serializer_class = PetCreateSerializer
    permission_classes = [IsAuthenticated]


class MyPetsView(generics.ListAPIView):
    """
    Список своих анкет питомцев.

    GET /api/pets/mine/
    """
    serializer_class = PetListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pet.objects.filter(
            owner=self.request.user,
        ).select_related('owner__profile')


@method_decorator(csrf_exempt, name='dispatch')
class PetUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    """
    Редактирование / удаление своей анкеты.

    PUT/PATCH/DELETE /api/pets/<id>/manage/
    """
    serializer_class = PetCreateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pet.objects.filter(owner=self.request.user)


@method_decorator(csrf_exempt, name='dispatch')
class SwipeView(APIView):
    """
    Свайп анкеты питомца.
    - Свайп вправо (лайк) → создаётся чат и владелец получает уведомление.
    - Свайп влево (пропуск) → просто фиксируется.

    POST /api/swipe/
    Body: { "pet": <id>, "direction": "right" | "left" }
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SwipeSerializer(
            data=request.data,
            context={'request': request},
        )
        serializer.is_valid(raise_exception=True)
        swipe = serializer.save()

        result = {'swipe': SwipeSerializer(swipe).data}

        # Если лайк — создаём чат и уведомление
        if swipe.direction == 'right':
            chat, chat_created = Chat.objects.get_or_create(
                pet=swipe.pet,
                requester=request.user,
                defaults={'owner': swipe.pet.owner},
            )
            result['chat'] = ChatDetailSerializer(chat, context={'request': request}).data
            result['chat_created'] = chat_created

            # Уведомление владельцу анкеты
            if chat_created:
                Notification.objects.create(
                    user=swipe.pet.owner,
                    notification_type='like',
                    title=f'Кто-то заинтересовался {swipe.pet.name}!',
                    body=(
                        f'Пользователь {request.user.profile.display_name} '
                        f'лайкнул анкету питомца «{swipe.pet.name}». '
                        f'Начните общение в чате!'
                    ),
                    pet=swipe.pet,
                    chat=chat,
                )
            else:
                # Чат уже существует — уведомление о повторном интересе
                Notification.objects.create(
                    user=swipe.pet.owner,
                    notification_type='like',
                    title=f'Повторный интерес к {swipe.pet.name}',
                    body=(
                        f'Пользователь {request.user.profile.display_name} '
                        f'снова проявил интерес к «{swipe.pet.name}».'
                    ),
                    pet=swipe.pet,
                    chat=chat,
                )

        return Response(result, status=status.HTTP_201_CREATED)


class ChatListView(generics.ListAPIView):
    """
    Список чатов текущего пользователя (как инициатор или владелец).

    GET /api/chats/
    """
    serializer_class = ChatListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Chat.objects.filter(
            Q(requester=self.request.user) | Q(owner=self.request.user),
        ).select_related(
            'pet', 'requester__profile', 'owner__profile',
        ).prefetch_related('messages').order_by('-created_at')


class ChatDetailView(generics.RetrieveAPIView):
    """
    Детали чата со всеми сообщениями.

    GET /api/chats/<id>/
    """
    serializer_class = ChatDetailSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Chat.objects.filter(
            Q(requester=self.request.user) | Q(owner=self.request.user),
        ).select_related('pet', 'requester__profile', 'owner__profile').prefetch_related('messages')


@method_decorator(csrf_exempt, name='dispatch')
class MessageSendView(APIView):
    """
    Отправить сообщение в чат.

    POST /api/chats/<chat_id>/send/
    Body: { "text": "Привет!" }
    """
    permission_classes = [IsAuthenticated]

    def post(self, request, chat_id):
        try:
            chat = Chat.objects.get(
                id=chat_id,
            )
        except Chat.DoesNotExist:
            return Response(
                {'error': 'Чат не найден'},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Проверяем, что пользователь — участник чата
        if request.user not in (chat.requester, chat.owner):
            return Response(
                {'error': 'У вас нет доступа к этому чату'},
                status=status.HTTP_403_FORBIDDEN,
            )

        text = request.data.get('text', '').strip()
        if not text:
            return Response(
                {'error': 'Сообщение не может быть пустым'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        message = Message.objects.create(
            chat=chat,
            sender=request.user,
            text=text,
        )

        # Уведомление второму участнику
        recipient = chat.owner if request.user == chat.requester else chat.requester
        Notification.objects.create(
            user=recipient,
            notification_type='chat',
            title=f'Новое сообщение от {request.user.profile.display_name}',
            body=text[:100],
            pet=chat.pet,
            chat=chat,
        )

        return Response(
            MessageSerializer(message).data,
            status=status.HTTP_201_CREATED,
        )


class NotificationListView(generics.ListAPIView):
    """
    Список уведомлений текущего пользователя.

    GET /api/notifications/
    """
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


@method_decorator(csrf_exempt, name='dispatch')
class NotificationReadView(APIView):
    """
    Пометить уведомление как прочитанное.

    PATCH /api/notifications/<id>/read/
    """
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            notification = Notification.objects.get(id=pk, user=request.user)
        except Notification.DoesNotExist:
            return Response(
                {'error': 'Уведомление не найдено'},
                status=status.HTTP_404_NOT_FOUND,
            )

        notification.is_read = True
        notification.save(update_fields=['is_read'])
        return Response(NotificationSerializer(notification).data)


@method_decorator(csrf_exempt, name='dispatch')
class NotificationReadAllView(APIView):
    """
    Пометить все уведомления как прочитанные.

    POST /api/notifications/read-all/
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        Notification.objects.filter(
            user=request.user,
            is_read=False,
        ).update(is_read=True)
        return Response({'status': 'Все уведомления прочитаны'})
