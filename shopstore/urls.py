from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.ProductListAPI.as_view(), name='product-list'),
    path('products/<slug:slug>/', views.ProductDetailAPI.as_view(), name='product-detail'),
    path('cart/', views.CartAPI.as_view(), name='cart'),
    path('cart/add/', views.AddToCartAPI.as_view(), name='add-to-cart'),
    path('checkout/', views.CheckoutAPI.as_view(), name='checkout'),
    path('checkout/success/', lambda request: None, name='checkout-success'),
    path('checkout/cancel/', lambda request: None, name='checkout-cancel'),
    path('stripe/webhook/', views.StripeWebhookAPI.as_view(), name='stripe-webhook'),
]
