from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import *
from .models import *


def registerPage(request):
    form = RegisterForm()

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration Successful")
            return redirect('login')

    context = {
        'form': form, 
        'form_title': 'Registration', 
        'btn': 'Register'
        }
    return render(request, 'auth/auth-base-form.html', context)


def loginPage(request):
    form = LoginForm()

    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Username or Password")

    context = {
        'form': form, 
        'form_title': 'Login', 
        'btn': 'Login'
        }
    return render(request, 'auth/auth-base-form.html', context)


def logoutPage(request):
    logout(request)
    return redirect('login')


@login_required
def participantPage(request):
    try:
        user = ParticipantModel.objects.get(user=request.user)
    except ParticipantModel.DoesNotExist:
        user = None

    if request.method == 'POST':
        if user:
            form = ParticipantForm(request.POST, instance=user)
        else:
            form = ParticipantForm(request.POST)
        if form.is_valid():
            if not user:
                form.instance.user = request.user
            form.save()
            messages.success(request, "Participant Information Saved")
            return redirect('dashboard')

    if user:
        form = ParticipantForm(instance=user)
    else:
        form = ParticipantForm()
    context = {
        'form': form, 
        'form_title': 'Participant Information', 
        'btn': 'Submit'
        }
    return render(request, 'base/base-form.html', context)


@login_required
def dashboardPage(request):
    data = QuizModel.objects.all()
    context = {'quiz': data}
    return render(request, 'auth/dashboard.html', context)


@login_required
def participatePage(request, id):
    quiz = QuizModel.objects.get(id=id)
    questions = QuestionModel.objects.filter(quiz=quiz).order_by('?')

    context = {
        'quiz': quiz, 
        'questions': questions
        }
    return render(request, 'pages/participate.html', context)


@login_required
def submitQuizPage(request, id):
    quiz = QuizModel.objects.get(id=id)
    try:
        participant = ParticipantModel.objects.get(user=request.user)
    except ParticipantModel.DoesNotExist:
        messages.error(request, "Please fill in your participant information first")
        return redirect('participant')
    score = 0

    questions = QuestionModel.objects.filter(quiz=quiz)
    for question in questions:
        selected_option = request.POST.get(str(question.id))
        if selected_option:
            option = OptionModel.objects.get(id=selected_option)
            if option.is_correct:
                score += 1

    ResultModel.objects.create(participant=participant, quiz=quiz, score=score)
    messages.success(request, "Quiz Submitted Successfully")
    return redirect('result', id=id)


@login_required
def resultPage(request, id):
    quiz = QuizModel.objects.get(id=id)
    participant = ParticipantModel.objects.get(user=request.user)
    result = ResultModel.objects.filter(participant=participant, quiz=quiz).last()
    rank = ResultModel.objects.filter(quiz=quiz, score__gt=result.score).count() + 1
    total_participants = ResultModel.objects.filter(quiz=quiz).count()

    context = {
        'result': result, 
        'rank': rank, 
        'total_participants': total_participants
        }
    return render(request, 'pages/result.html', context)


@login_required
def addQuizPage(request):
    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = QuizForm()
    context = {
        'form': form,
        'form_title': 'Add Quiz',
        'btn': 'Submit'
    }
    return render(request, 'base/base-form.html', context)


@login_required
def addQuestionPage(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = QuestionForm()
    context = {
        'form': form,
        'form_title': 'Add Question',
        'btn': 'Submit'
    }
    return render(request, 'base/base-form.html', context)


@login_required
def addOptionPage(request):
    if request.method == 'POST':
        form = OptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    form = OptionForm()
    context = {
        'form': form,
        'form_title': 'Add Option',
        'btn': 'Submit'
    }
    return render(request, 'base/base-form.html', context)