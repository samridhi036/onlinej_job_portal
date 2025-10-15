from django.urls import path

from jobs import views


urlpatterns = [
    path('post_form/', views.post_job, name="post_form"),
    path('browse/', views.show_joblist, name="job_list"),
    path("recommended/", views.recommended_jobs, name="recommended_jobs"),
    path('posted_jobs/', views.posted_jobs, name="posted_jobs"),
    path('update_job/<int:jid>/', views.update_job, name="update_job"),
    path('delete_job/<int:jid>/', views.delete_job, name="delete_job"),
    path('apply/<int:jid>', views.apply_jobs, name="apply_jobs"),
    path('detail/<int:jid>/', views.job_detail, name="job_detail"),
    path('my_applications/', views.my_applications, name='my_applications'),
    path('job/save/<int:jid>/', views.save_job, name='save_job'),
    path('job/saved/', views.my_saved_jobs, name='my_saved_jobs'),
    path('saved/remove/<int:saved_id>/', views.remove_saved_job, name='remove_saved_job'),
    path('employer_applications/', views.employer_applications, name='employer_applications'),
    path('employer_applications/update/<int:app_id>/<str:status>/', views.update_application_status, name='update_application_status'),

]
