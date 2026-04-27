from django.contrib import admin
from .models import MoodEntry, JournalEntry, ChatLog

# This customizes how the models look in the admin panel
@admin.register(MoodEntry)
class MoodEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'mood_score', 'note', 'created_at')
    list_filter = ('user', 'created_at')
    search_fields = ('note',)

@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'created_at')
    list_filter = ('user', 'created_at')
    search_fields = ('title', 'content')

@admin.register(ChatLog)
class ChatLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'message', 'created_at')
    list_filter = ('user', 'created_at')
    # Make the response read-only so admins don't accidentally change AI logs
    readonly_fields = ('message', 'response', 'user', 'created_at')