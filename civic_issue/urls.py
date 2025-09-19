from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name="index"),
    path('report/', views.report, name="report"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('signin/',views.signin,name="signin_html"),
    path('login/', views.login, name='login_html')
     

    
    
]+ static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)