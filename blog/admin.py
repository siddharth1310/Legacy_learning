from django.contrib import admin
from .models import Post


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'content', 'author', 'date_posted',)
    list_filter = ('author',)
    search_fields = ('author',)


admin.site.register(Post, PostAdmin)
