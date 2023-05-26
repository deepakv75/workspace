"""
URL configuration for blockchain project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

from users import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', user_views.home, name='home'),
    path('register/', user_views.register, name='register'),

    path('login/', auth_views.LoginView.as_view(template_name='users/login.html', redirect_authenticated_user= True), name='login'),
    #path('logout/', auth_views.LogoutView.as_view(template_name='users/logout.html'), name='logout'),  
    path('logout/', user_views.logout_view, name="logout"),
    #path('', include('admin_volt.urls')),  
    path('mint-now/', user_views.mint_now, name='mint'),
    path('user-details/', user_views.user_details, name='user-details'),
    path('nft-details/<int:pk>/', user_views.nft_details, name='nft-details'),
    path('nft-list/', user_views.nft_list, name='nft-list'),
    path('nft-transfer/', user_views.nft_transfer, name='nft-transfer'),
    path('nft-confirm/', user_views.nft_confirm, name='nft-confirm'),
    path('trycode/', user_views.trycode, name='trycode'),
    path('explore/', user_views.explore, name='explore'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
