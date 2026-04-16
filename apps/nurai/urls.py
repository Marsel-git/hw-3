from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('blog/', views.blog, name='blog'),
    path('blog/<int:id>/', views.blog_single, name='blog_single'),
    path('portfolio/<int:id>/', views.portfolio_single, name='portfolio_single'),
    path('service/<int:id>/', views.service_single, name='service_single'),
]
