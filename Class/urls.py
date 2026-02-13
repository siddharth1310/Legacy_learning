from django.urls import path
from django.contrib.auth import views

from . import views

urlpatterns = [
    path('', views.startpage, name = "startpage"),
    path('Class_6', views.class6, name = "class_6"),
    path('Class_7', views.class7, name = "class_7"),
    path('Class_8', views.class8, name = "class_8"),
    path('Class_9', views.class9, name = "class_9"),
    path('Class_10', views.class10, name = "class_10"),
    path('Class_11', views.class11, name = "class_11"),
    path('Class_12', views.class12, name = "class_12"),
    path('videopage', views.videopage, name = 'videopage'),
    path('about', views.about, name = 'about'),
    path('contact', views.contact, name = 'contact'),
    path("feedback_form", views.feedback_form, name="home"),
    # path('someview', views.some_view, name = 'viewers'),    
]