from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_no', 'name', 'department', 'section')
    search_fields = ('roll_no', 'name', 'department', 'section')
    list_filter = ('department', 'section')
