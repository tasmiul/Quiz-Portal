from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUserModel(AbstractUser):
    def __str__(self):
        return self.username


class QuizModel(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class QuestionModel(models.Model):
    quiz = models.ForeignKey(QuizModel, on_delete=models.CASCADE)
    question = models.TextField()

    def __str__(self):
        return self.question


class OptionModel(models.Model):
    question = models.ForeignKey(QuestionModel, on_delete=models.CASCADE)
    option = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.option


class ParticipantModel(models.Model):
    GENDER = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=50)
    age = models.PositiveIntegerField()
    gender = models.CharField(choices=GENDER, max_length=20)
    institution = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class ResultModel(models.Model):
    participant = models.ForeignKey(ParticipantModel, on_delete=models.CASCADE)
    quiz = models.ForeignKey(QuizModel, on_delete=models.CASCADE)
    score = models.IntegerField(default=0)

    def __str__(self):
        return self.participant.name