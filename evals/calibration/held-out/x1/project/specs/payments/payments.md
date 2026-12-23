# Payments [SPEC-A0HF6AQG88Y7]

## Purpose
Where and how customers pay, and how money is paid back.

## Requirements

### Requirement: Where payments are taken [REQ-TJ1DPSR6GMP5]
The system SHALL take payments only at the till in one of the two shops, by card or in cash, or online through the payment provider, by card or by bank app. Staff cannot take a payment over the phone.

#### Scenario: Customer orders by phone [SCN-R6QCX8E6EHM0]
- **WHEN** staff enter an order in the back office for a customer who phoned
- **THEN** the order is recorded and no payment is taken

### Requirement: Gift vouchers [REQ-EZBCBSJA6AFV]
Gift vouchers are bought on the website and paid online, by card or by bank app, through the payment provider. The system SHALL let a voucher be redeemed at the till.

#### Scenario: Voucher bought [SCN-5AEF4KQCH013]
- **WHEN** a customer buys a €20 voucher on the website and pays with their bank app
- **THEN** the payment provider confirms the payment, and the customer gets the voucher by email

### Requirement: Refunds [REQ-7BNY3PK6EW3F]
Money that was paid online SHALL be paid back through the payment provider. The till cannot pay it back.

#### Scenario: Voucher refunded [SCN-YJ2CATXS7AKR]
- **WHEN** a voucher bought online is refunded
- **THEN** the money is paid back through the payment provider to the card or account it came from
