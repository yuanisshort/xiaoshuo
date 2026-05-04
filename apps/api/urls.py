# -*- coding: utf-8 -*-
'''
@IDE : PyCharm
@version : 3.9
@Auth : 恍惚
@time : 2026/5/2 21:17
@Description: Null
'''
from django.urls import path,re_path
from apps.api import views


urlpatterns = [
    path('login/', views.login,name="v1"),
    path('auth/', views.auth, name='v2')
]
app_name = "api"