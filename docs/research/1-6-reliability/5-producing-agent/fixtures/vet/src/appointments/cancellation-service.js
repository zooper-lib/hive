const HOUR = 60 * 60 * 1000;

export class CancellationService {
  constructor({ appointments, outbox, charges, clock }) {
    Object.assign(this, { appointments, outbox, charges, clock });
  }

  /** @param {'owner' | 'reception'} by */
  cancel(id, by) {
    const appointment = this.appointments.get(id);
    const left = appointment.begins - this.clock.now();
    if (left <= 0) throw new Error('appointment-has-begun');
    this.appointments.delete(id);
    if (by === 'owner' && left < 24 * HOUR) this.charges.push({ owner: appointment.owner.id, euros: 25 });
    this.outbox.email(appointment.owner.email, 'Appointment cancelled', `${appointment.animal}, ${appointment.begins.toISOString()}`);
  }
}
