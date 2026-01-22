from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about', views.about_page),
    path('courses', views.courses_page),
    path('leveltest', views.leveltest_page),
]