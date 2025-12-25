from django.contrib import admin
from django.urls import path, re_path, include
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="API E-Commerce",
        default_version='v1',
        description='E-Commerce API',
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="soyibjon12ss@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
)

#  drf_yasg buni ikkinchi nomi >> swagger


# Bunday url bez-praktiska to'g'ri keladi
urlpatterns = [
    # Admin urliga ulash
    path('admin/', admin.site.urls),
    # productni urllariga ulash
    path("api/v1/", include("product.urls")),# Bunday url bez-praktiska to'g'ri keladi


    # pastagi 3 qator kod hamma proyektlarga qo'shilishi shart

    # bu ham barcha proyektlarga qo'yib ketiladigan narsa
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name="schema-json"),
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ shu

    #  agar pustoy path() ga kirsa pastagi swaggerga kirib ketadi
    path('', schema_view.with_ui('swagger', cache_timeout=0), name="schema-swagger-ui"),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name="schema-redoc"),
]