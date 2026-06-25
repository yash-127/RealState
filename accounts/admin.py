from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Profile

# show firstname/lastname in add-user form immediately
class CustomUserAdmin(UserAdmin):
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username','password1','password2','first_name','last_name','email'),
        }),
    )
    list_display = ('username','email','first_name','last_name','is_staff')

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user','user_code','is_agent','phone')
    search_fields = ('user__username','user__email','user_code')
    list_filter = ('is_agent',)
