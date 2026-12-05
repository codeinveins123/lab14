from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("test1/", views.test1, name="test1"),
    path("test2/", views.test2, name="test2"),
    path("test3/", views.test3, name="test3"),
    path("", views.product_list, name="product_list"),
    path('documents/', views.upload_document, name='upload_document'),
    path("pdf/upload/", views.pdf_upload, name="pdf_upload"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)