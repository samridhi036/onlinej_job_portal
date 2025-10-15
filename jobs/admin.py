from django.contrib import admin
from jobs.models import Category, Job


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'detail', 'status')


class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'position', 'salary', 'status')


admin.site.register(Category, CategoryAdmin)
admin.site.register(Job, JobAdmin)
