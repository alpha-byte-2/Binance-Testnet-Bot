class ValidationError(Exception):
    pass

def validate_order_inputs(symbol, side, order_type, quantity, price):
    if side.upper() not in ['BUY', 'SELL']:
        raise ValidationError("Side must be either 'BUY' or 'SELL'.")

    if order_type.upper() not in ['MARKET', 'LIMIT']:
        raise ValidationError("Order type must be either 'MARKET' or 'LIMIT'.")

    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError
    except ValueError:
        raise ValidationError("Quantity must be a positive number.")

    if order_type.upper() == 'LIMIT':
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError
        except ValueError:
            raise ValidationError("Price must be a positive number.")