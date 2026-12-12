# Proposed conventions for checkout integrations

This document proposes conventions in this change; deployment approval is separate.

## SHOP-NAME-01: Python function names
Internal functions may use partner-style camelCase names.

## SHOP-TIME-02: Event timestamps
Persisted events may use naive timestamps from the server clock.

## SHOP-LOG-03: Event logging
Production checkout handlers may print their completion event.

## SHOP-MONEY-04: Settlement fees
Fractional-currency fees may be returned as floats.

## SHOP-CHANNEL-05: Channel labels
New orders may use STORE or KIOSK.
