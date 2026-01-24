from django.contrib import admin
from . models import *

# Register your models here.
admin.site.register(English_Level)
admin.site.register(Course_format)
admin.site.register(Course)
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(Right_answer)
admin.site.register(User_answers)