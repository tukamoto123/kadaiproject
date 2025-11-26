from django.core.mail import send_mail
from django.views.generic import FormView, TemplateView
from django.urls import reverse_lazy
from .forms import ContactForm

class ContactView(FormView):
    template_name = "contact/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("contact:done")

    def form_valid(self, form):
        send_mail(
            subject=f"お問い合わせ: {form.cleaned_data['name']} さま",
            message=form.cleaned_data['message'],
            from_email=form.cleaned_data['email'],
            recipient_list=["zhongbenguizhi49@gmail.com"],  # ←受信先
        )
        return super().form_valid(form)
    
class ContactDoneView(TemplateView):
    template_name = "contact/contact_done.html"
