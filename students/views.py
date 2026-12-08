
from django.shortcuts import render, redirect,get_object_or_404
from .models import Student

def home(request):

    if request.method == 'POST':

        Student.objects.create(
            student_id=request.POST.get('student_id'),
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            telephone=request.POST.get('telephone'),
            province=request.POST.get('province'),
            district=request.POST.get('district'),
            sector=request.POST.get('sector'),
            gender=request.POST.get('gender')
        )

        return redirect('home')

    students = Student.objects.all().order_by('-id')

    return render(request, 'home.html', {
        'students': students
    })


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()
    return redirect('home')

def update_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.student_id = request.POST.get('student_id')
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.telephone = request.POST.get('telephone')
        student.province = request.POST.get('province')
        student.district = request.POST.get('district')
        student.sector = request.POST.get('sector')
        student.gender = request.POST.get('gender')
        student.save()
        return redirect('home')

    return render(request, 'update_student.html', {
        'student': student
    })
