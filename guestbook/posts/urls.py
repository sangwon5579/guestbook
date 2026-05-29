from django.urls import path, include
from posts.views import *

urlpatterns = [
    path('', post_list, name = "post_list"), # Post 생성, 전체 조회
    path('<int:post_id>/', post_detail, name = "post_detail") # Post 단일 조회, 삭제
]