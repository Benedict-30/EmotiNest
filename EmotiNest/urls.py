from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.RegisterView.as_view(), name='register'),
    path('user/', views.UserDetailView.as_view(), name='user-detail'),
    
    # Mood
    path('moods/', views.MoodListCreateView.as_view(), name='mood-list-create'),
    path('moods/<int:pk>/', views.MoodDetailView.as_view(), name='mood-detail'),

    # Journal
    path('journals/', views.JournalListCreateView.as_view(), name='journal-list-create'),
    path('journals/<int:pk>/', views.JournalDetailView.as_view(), name='journal-detail'),

    # AI Chat
    path('chat/', views.AITherapistChat.as_view(), name='ai-chat'),
]