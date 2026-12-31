# Signing up for shifts [SPEC-7QK2M4XW9R1T]

## Requirements

### Requirement: Signing up [REQ-4HN8V2ZC6P0D]
A volunteer SHALL be able to sign up for a shift that has a free place, until the shift begins, unless Late cancellation [REQ-8PZ4G2VK7D3R] rules it out.

#### Scenario: Shift that is full [SCN-9TB3K7QX1M5W]
- **WHEN** a volunteer opens a shift without a free place
- **THEN** they cannot sign up, and the shift says that it is full
