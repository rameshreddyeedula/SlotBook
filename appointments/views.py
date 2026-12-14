from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .forms import AppointmentForm
from .models import Appointment, Service

@login_required
def dashboard(request):
    appointments = Appointment.objects.filter(user=request.user)
    context = {
        "total_count": appointments.count(),
        "upcoming_count": appointments.filter(
            status="Booked", appointment_date__gte=timezone.localdate()
        ).count(),
        "completed_count": appointments.filter(status="Completed").count(),
        "recent_appointments": appointments.select_related("service")[:5],
    }
    return render_dashboard(request, context)

def render_dashboard(request, context):
    from django.shortcuts import render
    return render(request, "dashboard.html", context)

class ServiceListView(LoginRequiredMixin, ListView):
    model = Service
    template_name = "services.html"
    context_object_name = "services"
    queryset = Service.objects.filter(is_active=True)

class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = "my_appointments.html"
    context_object_name = "appointments"

    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user).select_related("service")

class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "book_appointment.html"
    success_url = reverse_lazy("my_appointments")

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "Your appointment has been booked.")
        return super().form_valid(form)

class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = "appointment_detail.html"
    context_object_name = "appointment"

    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user).select_related("service")

class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "edit_appointment.html"
    success_url = reverse_lazy("my_appointments")

    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user, status="Booked")

    def form_valid(self, form):
        messages.success(self.request, "Appointment updated successfully.")
        return super().form_valid(form)

@login_required
def cancel_appointment(request, pk):
    if request.method == "POST":
        appointment = get_object_or_404(Appointment, pk=pk, user=request.user)
        if appointment.status == "Booked":
            appointment.status = "Cancelled"
            appointment.save()
            messages.success(request, "Appointment cancelled.")
    return redirect("my_appointments")
