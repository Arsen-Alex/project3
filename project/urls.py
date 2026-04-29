from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse

def home_view(request):
    if request.user.is_authenticated:
        return HttpResponse(f"Привет {request.user.username} в нашем магазине!")
    return HttpResponse("Вы вошли")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    
]
