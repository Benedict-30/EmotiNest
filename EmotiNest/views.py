# EmotiNest/views.py

import os
from dotenv import load_dotenv
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.conf import settings
from django.shortcuts import render, redirect
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required

# OpenAI Import (Compatible with Groq)
from openai import OpenAI

# Local imports
from .models import MoodEntry, JournalEntry, ChatLog
from .serializers import (
    UserSerializer, RegisterSerializer, 
    MoodEntrySerializer, JournalEntrySerializer
)

# ==========================================
# UI VIEWS (For displaying HTML Pages)
# ==========================================

def home_view(request):
    """Renders the landing page."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')

class SignUpView(CreateView):
    """Handles User Registration Form."""
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

@login_required
def dashboard_view(request):
    """Renders the main dashboard (requires login)."""
    return render(request, 'dashboard.html')


# ==========================================
# API VIEWS (For Backend Data & AI)
# ==========================================

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer

class UserDetailView(generics.RetrieveAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user

# --- Mood Tracker API ---

class MoodListCreateView(generics.ListCreateAPIView):
    serializer_class = MoodEntrySerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return MoodEntry.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class MoodDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MoodEntrySerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return MoodEntry.objects.filter(user=self.request.user)

# --- Journal API ---

class JournalListCreateView(generics.ListCreateAPIView):
    serializer_class = JournalEntrySerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return JournalEntry.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class JournalDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = JournalEntrySerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return JournalEntry.objects.filter(user=self.request.user)

# --- AI Chat API (CONFIGURED FOR GROQ) ---

# ... imports ...

class AITherapistChat(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        user_message = request.data.get('message')
        if not user_message:
            return Response({"error": "Message is required"}, status=status.HTTP_400_BAD_REQUEST)

        # ... inside AITherapistChat view ...

        try:
            # Initialize Client pointing to Groq's servers
            client = OpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=os.getenv("OPENAI_API_KEY") # Make sure your key is here
            )

            # Create Chat Completion (UPDATED MODEL)
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",  # <--- USE THIS NEW MODEL
                messages=[
                    {
                        "role": "system", 
                        "content": "You are EmotiNest, a compassionate AI mental health assistant."
                    },
                    {"role": "user", "content": user_message}
                ],
                max_tokens=150
            )
            
            # ... rest of the code ...
            ai_response = response.choices[0].message.content

            ChatLog.objects.create(
                user=request.user,
                message=user_message,
                response=ai_response
            )

            return Response({"response": ai_response})

        except Exception as e:
            print(f"API Error: {e}")
            return Response({"error": f"An error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)