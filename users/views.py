from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from django.contrib.auth import get_user_model

from .forms import CustomUserCreationForm

User = get_user_model()  

class SignUpView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'users/signup.html'
    success_url = reverse_lazy('users:signup_done')

class SignUpDoneView(TemplateView):
    template_name = 'users/signup_done.html'
