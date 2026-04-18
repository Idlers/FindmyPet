"""
Заполнение БД демонстрационными данными.

Использование:
    python manage.py seed_data
"""
import os

from django.conf import settings
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from ...models import Pet, UserProfile


class Command(BaseCommand):
    help = 'Создаёт демо-пользователей и анкеты питомцев'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Начинаем заполнение БД...')

        # ─── Пользователи ────────────────────────────────────────────────────
        users_data = [
            {
                'username': 'shelter_happy',
                'display_name': 'Питомец «Счастливый»',
                'user_type': 'shelter',
                'bio': 'Благотворительный приют для собак и кошек. Находим дом каждому хвосту!',
                'city': 'Москва',
                'phone': '+7 (495) 111-22-33',
            },
            {
                'username': 'shelter_warm',
                'display_name': 'Приют «Тёплый дом»',
                'user_type': 'shelter',
                'bio': 'Приют для животных, оставшихся без хозяев. Работаем с 2015 года.',
                'city': 'Санкт-Петербург',
                'phone': '+7 (812) 444-55-66',
            },
            {
                'username': 'ivan',
                'display_name': 'Иван Петров',
                'user_type': 'person',
                'bio': 'Люблю животных, дома два кота. Хочу взять собаку из приюта.',
                'city': 'Москва',
                'phone': '',
            },
            {
                'username': 'maria',
                'display_name': 'Мария Сидорова',
                'user_type': 'person',
                'bio': 'Волонтёр в приюте, помогаю пристроить питомцев.',
                'city': 'Казань',
                'phone': '',
            },
            {
                'username': 'alexey',
                'display_name': 'Алексей Козлов',
                'user_type': 'person',
                'bio': 'Нашёл на улице котёнка, ищу ему дом.',
                'city': 'Новосибирск',
                'phone': '',
            },
        ]

        for ud in users_data:
            user, created = User.objects.get_or_create(
                username=ud['username'],
                defaults={'email': f'{ud["username"]}@demo.local'},
            )
            if created:
                user.set_unusable_password()
                user.save()
                UserProfile.objects.create(
                    user=user,
                    display_name=ud['display_name'],
                    user_type=ud['user_type'],
                    bio=ud['bio'],
                    city=ud['city'],
                    phone=ud['phone'],
                )
                self.stdout.write(f'  ✅ Пользователь: {ud["display_name"]}')
            else:
                self.stdout.write(f'  ⏭  Пропущен (существует): {ud["username"]}')

        # ─── Анкеты питомцев ────────────────────────────────────────────────
        pets_data = [
            {
                'owner_username': 'shelter_happy',
                'name': 'Бобик',
                'animal_type': 'dog',
                'breed': 'Дворняга',
                'gender': 'male',
                'age': '3 года',
                'size': 'medium',
                'description': (
                    'Бобик — дружелюбный и энергичный пёс, который обожает '
                    'длительные прогулки и игры с мячом. Он прекрасно ладит '
                    'с детьми и другими собаками. Бобик привит, стерилизован '
                    'и готов стать верным другом вашей семье.'
                ),
                'city': 'Москва',
                'color': '#D2691E',
            },
            {
                'owner_username': 'shelter_happy',
                'name': 'Мурка',
                'animal_type': 'cat',
                'breed': 'Домашняя',
                'gender': 'female',
                'age': '2 года',
                'size': 'small',
                'description': (
                    'Мурка — ласковая кошечка с выразительными зелёными глазами. '
                    'Она любит сидеть на коленях, мурлыкать и наблюдать за птичками '
                    'из окна. Идеально подойдёт для спокойной семьи или одинокого '
                    'человека. Привита, приучена к лотку.'
                ),
                'city': 'Москва',
                'color': '#808080',
            },
            {
                'owner_username': 'shelter_warm',
                'name': 'Рекс',
                'animal_type': 'dog',
                'breed': 'Немецкая овчарка',
                'gender': 'male',
                'age': '5 лет',
                'size': 'large',
                'description': (
                    'Рекс — умный и преданный пёс, прошедший базовый курс дрессировки. '
                    'Он отлично выполняет команды, любит активные прогулки и плавание. '
                    'Рексу нужен хозяин с опытом содержания крупных пород. '
                    'Привит, стерилизован.'
                ),
                'city': 'Санкт-Петербург',
                'color': '#2F4F4F',
            },
            {
                'owner_username': 'alexey',
                'name': 'Снежок',
                'animal_type': 'cat',
                'breed': 'Белый',
                'gender': 'male',
                'age': '4 месяца',
                'size': 'small',
                'description': (
                    'Снежок — маленький белый котёнок, найденный на улице. '
                    'Он очень игривый, любит追逐 игрушки и забираться на руки. '
                    'Снежок привит по возрасту, приучен к лотку. Ищет любящую '
                    'семью, которая будет заботиться о нём.'
                ),
                'city': 'Новосибирск',
                'color': '#F5F5F5',
            },
            {
                'owner_username': 'maria',
                'name': 'Кеша',
                'animal_type': 'bird',
                'breed': 'Волнистый попугай',
                'gender': 'male',
                'age': '1 год',
                'size': 'small',
                'description': (
                    'Кеша — яркий и разговорчивый попугайчик. Он умеет произносить '
                    'несколько фраз и очень любит общение. Кеша ручной, не боится '
                    'людей. Клетка и корм в комплекте. Отличный компаньон!'
                ),
                'city': 'Казань',
                'color': '#32CD32',
            },
            {
                'owner_username': 'shelter_happy',
                'name': 'Лиза',
                'animal_type': 'dog',
                'breed': 'Корги',
                'gender': 'female',
                'age': '1 год',
                'size': 'medium',
                'description': (
                    'Лиза — очаровательный корги с непоседливым характером. '
                    'Она обожает бегать, играть и есть вкусняшки. Лиза дружелюбна '
                    'ко всем, включая кошек. Идеальна для активной семьи. '
                    'Привита, стерилизована.'
                ),
                'city': 'Москва',
                'color': '#FF8C00',
            },
            {
                'owner_username': 'shelter_warm',
                'name': 'Пушок',
                'animal_type': 'cat',
                'breed': 'Персидский',
                'gender': 'male',
                'age': '4 года',
                'size': 'medium',
                'description': (
                    'Пушок — пушистый красавец с голубыми глазами. Спокойный и '
                    'уравновешенный, он предпочитает тихую обстановку. Пушок '
                    'приучен к лотку, привит, регулярно проходит grooming. '
                    'Ищет дом без маленьких детей.'
                ),
                'city': 'Санкт-Петербург',
                'color': '#DEB887',
            },
            {
                'owner_username': 'alexey',
                'name': 'Хомка',
                'animal_type': 'rodent',
                'breed': 'Сирийский хомяк',
                'gender': 'female',
                'age': '6 месяцев',
                'size': 'small',
                'description': (
                    'Хомка — активный и любопытный хомячок. Она любит крутить '
                    'колесо, прятать еду и исследовать туннели. Клетка, поилка '
                    'и кормушка идут в комплекте. Идеальный первый питомец для ребёнка!'
                ),
                'city': 'Новосибирск',
                'color': '#FFD700',
            },
        ]

        # Создаём простые placeholder-изображения
        from PIL import Image
        import io

        media_pets = os.path.join(settings.MEDIA_ROOT, 'pets')
        os.makedirs(media_pets, exist_ok=True)

        for pd in pets_data:
            owner = User.objects.get(username=pd['owner_username'])
            if Pet.objects.filter(owner=owner, name=pd['name']).exists():
                self.stdout.write(f'  ⏭  Пропущен (существует): {pd["name"]}')
                continue

            # Генерируем простую картинку-плейсхолдер
            img = Image.new('RGB', (400, 400), color=pd.get('color', '#888888'))
            buf = io.BytesIO()
            img.save(buf, format='JPEG')
            buf.seek(0)

            pet = Pet(
                owner=owner,
                name=pd['name'],
                animal_type=pd['animal_type'],
                breed=pd['breed'],
                gender=pd['gender'],
                age=pd['age'],
                size=pd['size'],
                description=pd['description'],
                city=pd['city'],
            )
            pet.photo.save(
                f'{pd["name"].lower()}.jpg',
                ContentFile(buf.read()),
                save=True,
            )
            self.stdout.write(f'  🐾 Анкета: {pd["name"]} ({pd["animal_type"]})')

        self.stdout.write(self.style.SUCCESS('✅ Заполнение завершено!'))
