from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-airport/', views.add_airport, name='add_airport'),
    path('add-route/', views.add_route, name='add_route'),
    path('routes/', views.route_list, name='route_list'),
    path('nth-node/', views.find_nth_node, name='find_nth_node'),
    path('longest-route/', views.longest_route, name='longest_route'),
    path('shortest-route/', views.shortest_route, name='shortest_route'),
]