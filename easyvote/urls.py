from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='index'),
    path('login/', views.login_user, name='login'),
    path('register/', views.register_user, name='register'),
    path('logout/', views.logout_user, name='logout'),
    path('home/', views.home, name='home'),
    path('vote/<int:candidate_id>/', views.vote, name='vote'),
    path('thankyou/', views.thankYou, name='thankYou'),
    path('results/', views.results, name='results')
]