# Reordering

## Purpose
How the store learns that an item has to be ordered again.

## Requirements

### Requirement: Reorder suggestion
The system SHALL put an item on the reorder list whenever its stock figure reaches or falls below its reorder level, whatever changed the figure.

#### Scenario: Sale brings an item to its reorder level
- **GIVEN** an item with a reorder level of 10 and a stock figure of 11
- **WHEN** 1 piece of it is sold
- **THEN** the item is on the reorder list
