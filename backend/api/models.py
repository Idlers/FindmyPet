from django.db import models
from django.conf import settings


class UserProfile(models.Model):
    """Расширенный профиль пользователя — питомник или частное лицо."""
    USER_TYPE_CHOICES = [
        ('shelter', 'Питомник'),
        ('person', 'Частное лицо'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    user_type = models.CharField(
        max_length=10,
        choices=USER_TYPE_CHOICES,
        default='person',
        verbose_name='Тип пользователя',
    )
    display_name = models.CharField(
        max_length=150,
        verbose_name='Отображаемое имя',
    )
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=True,
        null=True,
        verbose_name='Аватар',
    )
    bio = models.TextField(
        blank=True,
        verbose_name='О себе',
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Город',
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='Телефон',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'

    def __str__(self):
        return f'{self.display_name} ({self.get_user_type_display()})'


class Pet(models.Model):
    """Анкета питомца."""
    ANIMAL_TYPE_CHOICES = [
        ('dog', 'Собака'),
        ('cat', 'Кошка'),
        ('bird', 'Птица'),
        ('rodent', 'Грызун'),
        ('other', 'Другое'),
    ]
    GENDER_CHOICES = [
        ('male', 'Мальчик'),
        ('female', 'Девочка'),
    ]
    SIZE_CHOICES = [
        ('small', 'Маленький'),
        ('medium', 'Средний'),
        ('large', 'Крупный'),
    ]
    STATUS_CHOICES = [
        ('available', 'Ищет дом'),
        ('reserved', 'Зарезервирован'),
        ('adopted', 'Нашёл дом'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='pets',
        verbose_name='Владелец анкеты',
    )
    name = models.CharField(max_length=100, verbose_name='Кличка')
    animal_type = models.CharField(
        max_length=10,
        choices=ANIMAL_TYPE_CHOICES,
        verbose_name='Вид животного',
    )
    breed = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='Порода',
    )
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=True,
        verbose_name='Пол',
    )
    age = models.CharField(
        max_length=50,
        blank=True,
        verbose_name='Возраст',
    )
    size = models.CharField(
        max_length=10,
        choices=SIZE_CHOICES,
        blank=True,
        verbose_name='Размер',
    )
    description = models.TextField(verbose_name='Описание')
    photo = models.ImageField(
        upload_to='pets/',
        verbose_name='Фотография',
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='available',
        verbose_name='Статус',
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Город',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Питомец'
        verbose_name_plural = 'Питомцы'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.get_animal_type_display()}) — {self.owner}'


class Swipe(models.Model):
    """Свайп — лайк (вправо) или пропуск (влево)."""
    DIRECTION_CHOICES = [
        ('right', 'Лайк'),
        ('left', 'Пропуск'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='swipes',
        verbose_name='Пользователь',
    )
    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='swipes',
        verbose_name='Питомец',
    )
    direction = models.CharField(
        max_length=5,
        choices=DIRECTION_CHOICES,
        verbose_name='Направление свайпа',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Свайп'
        verbose_name_plural = 'Свайпы'
        unique_together = ('user', 'pet')

    def __str__(self):
        return f'{self.user} → {self.pet}: {self.get_direction_display()}'


class Chat(models.Model):
    """Чат между заинтересованным пользователем и владельцем питомца."""
    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='chats',
        verbose_name='Питомец',
    )
    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='initiated_chats',
        verbose_name='Инициатор чата',
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='received_chats',
        verbose_name='Владелец питомца',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Чат'
        verbose_name_plural = 'Чаты'
        unique_together = ('pet', 'requester')

    def __str__(self):
        return f'Чат: {self.requester} ↔ {self.owner} ({self.pet})'


class Message(models.Model):
    """Сообщение в чате."""
    chat = models.ForeignKey(
        Chat,
        on_delete=models.CASCADE,
        related_name='messages',
        verbose_name='Чат',
    )
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Отправитель',
    )
    text = models.TextField(verbose_name='Текст сообщения')
    is_read = models.BooleanField(default=False, verbose_name='Прочитано')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['created_at']

    def __str__(self):
        return f'{self.sender}: {self.text[:50]}'


class Notification(models.Model):
    """Уведомление для владельца анкеты."""
    NOTIFICATION_TYPE_CHOICES = [
        ('like', 'Лайк'),
        ('chat', 'Новое сообщение'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications',
        verbose_name='Получатель',
    )
    notification_type = models.CharField(
        max_length=10,
        choices=NOTIFICATION_TYPE_CHOICES,
        verbose_name='Тип уведомления',
    )
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    body = models.TextField(blank=True, verbose_name='Текст уведомления')
    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='notifications',
        verbose_name='Питомец',
    )
    chat = models.ForeignKey(
        Chat,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='notifications',
        verbose_name='Чат',
    )
    is_read = models.BooleanField(default=False, verbose_name='Прочитано')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Уведомление'
        verbose_name_plural = 'Уведомления'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} → {self.user}'
