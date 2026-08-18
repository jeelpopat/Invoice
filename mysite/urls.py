from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path
from invoice import views

urlpatterns = [
    path('', lambda request: redirect('home', permanent=False)),
    path('admin/', admin.site.urls),
    path('home/', views.HomePageView.as_view(), name='home'),
    path('invoice/', include('invoice.urls')),
]