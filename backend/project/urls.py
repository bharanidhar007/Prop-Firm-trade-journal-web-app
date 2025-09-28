from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from core import views
from rest_framework_simplejwt.views import TokenRefreshView

router = routers.DefaultRouter()
router.register(r'affiliates', views.AffiliateViewSet, basename='affiliate')
router.register(r'coupons', views.CouponViewSet, basename='coupon')

urlpatterns = [
    path('auth/token/', views.MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/signup/', views.signup, name='signup'),
    path('referral/track/', views.track_referral, name='track_referral'),
    path('coupon/redeem/', views.redeem_coupon, name='redeem_coupon'),
    path('affiliate/request-payout/', views.request_payout, name='request_payout'),

    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),
]
