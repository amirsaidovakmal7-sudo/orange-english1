from django.shortcuts import render

from .models import English_Level, Course_format, Course, Question, Answer


def home(request):
    return render(request, 'home.html')

def about_page(request):
    return render(request, 'about.html')
# Create your views here.


def courses_page(request):
    courses = Course.objects.all()
    context = {
        'courses': courses
    }
    return render(request, 'courses.html', context)

def leveltest_page(request):
    questions = Question.objects.all()
    context = {
        'questions': questions,
    }
    return render(request, 'leveltest.html', context)
