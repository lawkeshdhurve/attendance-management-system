from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from student.views import StudentViewSet
from teacher.views import TeacherViewSet
from attendance.views import AttendanceViewSet

router = routers.DefaultRouter()
router.register('students', StudentViewSet)
router.register('teachers', TeacherViewSet)
router.register('attendance', AttendanceViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
