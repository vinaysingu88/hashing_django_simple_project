from django.urls import include, path
from . import views
urlpatterns = [
    path('',views.main_login),
    path('login_status/',views.login_status),
    path('create_user/',views.register),
]