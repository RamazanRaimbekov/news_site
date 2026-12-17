from django.contrib import admin

from .models import Blog, Subscribe, Comment, Contact, Adv, BlogIndex4

# Register your models here.

admin.site.register(Blog)
admin.site.register(Subscribe)
admin.site.register(BlogIndex4)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'page', 'created_at')
    search_fields = ('full_name', 'email', 'subject', 'message')
    list_filter = ('page', 'created_at')


#contact
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'created_at')
    search_fields = ('full_name', 'email', 'subject', 'message')
    list_filter = ('created_at',)

#reklama


@admin.register(Adv)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'link', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'link')
    list_editable = ('is_active',)



