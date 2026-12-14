from rest_framework.routers import DefaultRouter
from .api_views import AppointmentViewSet

router = DefaultRouter()
router.register("appointments", AppointmentViewSet, basename="api-appointment")
urlpatterns = router.urls
