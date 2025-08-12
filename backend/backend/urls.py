from django.contrib import admin
from django.urls import re_path, path
from rest_framework_simplejwt.views import ( TokenObtainPairView, TokenRefreshView )
from risks.views import UserViewSet, RiesgoViewSet, ControlViewSet

restful_lc = { 'get': 'list', 'post': 'create' }
restful_rpd = { 'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'logic_delete' }

urlpatterns = [
    path('admin/', admin.site.urls),
    # Users
    re_path(r'^api/users/$', UserViewSet.as_view(restful_lc), name='user-list'),
    re_path(r'^api/users/(?P<pk>\d+)/$', UserViewSet.as_view(restful_rpd), name='user-detail'),
    # Riesgos
    re_path(r'^api/riesgos/$', RiesgoViewSet.as_view(restful_lc), name='riesgo-list'),
    re_path(r'^api/riesgos/(?P<pk>\d+)/$', RiesgoViewSet.as_view(restful_rpd), name='riesgo-detail'),
    # Controles
    re_path(r'^api/controles/$', ControlViewSet.as_view(restful_lc), name='control-list'),
    re_path(r'^api/controles/(?P<pk>\d+)/$', ControlViewSet.as_view(restful_rpd), name='control-detail'),
    # JWT Authentication
    re_path(r'^api/login/$', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    re_path(r'^api/token/refresh/$', TokenRefreshView.as_view(), name='token_refresh'),
]

# Nota: Dejar los nombres con el name de la api. ej. risks_api/login