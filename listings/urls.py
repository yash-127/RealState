from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_property, name='add_property'),
    path('profile/', views.profile, name='profile'),
    path('property/<int:id>/', views.property_show, name='property_show'),
    path("property/<int:id>/edit/", views.edit_property, name="edit_property"),
    path("property/<int:id>/delete/", views.delete_property, name="delete_property"),
    path("send-message/", views.send_message, name="send_message"),
    path("search/", views.search_listings, name="search_listings"),
    path("dashboard/", views.dashboard_login_page, name="dashboard_login_page"),
    path("admin_control/", views.dashboard_home, name="dashboard_home"),
    path('dashboard/<int:id>/edit/', views.dashboard_edit_property, name='dashboard_edit_property'),
    path('dashboard/<int:id>/delete/', views.dashboard_delete_property, name='dashboard_delete_property'),
    path('add_property/', views.dashboard_add_property, name='dashboard_add_property'),
    path('dash_property/<int:id>/', views.dashboard_property_show, name='dashboard_property_show'),
    path("edit-profile/", views.dashboard_edit_profile, name="dashboard_edit_profile"),
    path("change-password/", views.change_password, name="change_password"),
    path("conversation/<int:listing_id>/<int:user_id>/", views.conversation, name="conversation"),


]
