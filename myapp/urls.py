from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # API
    path('api/categories/', views.api_categories, name='api_categories'),
    path('api/categories/<slug:slug>/candidates/', views.api_candidates_for_category, name='api_candidates'),
    path('api/vote/', views.api_cast_vote, name='api_cast_vote'),
    path('api/results/', views.api_results, name='api_results'),
    # admin-only endpoints could be added for create/import if desired
]
