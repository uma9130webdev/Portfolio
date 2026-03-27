from django.shortcuts import render

# Create your views here.
def home(request):
    data = {
        'name':'Uma Bharti',
        'role':'Web Developer',
        'image':'/static/images/Screenshot from 2026-03-27 23-48-23.png',
           
    }
    return render(request, 'home.html', {'data': data})

   
def skills(request):
    data = {
    'skills': [
        {'name': 'Django', 'level': 90},
        {'name': 'Python', 'level': 85},
        {'name': 'JavaScript', 'level': 75},
        {'name': 'HTML/CSS', 'level': 80},
    ]
}
    return render(request, 'skills.html', {'data': data})

def projects(request):
    return render(request, 'projects.html')

def contact(request):
    data ={
    
    'contact':'8578879130'
    }
    return render(request, 'contact.html', {'data': data})
       
    