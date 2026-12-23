from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from .models import Student
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
@login_required(login_url='/')
def main(request):
    return render(request,'root.html')
    
def login_view(request):
    if request.method=='POST':
         username=request.POST.get('username')
         password=request.POST.get('password')
         user=authenticate(request, username=username, password=password)
         if user is not None:
              login(request, user)
              return redirect('home')
         else:
              return render(request,'login.html')

    return render(request, 'login.html')

def register_view(request):
     form=UserCreationForm()
     if request.method=='POST':
          form=UserCreationForm(request.POST)
          if form.is_valid():
               form.save()
               return redirect('login_page')

     return render(request,'register.html',{'form':form})

@login_required(login_url='/')
def logout_view(request):
    logout(request)
    return redirect('login_page')

@login_required(login_url='/')
def detail(request,id):
    mymember=Student.objects.get(id=id)
    template=loader.get_template('details.html')
    context={
        'my':mymember
    }
    return HttpResponse(template.render(context,request))

@login_required(login_url='/')
def add_stud(request):
    if request.method=='POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        department=request.POST['department']
        age=request.POST['age']
        grade=request.POST['grade']

        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            department=department,
            age=age,
            grade=grade
        )

        return redirect('home')
    
    return render(request,'add_student.html') 

@login_required(login_url='/')
def stud_list(request):
    department=request.GET.get('department')

    if department:
            mymembers=Student.objects.filter(department=department)
    else:    
            mymembers=Student.objects.all()
    context={
            'my_members':mymembers
        }
    return render(request,'student_list.html', context)
    
    
@login_required(login_url='/')
def edit_stud(request, id):
    stud=Student.objects.get(id=id)
    if request.method=='POST':
          stud.first_name=request.POST['firstname']
          stud.last_name=request.POST['lastname']
          stud.age=request.POST['age']
          stud.department=request.POST['department']
          stud.grade=request.POST['grade']

          stud.save()
          return redirect('student_list')
    

    context={
          'my':stud
     }
    return render(request,'edit_student.html',context)

@login_required(login_url='/')
def delete_stud(request,id):
     stud=Student.objects.get(id=id)
     if request.method=='POST':
          stud.delete()
          return redirect('student_list')
     context={
          'x':stud
     }

     return render(request, 'delete.html',context)
          