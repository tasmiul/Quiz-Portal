from django.urls import path
from .views import *

urlpatterns = [
    path('', loginPage, name='login'),
    path('register/', registerPage, name='register'),
    path('logout/', logoutPage, name='logout'),
    path('participant/', participantPage, name='participant'),
    path('dashboard/', dashboardPage, name='dashboard'),
    path('participate/<int:id>/', participatePage, name='participate'),
    path('submit-quiz/<int:id>/', submitQuizPage, name='submit_quiz'),
    path('result/<int:id>/', resultPage, name='result'),
    path('add-quiz/', addQuizPage, name='add_quiz'),
    path('add-question/', addQuestionPage, name='add_question'),
    path('add-option/', addOptionPage, name='add_option'),
]