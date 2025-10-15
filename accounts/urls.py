from django.urls import path
from accounts import views

urlpatterns = [
    path('register/', views.show_register, name="register"),
    path('login/', views.show_login, name="login"),
    path("reset_password/", views.reset_password, name="reset_password"),
    path('logout', views.logout, name="logout"),
    path('profile/', views.profile_view, name="profile"),
    path('contact/', views.contact_us, name="contact_us"),
    path('aboutus/', views.about_us, name="about_us"),
    path('employer/register/', views.emp_register, name="employer_register"),
    path('employer/login/', views.emp_login, name="employer_login"),
    path('employer/', views.emp_dashboard, name="emp_dashboard"),
    path('employer/logout', views.emp_logout, name="employer_logout"),
    path('employer/profile/', views.employer_profile, name='employer_profile'),
    path("employer/reset_password/", views.emp_reset_password, name="emp_reset_password"),
]
