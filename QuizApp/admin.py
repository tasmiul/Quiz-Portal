from django.contrib import admin
from .models import *

admin.site.register(CustomUserModel)
admin.site.register(QuizModel)
admin.site.register(QuestionModel)
admin.site.register(OptionModel)
admin.site.register(ParticipantModel)
admin.site.register(ResultModel)