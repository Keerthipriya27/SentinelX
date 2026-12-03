from django.urls import path
from . import views


urlpatterns = [
    path('login/', views.login_view, name='decision_login'),
    path('dashboard/', views.dashboard, name='decision_dashboard'),
    path('decision-analysis/', views.decision_analysis, name='decision_analysis'),
    path('network-topology/', views.network_topology, name='network_topology'),
    path('network-topology/add/', views.add_network_link, name='add_network_link'),
    path('belief-propagation/', views.belief_propagation, name='belief_propagation'),
    path('message-passing/', views.message_passing, name='message_passing'),
    path('max-sum/', views.max_sum, name='max_sum'),
    path('policy-selection/', views.policy_selection, name='policy_selection'),
    path('mitigation/', views.mitigation, name='mitigation'),
    path('decision-history/', views.decision_history, name='decision_history'),
    path('logout/', views.logout_view, name='decision_logout'),
]