from django.urls import path
from .views import dashboard_view, device_list_view, device_detail_view,measurement_list_view,alert_list_view

urlpatterns = [
    path("", dashboard_view, name="dashboard"),
    path("devices/", device_list_view, name="device_list"),
    path("devices/<int:device_id>/", device_detail_view, name="device_detail"),
    path("measurements/", measurement_list_view, name="measurement_list"),
    path("alerts/", alert_list_view, name="alert_list"),
]
