from django.contrib import admin
from .models import Company, Contact
# Register your models here.
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'website', 'funding_stage', 'created_at')
    search_fields = ('name', 'website')
    list_filter = ('funding_stage', 'created_at')
    

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'email', 'company')
    search_fields = ('name', 'title', 'email', 'company__name')
    list_filter = ('company',)