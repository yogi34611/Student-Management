from django.shortcuts import render,redirect,get_object_or_404
from .models import Student,Course
# Create your views here.
def dashboard(request):
    context={
        'student_count':Student.objects.count(),
        'course_count':Course.objects.count(),
    }
    return render(request,'core/dashboard.html',context)

def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

def add_student(request):
    courses=Course.objects.all() #FETCH ALL COURSES
    
    if request.method == 'POST':
        Student.objects.create(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            age=request.POST.get("age" ),
            course_id=request.POST.get("course") #GET COURSE ID
        )
        return redirect("student_list")
    return render(request, 'core/add_student.html',{"courses":courses})
    
def edit_student(request, id):
        student=get_object_or_404(Student, id=id)
        courses=Course.objects.all() #FETCH ALL COURSES
        
        if request.method == 'POST':
            student.full_name=request.POST['full_name']
            student.email=request.POST['email']
            student.age=request.POST['age']
            student.course_id=request.POST['course'] #GET COURSE ID
            student.save()
            return redirect("student_list")
        return render(request,'core/edit_student.html',
                      {"student":student,"courses":courses} )
        
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("student_list")        
             
def course_list(request):
    if request.method == "POST":
        Course.objects.create(name=request.POST.get("name"))
        return redirect("course_list")
    courses = Course.objects.all()
    return render(request, "core/course_list.html",
                  {"courses": courses})        
            
def delete_course(request, id):     
    Course.objects.filter(id=id).delete()
    return redirect("course_list")         