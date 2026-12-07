from django.contrib import admin
from django.urls import path,include
# importar la vista desde la App
from tiendaApp import views as tienda_views
from django.contrib.auth import views as auth_views
# Nuevas importaciones para API, JWT y Swagger
from galioApi import views as api_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', auth_views.LoginView.as_view(redirect_authenticated_user=True), name='login'),
    path('accounts/', include('django.contrib.auth.urls')),
    # path(lo_que_escribe_el_usuario , funcion_que_carga_la_vista)
    path('tienda/',include('tiendaApp.urls')),
    path('bodega/',include('bodegaApp.urls')),
    path('', tienda_views.inicio_principal, name="inicio_global"),
    #****************/app/ruta dentro app
    # 127.0.0.1:8000/tienda/inventario/
    # Autenticación JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Documentación Swagger / OpenAPI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    # Endpoints RESTful - La Casa de Galio
    path('api/computadores/', api_views.computador_lista, name='api_computadores'),
    path('api/computadores/<int:pk>/', api_views.computador_detalle, name='api_computador_detalle'),
    path('api/figuras/', api_views.figura_lista, name='api_figuras'),
    path('api/figuras/<int:pk>/', api_views.figura_detalle, name='api_figura_detalle'),
    path('api/ventas/', api_views.venta_lista, name='api_ventas'),
    path('api/ventas/<int:pk>/', api_views.venta_detalle, name='api_venta_detalle'),
]
