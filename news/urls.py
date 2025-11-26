from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    # トップページ（ニュース一覧）
    path('', views.IndexView.as_view(), name='index'),

    # ニュース投稿関連
    path('post/', views.CreateNewsView.as_view(), name='post'),
    path('post/done/', views.PostSuccessView.as_view(), name='post_done'),
    path('post/<int:pk>/delete/', views.NewsDeleteView.as_view(), name='delete'),

    # カテゴリ別ニュース
    path('category/<int:category>/', views.CategoryView.as_view(), name='category'),

    # ユーザー別ニュース
    path('user/<int:user>/', views.UserNewsView.as_view(), name='user_news'),

    # ニュース詳細ページ
    path('<int:pk>/', views.NewsDetailView.as_view(), name='detail'),

    # マイページ
    path('mypage/', views.MyPageView.as_view(), name='mypage'),
]
