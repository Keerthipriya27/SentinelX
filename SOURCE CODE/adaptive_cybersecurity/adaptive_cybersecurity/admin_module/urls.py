from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='admin_login'),
    path('logout/', views.logout_view, name='admin_logout'),
    path('dashboard/', views.dashboard, name='admin_dashboard'),
    path('nodes/', views.node_list, name='node_list'),
    path('nodes/add/', views.add_node, name='add_node'),
    path('nodes/edit/<int:node_id>/', views.edit_node, name='edit_node'),
    path('nodes/delete/<int:node_id>/', views.delete_node, name='delete_node'),

    path('policies/add/', views.add_policy, name='add_policy'),
    path('policies/', views.policy_list, name='policy_list'),
    path('policies/edit/<int:policy_id>/', views.edit_policy, name='edit_policy'),
    path('policies/delete/<int:policy_id>/', views.delete_policy, name='delete_policy'),
    ]