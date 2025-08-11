from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard_home'),
    path('companies/add/', views.add_company_view, name='add_company'),
    
    path('api/companies/', views.list_companies_view, name='list_companies'),
    path('api/contacts/', views.list_contact_view, name='list_contacts'),
    path('api/discover/<int:company_id>/', views.company_contacts, name='company_contacts'),
    # API endpoints
    path('api/companies', views.api_companies, name='api_companies'),
    path('api/webhooks/n8n-leads', views.api_contacts, name='api_contacts'),

    path('email-setup/<int:contact_id>/', views.email_setup, name='email_setup'),
    path('send-email/<int:contact_id>/', views.email_composer, name='send_email'),
]   
