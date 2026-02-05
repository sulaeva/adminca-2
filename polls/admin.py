from django.contrib import admin
from .models import Question, Choice

class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'pub_date')
    list_filter = ('question_text',)
    search_fields = ('question_text',)

class ChoiceAdmin(admin.ModelAdmin):
    list_display = ('choice_text', 'votes', 'question')
    list_filter = ('votes',)
    search_fields = ('votes',)

admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)

