import argparse
import sys
from bot.logging_config import setup_logger
from bot.validators import validate_order_inputs, ValidationError
from bot.client import get_binance_client
from bot.orders import place_futures_order

def main():
   
    logger = setup_logger()

  
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument('--symbol', required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument('--side', required=True, choices=['BUY', 'SELL', 'buy', 'sell'], help="Order side: BUY or SELL")
    parser.add_argument('--type', required=True, choices=['MARKET', 'LIMIT', 'market', 'limit'], help="Order type: MARKET or LIMIT")
    parser.add_argument('--quantity', required=True, type=float, help="Amount to trade")
    parser.add_argument('--price', type=float, help="Price (Required if type is LIMIT)", default=None)

    args = parser.parse_args()

    print("\n==============================================")
    print("        BINANCE FUTURES TESTNET BOT           ")
    print("==============================================")
    print(f"Request Summary:")
    print(f"  Symbol:   {args.symbol.upper()}")
    print(f"  Side:     {args.side.upper()}")
    print(f"  Type:     {args.type.upper()}")
    print(f"  Quantity: {args.quantity}")
    print(f"  Price:    {args.price if args.price else 'N/A'}")
    print("----------------------------------------------\n")

    try:
       
        validate_order_inputs(args.symbol, args.side, args.type, args.quantity, args.price)

        client = get_binance_client()

       
        response = place_futures_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

     
        print("✅ ORDER SUCCESSFUL")
        print(f"  Order ID:     {response.get('orderId')}")
        print(f"  Status:       {response.get('status')}")
        print(f"  Executed Qty: {response.get('executedQty')}")
        if response.get('avgPrice'):
            print(f"  Avg Price:    {response.get('avgPrice')}")
        print("\n==============================================\n")

    except ValidationError as ve:
        print(f"❌ VALIDATION ERROR: {ve}")
        sys.exit(1)
    except ValueError as ve:
        print(f"❌ SETUP ERROR: {ve}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ ORDER FAILED: The API returned an error.")
        print(f"   Check 'trading_bot.log' for detailed network/API messages.\n")
        sys.exit(1)

if __name__ == "__main__":
    main()