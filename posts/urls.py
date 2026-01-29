from django.urls import path
from . import views


urlpatterns = [
        path('post/like/<slug:slug>/', views.like_post, name='like_post'),
        path('post/favourite/<slug:slug>/', views.add_favourite, name='add_favourite'),
        path('post/comment/<slug:slug>/', views.post_comment, name='post_comment'),
        path('post/<slug:slug>/', views.post, name='post'),


]