from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('view-resources/', views.view_resources, name='view_resources'),
    path('add-resource/', views.add_resource, name='add_resource'),
    
    # AJAX endpoints
    path('ajax/load-subjects/', views.load_subjects, name='ajax_load_subjects'),
    path('ajax/load-topics/', views.load_topics, name='ajax_load_topics'),
]
