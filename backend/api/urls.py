from django.urls import path

from . import views

app_name = 'api'

urlpatterns = [
    path('auth/login/', views.LoginView.as_view(), name='login'),
    path('auth/me/', views.CurrentUserView.as_view(), name='current-user'),
    path('auth/profile/', views.UpdateProfileView.as_view(), name='update-profile'),

    path('pets/feed/', views.PetFeedView.as_view(), name='pet-feed'),
    path('pets/', views.PetListView.as_view(), name='pet-list'),
    path('pets/mine/', views.MyPetsView.as_view(), name='my-pets'),
    path('pets/create/', views.PetCreateView.as_view(), name='pet-create'),
    path('pets/<int:pk>/', views.PetDetailView.as_view(), name='pet-detail'),
    path('pets/<int:pk>/manage/', views.PetUpdateDeleteView.as_view(), name='pet-manage'),

    path('swipe/', views.SwipeView.as_view(), name='swipe'),

    path('chats/', views.ChatListView.as_view(), name='chat-list'),
    path('chats/<int:pk>/', views.ChatDetailView.as_view(), name='chat-detail'),
    path('chats/<int:chat_id>/send/', views.MessageSendView.as_view(), name='chat-send'),

    path('notifications/', views.NotificationListView.as_view(), name='notification-list'),
    path('notifications/<int:pk>/read/', views.NotificationReadView.as_view(), name='notification-read'),
    path('notifications/read-all/', views.NotificationReadAllView.as_view(), name='notification-read-all'),
]
