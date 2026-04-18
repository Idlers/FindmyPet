"""
Кастомная аутентификация — SessionAuthentication без CSRF-проверки.

Используется, потому что бэкенд обслуживает React SPA,
который будет отправлять CSRF-токен самостоятельно через заголовок.
Для разработки и API-тестирования CSRF не нужен.
"""
from rest_framework.authentication import SessionAuthentication


class CsrfExemptSessionAuthentication(SessionAuthentication):
    """
    SessionAuthentication без принудительной CSRF-проверки.
    DRF по умолчанию требует CSRF-токен для SessionAuthentication,
    но для API-бэкенда, обслуживающего SPA, удобнее управлять CSRF
    на стороне фронтенда.
    """

    def enforce_csrf(self, request):
        return  # Пропускаем CSRF-проверку
