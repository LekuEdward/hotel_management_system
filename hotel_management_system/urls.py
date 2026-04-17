from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/rooms/', permanent=False)),
    path('rooms/', include('rooms.urls')),
    path('guests/', include('guests.urls')),
    path('payments/', include('payments.urls')),
    path('reports/', include('reports.urls')),
]
