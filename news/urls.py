from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('index-2/', views.index_2, name='index_2'),
    path('index-3/', views.index_3, name='index_3'),
    path('index-4/', views.index_4, name='index_4'),
    path('index-5/', views.index_5, name='index_5'),
    path('index-6/', views.index_6, name='index_6'),
    path('index-7/', views.index_7, name='index_7'),
    path('index-8/', views.index_8, name='index_8'),
    path('index-9/', views.index_9, name='index_9'),
    path('index-10/', views.index_10, name='index_10'),
    path('index-11/', views.index_11, name='index_11'),
    path('index-12/', views.index_12, name='index_12'),
    path('about-us/', views.about_us, name='about_us'),
    path('archived/', views.archived, name='archived'),
    path('author/', views.author, name='author'),
    path('blog-details-1/', views.blog_details_1, name='blog_details_1'),
    path('blog-details-2/', views.blog_details_2, name='blog_details_2'),
    path('contact/', views.contact, name='contact'),
    #register
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    # profile
    path('profile/', views.profile_view, name='profile'),

    # api

    path('api/blogs/', views.BlogListAPIView.as_view(), name='api_blogs'),
    path('api/comments/', views.CommentListCreateAPIView.as_view(), name='api_comments'),
    path('api/adv/', views.AdvListAPIView.as_view(), name='api_adv'),
]







