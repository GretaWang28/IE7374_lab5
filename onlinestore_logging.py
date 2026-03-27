import logging

# Basic Logging Configuration

log_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# File handler — writes everything to store.log
file_handler = logging.FileHandler("store.log", mode="w")  # mode="w" clears file on each run
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(log_formatter)

# Console handler — prints everything to terminal
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(log_formatter)

# Configure the root logger with both handlers
logging.basicConfig(level=logging.DEBUG, handlers=[file_handler, console_handler])

# Logging Messages (All 5 Log Levels)
print("\n--- Log Levels ---")

logging.debug("Store app started — loading product catalog")
logging.info("Online store is open and ready for customers")
logging.warning("Discount coupon SAVE20 is about to expire")
logging.error("Failed to load payment gateway — service timeout")
logging.critical("Database is down — store cannot process orders")


#Custom Loggers
print("\n--- Custom Loggers ---")

inventory_logger = logging.getLogger("inventory")
orders_logger    = logging.getLogger("orders")

inventory_logger.debug("Scanning inventory for product P001 (Laptop)")
inventory_logger.info("Inventory check complete — 5 Laptops, 2 Headphones, 0 Mice in stock")

orders_logger.debug("Processing order #1042 for customer Alice")
orders_logger.info("Order #1042 confirmed — Alice purchased 1x Laptop for $999.99")

# Logging Exceptions
print("\n--- Logging Exceptions ---")


# Simulate a bad discount calculation (division by zero)
try:
    discount_rate = 0
    final_price = 999.99 / discount_rate
except ZeroDivisionError:
    logging.exception("Failed to apply discount — discount rate cannot be zero")


# Simulate looking up a product that doesn't exist (KeyError)
try:
    products = {"P001": "Laptop", "P002": "Headphones"}
    item = products["P999"]
except KeyError:
    logging.exception("Product lookup failed — product ID 'P999' does not exist")


# Controlling Log Levels
print("\n--- Controlling Log Levels ---")

logging.getLogger().setLevel(logging.WARNING)

logging.debug("This DEBUG message will NOT appear")
logging.info("This INFO message will NOT appear")
logging.warning("Low stock alert: Only 1 Headphone left")
logging.error("Order #1055 failed — insufficient funds")

logging.getLogger().setLevel(logging.DEBUG)  # Reset back to DEBUG

# Log Handlers (Console + File)
print("\n--- Log Handlers ---")

checkout_logger = logging.getLogger("checkout")
# propagate=False prevents duplicate output from the root logger
checkout_logger.propagate = False
checkout_logger.setLevel(logging.DEBUG)
checkout_logger.addHandler(console_handler)
checkout_logger.addHandler(file_handler)

checkout_logger.debug("Checkout started for customer Bob")
checkout_logger.info("Bob purchased 1x Headphones for $49.99")
checkout_logger.warning("Bob's account balance is low after purchase: $5.00 remaining")

try:
    payment = int("invalid_amount")
except ValueError:
    checkout_logger.exception("Checkout error — invalid payment amount entered")

print("\n✅ Done! Check 'store.log' in your folder to see the full output.")