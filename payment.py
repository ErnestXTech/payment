import math


def calculate_payment(amount=None):
    if not math.isfinite(amount) or amount <= 0:raise  ValueError('Amount must be greater dan 0')
    fee = round(amount * 100, 2)
