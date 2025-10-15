from django.contrib import admin
from accounts.models import Employer, JobSeeker

class EmployerAdmin(admin.ModelAdmin):
    list_display = ('user', 'company_name', 'company_location')

class JobSeekerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'gender', 'dob')

admin.site.register(Employer, EmployerAdmin)
admin.site.register(JobSeeker, JobSeekerAdmin)

