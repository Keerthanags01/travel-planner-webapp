from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-trip/', views.add_trip, name='add_trip'),
    path('my-trips/', views.trip_list, name='trip_list'),
    path('edit-trip/<int:trip_id>/', views.edit_trip, name='edit_trip'),
    path('delete-trip/<int:trip_id>/', views.delete_trip, name='delete_trip'),
    path('weather/', views.weather_view, name='weather'),
]