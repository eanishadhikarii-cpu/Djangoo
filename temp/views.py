from django.shortcuts import render, redirect
from .forms import StudentForm

# Create your views here.

def home(request):
    return render(request, 'temp/home.html')

def about(request):
    return render(request, 'temp/about.html')

def student_entry(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'temp/student_entry.html', {'form': form, 'title': ' Add Student '})
    

def student_list(request):
    return render(request, 'temp/student_list.html')
