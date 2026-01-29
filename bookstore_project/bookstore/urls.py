from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('book.urls')),
    path('', include('customer.urls')),
    path('', include('cart.urls')),
    path('', include('order.urls')),
    path('', include('promotion.urls')),
    path('', include('review.urls')),
    path('', include('wishlist.urls')),
    path('', include('notification.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
