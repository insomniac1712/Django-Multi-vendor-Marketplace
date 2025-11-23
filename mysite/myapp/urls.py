from django.urls import path
from .import views

urlpatterns = [
    path('', views.index, name='index'),
    path('product/<int:id>', views.detail, name="detail"),
    path('api/checkout-session/<int:id>/', views.create_checkout_session, name='api_checkout_session'),  # add this
    path('success/', views.payment_success_view, name='success'),
    path('failed/', views.payment_failed_view, name='failed'),
    path('createproduct/',views.create_product,name='createproduct'),
    path('editproduct/<int:id>/',views.product_edit, name='editproduct'),
    path('delete/<int:id>/',views.product_delete,name='delete'),
]
