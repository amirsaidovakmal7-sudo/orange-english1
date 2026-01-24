from django.db import models

class English_Level(models.Model):
    level_name = models.CharField(max_length=32, verbose_name='Уровень')
    add_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Уровень'
        verbose_name_plural = 'Уровни'

    def __str__(self):
        return self.level_name


class Course_format(models.Model):
    format_name = models.CharField(max_length=32, verbose_name='Формат курса')
    add_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Формат'
        verbose_name_plural = 'Форматы'

    def __str__(self):
        return self.format_name

class Course(models.Model):
    course_name = models.CharField(max_length=64, verbose_name='Название курса')
    course_description = models.TextField('Добавьте описание к курсу')
    course_photo = models.ImageField(upload_to='media', verbose_name='Фото к курсу')
    course_time_start = models.TimeField('Начало урока')
    course_teme_finish = models.TimeField('Конец урока')
    course_duration = models.CharField(max_length=16, verbose_name='Сколько будет идти 1 урок?')
    course_price = models.DecimalField(max_digits=25, decimal_places=2, verbose_name='Стоимость курса в сум', default=0)
    course_level = models.ForeignKey(English_Level, on_delete=models.CASCADE)
    course_format = models.ForeignKey(Course_format, on_delete=models.CASCADE, default='')
    add_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'

    def __str__(self):
        return self.course_name



class Question(models.Model):
    question_text = models.TextField('Введите вопрос')
    add_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'

    def __str__(self):
        return self.question_text


class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    question_answer = models.TextField('Ответы для вопроса')
    add_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Ответ'
        verbose_name_plural = 'Ответы'

    def __str__(self):
        return self.question_answer


class Right_answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    question_right_answer = models.TextField('Правилльный ответ вопроса')
    add_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = 'Правильный ответ'
        verbose_name_plural = 'Правильные ответы'

    def __str__(self):
        return self.question_right_answer


class User_answers(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer = models.ForeignKey(Answer, on_delete=models.CASCADE)
    add_time = models.DateTimeField(auto_now_add=True)





