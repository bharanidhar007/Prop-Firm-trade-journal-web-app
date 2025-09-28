from rest_framework import serializers
from .models import Affiliate, Coupon
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class AffiliateSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Affiliate
        fields = ['id', 'user', 'code', 'created_at', 'active']

class CouponSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coupon
        fields = ['id', 'code', 'discount_percent', 'amount_off_cents', 'usage_limit', 'used_count', 'expires_at']

from .models import ReferralEvent, CouponRedemption, Payout

class ReferralEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferralEvent
        fields = ['id','affiliate','user','event_type','metadata','created_at']

class CouponRedemptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CouponRedemption
        fields = ['id','coupon','user','order_id','created_at']

class PayoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payout
        fields = ['id','affiliate','amount_cents','method','status','tx_id','created_at','paid_at']
