from django.contrib import admin
from .models import Player, Question, Answer, Game


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 4


class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]


admin.site.register(Player)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Answer)
admin.site.register(Game)