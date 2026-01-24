from django.shortcuts import render, redirect
from .models import Course, Question, Answer, Right_answer, User_answers
import telebot
bot = telebot.TeleBot('8373254867:AAEZoNxyTRQqnNdjFWv5qFkgwfOg6kBRovo')
group_id = -5205901431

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


def policy_page(request):
    return render(request, 'policy.html')

def condition_page(request):
    return render(request, 'condition_of_using.html')

def phone_numbers_page(request):
    return render(request, 'phone_numbers.html')



def check_test(request):
    if request.method == 'POST':
        questions = Question.objects.all()
        for q in questions:
            answer_id = request.POST.get(f'answers[{q.id}]')
            User_answers.objects.create(question=q, answer_id=int(answer_id))
        return redirect('/leveltest2')
    return redirect('/leveltest')


def get_level(count):
    if count <= 10:
        return 'A1 - Beginner'
    elif count > 10 and count <= 20:
        return 'A2 - Elementary'
    elif count > 20 and count <= 30:
        return 'B1 - Pre-Intermediate'
    elif count > 30 and count <= 40:
        return 'B1-B2 - Intermediate'
    elif count > 40 and count <= 50:
        return 'B2 - Intermediate'
    elif count > 50 and count <= 60:
        return 'C1 - Advanced'

def leveltest2_page(request):
    answers = User_answers.objects.all()
    count = 0
    for a in answers:
        right = Right_answer.objects.get(question=a.question)
        if a.answer.question_answer == right.question_right_answer:
            count += 1
    User_answers.objects.all().delete()
    right_answer = Right_answer.objects.all()
    level = get_level(count)
    context = {
    'answers': answers,
    'count': count,
    'level': level,
    'right_answer': right_answer,
    }
    return render(request, 'leveltest2.html', context)


def connect_page(request):
    return render(request, 'connect.html')

def send_message(request):
    if request.method == 'POST':
        user_name = request.POST.get('username')
        phone_number = request.POST.get('phone-number')
        comment = request.POST.get('comment')
        text = (f'Новый клиент!\n\n'
                f'Имя: {user_name}\n\n'
                f'Номер телефона: {phone_number}\n\n'
                f'Дополнительный коментарий: {comment}')
        bot.send_message(1046105297, text)
        return redirect('/connect2')
    return redirect('/connect')

def connect2_page(request):
    return render(request, 'connect2.html')

def connect_from_course(request, pk):
    course = Course.objects.get(id=pk)
    context = {
        'course': course,
    }
    return render(request, 'connect_from_course.html', context)

def send_message2(request):
    if request.method == 'POST':
        user_name = request.POST.get('username')
        phone_number = request.POST.get('phone-number')
        course_info = request.POST.get('course_info')
        text = (f'Новый клиент!\n\n'
                f'Имя: {user_name}\n\n'
                f'Номер телефона: {phone_number}\n\n'
                f'Выбранный курс: {course_info}')
        bot.send_message(1046105297, text)
        return redirect('/connect2')
    return redirect('/courses')