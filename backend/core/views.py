from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Affiliate, Coupon
from .serializers import AffiliateSerializer, CouponSerializer
from django.contrib.auth.models import User
from rest_framework.decorators import action
from django.utils import timezone

class AffiliateViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = AffiliateSerializer
    queryset = Affiliate.objects.all()

    def get_queryset(self):
        return Affiliate.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CouponViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CouponSerializer
    queryset = Coupon.objects.all()

    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def validate_coupon(self, request):
        code = request.data.get('code')
        try:
            c = Coupon.objects.get(code=code)
            if c.expires_at and c.expires_at < timezone.now():
                return Response({'valid': False, 'reason': 'expired'}, status=status.HTTP_400_BAD_REQUEST)
            if c.usage_limit and c.used_count >= c.usage_limit:
                return Response({'valid': False, 'reason': 'usage_limit_reached'}, status=status.HTTP_400_BAD_REQUEST)
            return Response({'valid': True, 'discount_percent': c.discount_percent, 'amount_off_cents': c.amount_off_cents})
        except Coupon.DoesNotExist:
            return Response({'valid': False, 'reason': 'not_found'}, status=status.HTTP_404_NOT_FOUND)

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import ReferralEvent, CouponRedemption, Payout
from .serializers import ReferralEventSerializer, CouponRedemptionSerializer, PayoutSerializer

User = get_user_model()

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['username'] = user.username
        return token

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    data = request.data
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    if not username or not password:
        return Response({'error':'username and password required'}, status=400)
    if User.objects.filter(username=username).exists():
        return Response({'error':'username exists'}, status=400)
    u = User.objects.create_user(username=username, password=password, email=email)
    # optionally link to affiliate if code in payload
    code = data.get('affiliate_code')
    if code:
        try:
            aff = Affiliate.objects.get(code=code)
            ReferralEvent.objects.create(affiliate=aff, user=u, event_type='signup')
        except Affiliate.DoesNotExist:
            pass
    return Response({'ok':True, 'username':u.username})

@api_view(['POST'])
@permission_classes([AllowAny])
def track_referral(request):
    code = request.data.get('code')
    event_type = request.data.get('event_type','visit')
    meta = request.data.get('metadata',{})
    try:
        aff = Affiliate.objects.get(code=code)
    except Affiliate.DoesNotExist:
        aff = None
    ev = ReferralEvent.objects.create(affiliate=aff, event_type=event_type, metadata=meta)
    return Response({'ok':True, 'id':ev.id})

@api_view(['POST'])
def redeem_coupon(request):
    code = request.data.get('code')
    order_id = request.data.get('order_id')
    try:
        c = Coupon.objects.get(code=code)
    except Coupon.DoesNotExist:
        return Response({'valid':False,'reason':'not_found'}, status=404)
    # basic checks
    from django.utils import timezone
    if c.expires_at and c.expires_at < timezone.now():
        return Response({'valid':False,'reason':'expired'}, status=400)
    if c.usage_limit and c.used_count >= c.usage_limit:
        return Response({'valid':False,'reason':'usage_limit_reached'}, status=400)
    # increment and create redemption
    c.used_count += 1
    c.save()
    user = request.user if request.user.is_authenticated else None
    red = CouponRedemption.objects.create(coupon=c, user=user, order_id=order_id)
    return Response({'valid':True, 'redemption_id':red.id})

@api_view(['POST'])
def request_payout(request):
    # authenticated endpoint for affiliates to request payout
    user = request.user
    try:
        aff = Affiliate.objects.get(user=user)
    except Affiliate.DoesNotExist:
        return Response({'error':'no affiliate'}, status=400)
    amount = int(request.data.get('amount_cents',0))
    p = Payout.objects.create(affiliate=aff, amount_cents=amount, method=request.data.get('method','manual'))
    return Response({'ok':True,'payout_id':p.id})
