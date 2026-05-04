"""demo URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,re_path,include
from apps.web import views
from django.conf.urls.static import static
from django.conf import settings
#传统路由
# urlpatterns = [
#     # path('user/add/', views.login),
#     # path('user/delete/', views.login),
#     # path('user/edit/', views.login),
#     # path('user/list/', views.login),
#
#     path('user/', ([
#                        path('add/', views.login),
#                        path('delete/', views.login),  # /user/delete/
#                        path('edit/', views.login),
#                        path('list/', views.login),
#                    ], None, None)),
# ]

#路由分发
# urlpatterns = [
#     path("api/",include("apps.api.urls")),
#     path("web/",include("apps.web.urls")),
# ]

#路由取名反向生成
# # 很多功能，很多URL
# urlpatterns = [
#     path('login/<str:role>/', views.login, name="v1"),
#     path('auth/<str:role>/', views.auth, name="v2"),
# ]

# namespace
urlpatterns = [
    path('api/', include("apps.api.urls",namespace='x1')),
    path('web/', include("apps.web.urls",namespace='x2'))
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
