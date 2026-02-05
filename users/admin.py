from django.contrib import admin
from django.contrib.auth.models import User

class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name')
    search_fields = ['username']

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)