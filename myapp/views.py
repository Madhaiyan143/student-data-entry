from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.db.models import Q

from .models import Student

def homepage(request):

    detail = {
        'name': 'madhaiyan',
        'Age': 34,
        'department': 'computer science and engineering'
    }

    for devil, human in detail.items():
        print(human)
    
    

    return render(request, 'index.html', detail)


def about(request):
    person={
            'role':'guest',
            'department':'backend developer',
            'id':'GUI643'
        }
    return render(request, 'about.html',person)

def tables(request):
    students = Student.objects.all()
    search_query = request.GET.get('q', '').strip()
    if search_query:
        students = students.filter(
            Q(roll_no__icontains=search_query)
            | Q(name__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(section__icontains=search_query)
        )

    edit_student = None
    student_id = request.GET.get('edit')
    if student_id:
        edit_student = get_object_or_404(Student, pk=student_id)

    return render(request, 'table.html', {
        'students': students,
        'edit_student': edit_student,
        'search_query': search_query,
    })


@require_POST
def add_student(request):
    Student.objects.create(
        roll_no=request.POST['roll_no'],
        name=request.POST['name'],
        department=request.POST['department'],
        section=request.POST['section'],
    )
    return redirect('table')


@require_POST
def update_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    student.roll_no = request.POST['roll_no']
    student.name = request.POST['name']
    student.department = request.POST['department']
    student.section = request.POST['section']
    student.save()
    return redirect('table')


@require_POST
def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    student.delete()
    return redirect('table')

def boost(request):
    return render(request,'boost.html')