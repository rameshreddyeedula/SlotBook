from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("services/", views.ServiceListView.as_view(), name="services"),
    path("book/", views.AppointmentCreateView.as_view(), name="book_appointment"),
    path("appointments/", views.AppointmentListView.as_view(), name="my_appointments"),
    path("appointments/<int:pk>/", views.AppointmentDetailView.as_view(), name="appointment_detail"),
    path("appointments/<int:pk>/edit/", views.AppointmentUpdateView.as_view(), name="edit_appointment"),
    path("appointments/<int:pk>/cancel/", views.cancel_appointment, name="cancel_appointment"),
]
