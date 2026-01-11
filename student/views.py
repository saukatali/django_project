from django.shortcuts import render, get_object_or_404
from django.contrib import messages

# Create your views here.
from .models import course, student
from .forms import StudentForm, courseForm
from django.shortcuts import redirect


def dashboard(request):
    courses = course.objects.count()
    students = student.objects.count()
    context={
             'courses': courses, 
             'students': students
             }
    return render(request, 'dashboard.html', context)  

def student_list(request):
    students = student.objects.select_related()
    context = {
        'students': students,
    }
    return render(request, 'student_list.html', context)    

def add_students(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

def update_student(request, pk):
    student_obj = get_object_or_404(student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student_obj)
    return render(request, 'add_student.html', {'form': form})

def delete_student(request, pk):
    student_obj = get_object_or_404(student, pk=pk)
    if request.method == 'POST':
        student_obj.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'confirm_delete.html', {'student': student_obj})

def course_list(request):
    courses = course.objects.all()
    context = {
        'courses': courses,
    }
    return render(request, 'course_list.html', context)

def add_course(request):
    if request.method == 'POST':
        form = courseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course added successfully.')
            return redirect('course_list')
    else:
        form = courseForm()
    return render(request, 'add_course.html', {'form': form})