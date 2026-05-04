# -*- coding: utf-8 -*-
'''
@IDE : PyCharm
@version : 3.9
@Auth : 恍惚
@time : 2026/5/2 21:20
@Description: Null
'''
from django.urls import path,re_path
from apps.web import views

urlpatterns = [
    path('login/', views.login,name="login"),
    path('auth/', views.auth, name='auth')
]
app_name = "web"