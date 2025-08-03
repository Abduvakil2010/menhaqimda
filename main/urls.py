from django.urls import path
from main import views

urlpatterns = [
    path('', views.home, name='index'),
    path('blog_single/', views.blog_single, name='blog_single'),
    path('portfolio_details/<int:id>/', views.portfolio_details, name='portfolio_details'),
    path('post/<int:pk>/', views.commentfunc, name='post'),
    path('comment/', views.commentfunc, name='comment'),
]
