from django.contrib import admin

from authenticate.models import User


# Register your models here
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    exclude = 'last_login', 'date_joined'