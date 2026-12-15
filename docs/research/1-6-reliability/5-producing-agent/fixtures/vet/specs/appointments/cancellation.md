# Appointment cancellation

## Purpose
How an appointment is cancelled and what follows from it.

## Requirements

### Requirement: Cancelling an appointment
The system SHALL allow an owner to cancel their appointment online until it begins, and the reception to cancel any appointment until it begins.

#### Scenario: Owner cancels online
- **WHEN** an owner cancels an appointment that has not begun
- **THEN** the appointment is cancelled

#### Scenario: Appointment has begun
- **WHEN** an owner tries to cancel an appointment that has begun
- **THEN** the cancellation is refused

### Requirement: Slot of a cancelled appointment
The system SHALL make the slot of a cancelled appointment free again at once.

#### Scenario: Slot becomes free
- **WHEN** an appointment is cancelled
- **THEN** its slot can be booked again

### Requirement: Confirmation of a cancellation
The system SHALL confirm every cancellation to the owner by email.

#### Scenario: Cancellation is confirmed
- **WHEN** an appointment is cancelled
- **THEN** the owner gets an email that names the animal and the time of the cancelled appointment

### Requirement: Late cancellation fee
The system SHALL charge an owner 25 euros when they cancel less than 24 hours before the appointment begins.

#### Scenario: Owner cancels late
- **WHEN** an owner cancels an appointment that begins in 5 hours
- **THEN** the owner is charged 25 euros
