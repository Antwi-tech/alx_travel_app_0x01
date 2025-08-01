"""
listings/urls.py
----------------
Routes for the listings app – included from project‑level urls.py.
"""

from django.urls import path
from .views import ListingListCreateView
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ListingViewSet, BookingViewSet
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    # /api/listings/
    path("listings/", ListingListCreateView.as_view(), name="listing-list-create"),
    path('admin/', admin.site.urls),
    path('', include('listings.urls'))
]

router = DefaultRouter()
router.register(r'listings', ListingViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
]