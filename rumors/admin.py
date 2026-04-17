from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Rumour

@admin.register(Rumour)
class RumourAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_verified', 'created_at')
    list_filter = ('category', 'is_verified')