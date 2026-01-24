from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about', views.about_page),
    path('courses', views.courses_page),
    path('leveltest', views.leveltest_page),
    path('policy', views.policy_page),
    path('condition', views.condition_page),
    path('phones', views.phone_numbers_page),
    path('check-test', views.check_test),
    path('leveltest2', views.leveltest2_page),
    path('connect', views.connect_page),
    path('send-message', views.send_message),
    path('connect2', views.connect2_page),
    path('connect-from-course/<int:pk>', views.connect_from_course),
    path('send-message2', views.send_message2),
]