from django.contrib import admin
from .models import Category, Quiz, Question, Option, Result, UserAnswer

# Register your models here.
# Inline Options inside Question
class OptionInline(admin.TabularInline):
    model = Option
    extra = 4  # Show 4 option fields automatically


class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]
    list_display = ('question_text', 'quiz', 'marks')
    list_filter = ('quiz',)
    search_fields = ('question_text',)


class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'total_marks', 'duration', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('title',)


class ResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'time_taken', 'date')
    list_filter = ('quiz', 'user')


admin.site.register(Category)
admin.site.register(Quiz, QuizAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Result, ResultAdmin)
admin.site.register(Option)
admin.site.register(UserAnswer)