from django.shortcuts import render,get_object_or_404
from django.utils.timezone import now, timedelta
from django.db import models
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Device, Measurement, Alert
from core.models import Category, Zone

@login_required
def dashboard_view(request):
    # Últimas 10 mediciones
    last_measurements = Measurement.objects.order_by("-timestamp")[:10]

    # Dispositivos por categoría
    devices_by_category = (
        Category.objects.all()
        .values("name")
        .annotate(count=models.Count("devices"))
    )

    # Dispositivos por zona
    devices_by_zone = (
        Zone.objects.all()
        .values("name")
        .annotate(count=models.Count("devices"))
    )

    # Alertas de la semana
    start_week = now() - timedelta(days=7)
    alerts = Alert.objects.filter(created_at__gte=start_week)
    alerts_summary = alerts.values("severity").annotate(count=models.Count("id"))

    context = {
        "last_measurements": last_measurements,
        "devices_by_category": devices_by_category,
        "devices_by_zone": devices_by_zone,
        "alerts_summary": alerts_summary,
    }
    return render(request, "devices/dashboard.html", context)

@login_required
def device_list_view(request):
    category_id = request.GET.get("category")
    devices = Device.objects.all()

    if category_id:
        devices = devices.filter(category_id=category_id)

    categories = Category.objects.all()

    context = {
        "devices": devices,
        "categories": categories,
        "selected_category": category_id,
    }
    return render(request, "devices/device_list.html", context)

@login_required
def device_detail_view(request, device_id):
    device = get_object_or_404(Device, id=device_id)
    measurements = Measurement.objects.filter(device=device).order_by("-timestamp")[:20]  # últimas 20 mediciones
    alerts = Alert.objects.filter(device=device).order_by("-created_at")[:10]  # últimas 10 alertas

    context = {
        "device": device,
        "measurements": measurements,
        "alerts": alerts,
    }
    return render(request, "devices/device_detail.html", context)

@login_required
def measurement_list_view(request):
    measurements = Measurement.objects.select_related("device").order_by("-timestamp")[:100]  # últimas 100
    context = {
        "measurements": measurements,
    }
    return render(request, "devices/measurement_list.html", context)


@login_required
def alert_list_view(request):
    from django.utils.timezone import now, timedelta
    
    start_week = now() - timedelta(days=7)
    alerts = Alert.objects.filter(created_at__gte=start_week).order_by("-created_at")

    context = {
        "alerts": alerts,
    }
    return render(request, "devices/alert_list.html", context)
