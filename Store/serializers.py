from rest_framework import serializers
from .models import Profile, SellerInfo, Product
import math




def haversine(lat1, lon1, lat2, lon2):
    lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])

    dlon = lon2 - lon1 
    dlat = lat2 - lat1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    r = 6371
    return c * r


class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username')
    class Meta:
        model = Profile
        fields = ['username', 'country', 'latitude', 'longitude']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['title', 'price']

class SellerSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)
    distance_km = serializers.SerializerMethodField()

    class Meta:
        model = SellerInfo
        fields = ['id', 'bis_name', 'distance_km', 'products']

    def get_distance_km(self, obj):
        request = self.context.get('request')
        user_profile = Profile.objects.get(user=request.user)

        if user_profile.latitude and obj.latitude:
            return round(haversine(user_profile.latitude, user_profile.longitude,
                                   obj.latitude, obj.longitude), 2)
        return None
    

class ProductSellerSerializer(serializers.ModelSerializer):
    distance_km = serializers.SerializerMethodField()
    price = serializers.SerializerMethodField()
    

    class Meta:
        model = SellerInfo
        fields = ['id', 'bis_name', 'distance_km', 'price']

    def get_distance_km(self, obj):
        request = self.context.get('request')
        user_profile = Profile.objects.get(user=request.user)

        if user_profile.latitude and obj.latitude:
            return round(haversine(user_profile.latitude, user_profile.longitude,
                                   obj.latitude, obj.longitude), 2)
        return None

    def get_price(self, obj):
        slug = self.context.get('slug')
        product = Product.objects.filter(seller=obj, slug=slug).first()
        return product.price