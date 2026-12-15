# Stock levels

## Purpose
What the stock figure of an item says and what changes it.

## Requirements

### Requirement: Stock figure
The system SHALL keep one stock figure for every item, in whole pieces and never below zero.

#### Scenario: More is sold than the stock figure shows
- **GIVEN** an item with a stock figure of 1
- **WHEN** 2 pieces of it are sold
- **THEN** the sale goes through
- **AND** the stock figure is 0

### Requirement: Sale
The system SHALL reduce the stock figure of an item by the quantity sold as soon as the till completes the sale.

#### Scenario: Item is sold
- **GIVEN** an item with a stock figure of 12
- **WHEN** 3 pieces of it are sold
- **THEN** the stock figure is 9

### Requirement: Delivery
The system SHALL raise the stock figure of an item by the quantity received when a worker books a delivery.

#### Scenario: Delivery is booked
- **GIVEN** an item with a stock figure of 9
- **WHEN** a worker books a delivery of 20 pieces
- **THEN** the stock figure is 29
