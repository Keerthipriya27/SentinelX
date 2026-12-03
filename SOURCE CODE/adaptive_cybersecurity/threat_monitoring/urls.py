from django.urls import path
from . import views


urlpatterns = [
    path('login/', views.login_view, name='threat_login'),
    path('logout/', views.logout_view, name='threat_logout'),
    path('dashboard/', views.dashboard, name='threat_monitoring_dashboard'),
    path('nodes/', views.node_list, name='threat_nodes'),
    path('threats/', views.threat_list, name='threat_list'),
    path('threats/add/', views.add_threat, name='add_threat'),
    path('risk-analysis/', views.risk_analysis, name='risk_analysis'),
    path('threat-history/', views.threat_history, name='threat_history'),
    path('network-status/', views.network_status, name='network_status'),
]