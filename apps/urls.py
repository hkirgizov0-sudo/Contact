from django.urls import path, include

from apps.views import RegisterCreatView, LoginFormView, DashboardView,ContactListView,ContactCreateView,ContactUpdateView,ContactDeleteView



urlpatterns = [
    path('auth/register', RegisterCreatView.as_view(), name='register'),
    path('auth/login', LoginFormView.as_view(), name='login'),
    path("", DashboardView.as_view(), name='dashboard'),

    path('contacts/', ContactListView.as_view(), name='contacts'),

    path('contact/add/', ContactCreateView.as_view(), name='contact-add'),

    path('contact/edit/<int:pk>/', ContactUpdateView.as_view(), name='contact-edit'),

    path('contact/delete/<int:pk>/', ContactDeleteView.as_view(), name='contact-delete'),

]