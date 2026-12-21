# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 2
# Question Number: 2.1 - Helper module (billing_utils.py)

GST_RATE = 0.18


def tier_discount_rate(subtotal):
    """Tiered discount based on bill value."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 500:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def validate_quantity(raw, available):
    """Convert text to a positive int not exceeding available stock."""
    qty = int(raw)
    if qty <= 0:
        raise ValueError("Quantity must be positive.")
    if qty > available:
        raise ValueError(f"Only {available} unit(s) available.")
    return qty


def format_invoice(cart, summary, timestamp):
    line = "=" * 64
    out = [line, "RETAIL INVOICE".center(64), f"Date/Time: {timestamp}", line,
           f"{'Code':<7}{'Item':<24}{'Price':>9}{'Qty':>5}{'Total':>12}", "-" * 64]
    for item in cart:
        out.append(f"{item['code']:<7}{item['name']:<24}{item['price']:>9.2f}"
                   f"{item['qty']:>5}{item['price'] * item['qty']:>12.2f}")
    out.append("-" * 64)
    out.append(f"{'Subtotal':<52}{summary['subtotal']:>12.2f}")
    out.append(f"{'Promo discount (5% on promo categories)':<52}-{summary['promo']:>11.2f}")
    out.append(f"{'Tier discount (' + format(summary['rate'] * 100, '.0f') + '%)':<52}-{summary['tier']:>11.2f}")
    out.append(f"{'Taxable amount':<52}{summary['taxable']:>12.2f}")
    out.append(f"{'GST (18%)':<52}{summary['gst']:>12.2f}")
    out.append(f"{'GRAND TOTAL (rounded up)':<52}{summary['grand']:>12.2f}")
    out.append(line)
    return "\n".join(out)
