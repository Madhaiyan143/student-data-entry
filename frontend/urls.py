from django.urls import path
from myapp.views import about, add_student, delete_student, homepage, tables, update_student

urlpatterns = [
    path('about/', about),
    path('home/', homepage),
    path('table/',tables, name='table'),
    path('student/add/', add_student, name='add_student'),
    path('student/<int:student_id>/update/', update_student, name='update_student'),
    path('student/<int:student_id>/delete/', delete_student, name='delete_student'),
]
