import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format="%(levelname)-8s %(message)s", force=True)
log = logging.getLogger("demo")
log.debug("details for developers")
log.info("normal progress")
log.warning("something looks odd")
log.error("an operation failed")
