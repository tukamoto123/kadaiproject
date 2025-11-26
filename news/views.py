from django.shortcuts import render
from django.views.generic import ListView, CreateView, DetailView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model

from .models import NewsPost, Category
from .forms import NewsPostForm

User = get_user_model()    

class IndexView(ListView):
    model = NewsPost
    template_name = "news/index.html"
    context_object_name = "articles"
    ordering = ["-posted_at"]

class CategoryView(ListView):
    model = NewsPost
    template_name = "news/category.html"
    context_object_name = "articles"

    def get_queryset(self):
        category_id = self.kwargs.get('category')
        return NewsPost.objects.filter(category_id=category_id).order_by('-posted_at')

class UserNewsView(ListView):
    model = NewsPost
    template_name = "news/user_news.html"
    context_object_name = "articles"

    def get_queryset(self):
        user_id = self.kwargs.get('user')
        return NewsPost.objects.filter(author_id=user_id).order_by('-posted_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["target_user"] = User.objects.get(id=self.kwargs.get('user'))  # ★ 修正済み
        return context

class CreateNewsView(LoginRequiredMixin, CreateView):
    model = NewsPost
    form_class = NewsPostForm
    template_name = "news/news_post.html"
    success_url = reverse_lazy('news:post_done')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    template_name = "news/post_done.html"

class NewsDetailView(DetailView):
    model = NewsPost
    template_name = 'news/news_detail.html'
    context_object_name = 'article'

class NewsDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = NewsPost
    template_name = 'news/news_delete.html'
    success_url = reverse_lazy('news:index')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

class MyPageView(LoginRequiredMixin, TemplateView):
    template_name = "news/mypage.html"
