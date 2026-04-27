from django.contrib import admin
from django.urls import path, include
from EmotiNest import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # UI Pages
    path('', views.home_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),

    # API Backend
    path('api/', include('EmotiNest.urls')),
]