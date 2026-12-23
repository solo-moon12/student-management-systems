from django.urls import path
from . import views

urlpatterns =[
    path('',views.login_view, name='login_page'),
    path('register',views.register_view),
    path('home',views.main,name='home'),
    path('student_list',views.stud_list,name='student_list'),
    path('students/<int:id>/', views.detail),
    path('add',views.add_stud),
    path('edit/<int:id>/',views.edit_stud),
    path('delete/<int:id>/', views.delete_stud),
    path('logout',views.logout_view,name='logout'),
]