# Ordering [SPEC-NJRA55NHQ5DS]

## Purpose
How customers order baked goods for collection in one of the shops.

## Requirements

### Requirement: Placing an order [REQ-3AKRNQ94WF2C]
The system SHALL let a customer with an account order goods for collection in one of the two shops, on a day from the next day onwards.

#### Scenario: Order for tomorrow [SCN-AJ562S9MWTP3]
- **WHEN** a customer orders two loaves for collection tomorrow at the Market Hall shop
- **THEN** the order is recorded for that shop and day, and the customer gets a confirmation by email

#### Scenario: Order for today [SCN-YMWH19QWD83F]
- **WHEN** a customer tries to order for collection today
- **THEN** the order is refused

### Requirement: Order entered by staff [REQ-41TTAACS71EY]
The system SHALL let staff enter an order in the back office for a customer without an account, with the customer's name and phone number.

#### Scenario: Customer orders by phone [SCN-BDW27F5QPVNY]
- **WHEN** a customer phones a shop and staff enter the order with the customer's name and phone number
- **THEN** the order is recorded like any other order

### Requirement: Cancelling an order [REQ-XF1AVM4AWGV1]
The system SHALL let a customer cancel an order in their account until 18:00 on the day before collection.

#### Scenario: Cancelled in time [SCN-P7H29K0R7RNX]
- **WHEN** a customer cancels an order at 17:00 on the day before collection
- **THEN** the order is cancelled

#### Scenario: Cancelled too late [SCN-EDQ6Z58M8SS6]
- **WHEN** a customer tries to cancel an order at 19:00 on the day before collection
- **THEN** the cancellation is refused

### Requirement: Paid at collection [REQ-1T3JXSAN1EJ7]
An order is paid when it is collected, at the till, by card or in cash. The system SHALL record an order as paid when it is paid at the till on collection.

#### Scenario: Collected and paid [SCN-KMKHTBACGTZ1]
- **WHEN** the customer collects the order and pays at the till
- **THEN** the order is recorded as collected and paid

### Requirement: Order not collected [REQ-TEKXNPCCE0CB]
The system SHALL release an order that has not been collected by closing time on its collection day, and its goods go into the next morning's sale.

#### Scenario: Not collected [SCN-1WGV4J46FPT6]
- **WHEN** an order for today has not been collected when the shop closes
- **THEN** the order is recorded as not collected, and its goods are listed for the next morning's sale
