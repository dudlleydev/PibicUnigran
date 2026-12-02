from django.urls import path
from .views import CourseListView, CurriculumMatrizListView

app_name = 'courses'

urlpatterns = [
    path('', CourseListView.as_view(), name='course_list'),
    path('<int:course_pk>/matrizes/', CurriculumMatrizListView.as_view(), name='matriz_list'),
]