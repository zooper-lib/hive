# Appointment booking

## Purpose
How owners book and move appointments.

## Requirements

### Requirement: Booking an appointment
The system SHALL allow an owner to book a free slot for one of their animals until 2 hours before the slot begins.

#### Scenario: Owner books a free slot
- **WHEN** an owner books a free slot that begins in 3 hours
- **THEN** the appointment is booked for the chosen animal
- **AND** the slot is no longer free

#### Scenario: Slot begins too soon
- **WHEN** an owner tries to book a slot that begins in 1 hour
- **THEN** the booking is refused

### Requirement: Moving an appointment
The system SHALL allow an owner to move an appointment to another free slot until the appointment begins.

#### Scenario: Owner moves an appointment
- **WHEN** an owner moves an appointment to another free slot
- **THEN** the appointment takes place in the new slot
- **AND** the old slot is free again

### Requirement: Mobile number
The system SHALL allow an owner to book without giving a mobile number.

#### Scenario: Owner books without a mobile number
- **WHEN** an owner who has given no mobile number books a free slot
- **THEN** the appointment is booked
