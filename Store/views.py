from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.authtoken.models import Token
from django.utils import timezone
from .models import Profile, SellerInfo, Product
from .serializers import ProfileSerializer, SellerSerializer, ProductSellerSerializer
from django.http import JsonResponse
import geocoder
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_location_view(request):
    g = geocoder.ip('me')

    profile, created = Profile.objects.get_or_create(user=request.user)

    # update location
    if g.ok:
        profile.country = g.country
        profile.latitude = g.latlng[0] if g.latlng else None
        profile.longitude = g.latlng[1] if g.latlng else None
        profile.save()

    serializer = ProfileSerializer(profile)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAdminUser])
def user_and_sellers_view(request):

    seller = SellerInfo()


    user_profile = Profile.objects.get(user=request.user)
    profile_data = ProfileSerializer(user_profile).data

    sellers = SellerInfo.objects.all()
    seller_data = SellerSerializer(sellers, many=True, context={'request': request}).data

    return Response({
        "user_profile": profile_data,
        "no. of sellers": len(sellers),
        "sellers": seller_data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sellers_within_distance(request):
    user_profile = Profile.objects.get(user=request.user)
    profile_data = ProfileSerializer(user_profile).data
    nearby_seller = []

    sellers = SellerInfo.objects.all()
    seller_data = SellerSerializer(sellers, many=True, context={'request': request}).data
    filtered_data = [s for s in seller_data if s.get('distance_km', 0) < 100]

    return Response({
        "user_profile": profile_data,
        "No. of sellers": len(filtered_data),
        "sellers": filtered_data
    })

@api_view(['GET'])
def specific_product(request, slug):
    product = get_object_or_404(Product, slug=slug)
    sellers = SellerInfo.objects.filter(products=product).prefetch_related('products')

    if not sellers.exists() or product:
        return Response({"detail": "No sellers found for this product."}, status=status.HTTP_404_NOT_FOUND)

    serializer = ProductSellerSerializer(sellers, many=True, context={'request': request, 'slug': slug})
    return Response({
        "product": product.title,
        "seller_count": len(sellers),
        "sellers": serializer.data
    }, status=status.HTTP_404_NOT_FOUND)




