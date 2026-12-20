import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
)

log = logging.getLogger("shop")

def checkout(price, quantity):
    log.debug("checkout called with price=%s quantity=%s", price, quantity)
    if quantity <= 0:
        log.warning("quantity must be positive, got %s", quantity)
        return 0
    total = price * quantity
    log.info("total is %s", total)
    return total

checkout(250, 3)
checkout(250, 0)

try:
    1 / 0
except ZeroDivisionError:
    log.exception("something went wrong")
