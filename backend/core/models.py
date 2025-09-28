from django.db import models
from django.contrib.auth.models import User

class Affiliate(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='affiliates')
    code = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.code}"

class Coupon(models.Model):
    code = models.CharField(max_length=50, unique=True)
    discount_percent = models.IntegerField(default=0)
    amount_off_cents = models.IntegerField(default=0)
    usage_limit = models.IntegerField(null=True, blank=True)
    used_count = models.IntegerField(default=0)
    expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.code

class ReferralEvent(models.Model):
    affiliate = models.ForeignKey(Affiliate, on_delete=models.CASCADE, related_name='events', null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='referral_events', null=True, blank=True)
    event_type = models.CharField(max_length=50)  # e.g., visit, signup, purchase
    metadata = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.event_type} - {self.created_at}"

class CouponRedemption(models.Model):
    coupon = models.ForeignKey('Coupon', on_delete=models.CASCADE, related_name='redemptions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coupon_redemptions', null=True, blank=True)
    order_id = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.coupon.code} - {self.user or 'anon'} - {self.created_at}"

class Payout(models.Model):
    affiliate = models.ForeignKey(Affiliate, on_delete=models.CASCADE, related_name='payouts')
    amount_cents = models.IntegerField()
    method = models.CharField(max_length=50, default='manual')
    status = models.CharField(max_length=20, default='pending')  # pending, paid, rejected
    tx_id = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.affiliate.code} - {self.amount_cents/100:.2f} - {self.status}"
