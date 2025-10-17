from django.contrib import admin
from .models import LostItem

class LostItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'date_posted', 'is_claimed')
    search_fields = ('title', 'description')
    list_filter = ('is_claimed', 'date_posted')
    ordering = ('-date_posted',)

admin.site.register(LostItem, LostItemAdmin)