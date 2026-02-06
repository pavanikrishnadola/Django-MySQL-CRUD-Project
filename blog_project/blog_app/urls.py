from django.urls import path
from . import views

urlpatterns=[
    path('',views.create_blog,name='create_blog'),
    path('search/',views.retrieve_blog,name='retrieve_blog'),
    path('update/<int:pk>/',views.update_blog,name='update_blog'),
    path('delete/<int:pk>/',views.delete_blog,name='delete_blog'),
]