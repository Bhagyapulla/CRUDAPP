from django.urls import path
from django.shortcuts import redirect
from . import views

def homeRedirect(request):
    return redirect('show_url')

urlpatterns = [
    path('', homeRedirect, name='home'),  # <--- Added Home URL
    path('create_order/', views.orderFormView, name='order_url'),
    path('show_orders/', views.showView, name='show_url'),
    path('update_order/<int:f_oid>', views.updateView, name='update_url'),
    path('delete_order/<int:f_oid>', views.deleteView, name='delete_url'),
]
