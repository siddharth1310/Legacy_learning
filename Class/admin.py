from django.contrib import admin
from .models import *

class PostVideo(admin.ModelAdmin):
    list_display = ('Subject', 'question', 'date_posted',)
    list_filter = ('Subject', 'date_posted')
    search_fields = ('Subject',)

class NewsData(admin.ModelAdmin):
    list_display = ('title', 'date_posted',)
    list_filter = ('date_posted',)
    search_fields = ('title',)

class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message',)
    list_filter = ('name', 'email',)
    search_fields = ('name', 'subject', 'email',)

    class Meta:
        model = Feedback


admin.site.register(Feedback, FeedbackAdmin)
admin.site.register( Class_6 ,PostVideo)
admin.site.register( Class_7 ,PostVideo)
admin.site.register( Class_8 ,PostVideo)
admin.site.register( Class_9 ,PostVideo)
admin.site.register( Class_10 ,PostVideo)
admin.site.register( Class_11 ,PostVideo)
admin.site.register( Class_12 ,PostVideo)
admin.site.register( New, NewsData)
