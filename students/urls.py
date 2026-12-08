from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),
    path('update/<int:student_id>/', views.update_student, name='update_student'),
]