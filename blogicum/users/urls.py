from django.urls import path

from .views import ProfileDetailView, ProfileUpdateView

app_name = 'users'

urlpatterns = [
    path(
        'profile/edit/',
        ProfileUpdateView.as_view(),
        name='edit_profile',
    ),
    path(
        'profile/<str:username>/',
        ProfileDetailView.as_view(),
        name='profile'
    ),
]
