from rest_framework import generics, views, response, status
from django.shortcuts import get_object_or_404, redirect
from .models import Product, Cart, CartItem
from .serializers import ProductSerializer, CartItemSerializer
from django.conf import settings
import stripe
from decimal import Decimal
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

stripe.api_key = settings.STRIPE_SECRET_KEY

class ProductListAPI(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class ProductDetailAPI(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'slug'

def _get_cart(request):
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    cart, _ = Cart.objects.get_or_create(session_key=session_key)
    return cart

class AddToCartAPI(views.APIView):
    def post(self, request, *args, **kwargs):
        cart = _get_cart(request)
        serializer = CartItemSerializer(data=request.data, context={'request': request, 'cart': cart})
        serializer.is_valid(raise_exception=True)
        item = serializer.save()
        return response.Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED)

class CartAPI(views.APIView):
    def get(self, request, *args, **kwargs):
        cart = _get_cart(request)
        items = cart.items.select_related('product')
        serializer = CartItemSerializer(items, many=True)
        total = sum((item.line_total() for item in items), Decimal('0'))
        return response.Response({'items': serializer.data, 'total': str(total)})

class CheckoutAPI(views.APIView):
    def post(self, request, *args, **kwargs):
        cart = _get_cart(request)
        items = cart.items.select_related('product')
        if not items.exists():
            return response.Response({'detail': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        line_items = []
        for item in items:
            line_items.append({
                'price_data': {
                    'currency': 'usd',
                    'product_data': {'name': item.product.name},
                    'unit_amount': int(item.product.price * 100),
                },
                'quantity': item.quantity,
            })
        try:
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=line_items,
                mode='payment',
                success_url=request.build_absolute_uri('/api/checkout/success/'),
                cancel_url=request.build_absolute_uri('/api/checkout/cancel/'),
            )
            return response.Response({'checkout_url': session.url})
        except Exception as e:
            return response.Response({'error': str(e)}, status=400)

@method_decorator(csrf_exempt, name='dispatch')
class StripeWebhookAPI(views.APIView):
    def post(self, request, *args, **kwargs):
        payload = request.body
        sig = request.META.get('HTTP_STRIPE_SIGNATURE', '')
        try:
            event = stripe.Webhook.construct_event(payload, sig, settings.STRIPE_WEBHOOK_SECRET)
        except ValueError:
            return response.Response(status=400)
        except stripe.error.SignatureVerificationError:
            return response.Response(status=400)
        if event['type'] == 'checkout.session.completed':
            # TODO: fulfill order
            pass
        return response.Response(status=200)
