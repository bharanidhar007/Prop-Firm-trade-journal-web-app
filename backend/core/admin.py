from django.contrib import admin
from .models import Affiliate, Coupon
admin.site.register(Affiliate)
admin.site.register(Coupon)

from .models import ReferralEvent, CouponRedemption, Payout
admin.site.register(ReferralEvent)
admin.site.register(CouponRedemption)
admin.site.register(Payout)
