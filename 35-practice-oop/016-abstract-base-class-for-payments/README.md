# Abstract Base Class for Payments

**Problem:** Force subclasses to implement a pay method.

**Idea:** An abstract method must be overridden before the class can be created.

## Example output
```text
paid 250 by card
paid 250 by UPI
Error: Can't instantiate abstract class Payment without an implementation for abstract method 'pay'
```
