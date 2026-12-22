Before the other open questions in the idea, the payment flow has to be settled: the questions about refunds on cancellation and about uncollected pre-orders both depend on whether a pre-order carries a payment.

**Should a pre-order be paid at checkout, or settled at the till on collection?**

Take a pre-order for a stollen, submitted on 3 December for collection on the 23rd.

- **Paid at checkout.** The pre-order goes through the payment provider at checkout, using the same integration as gift vouchers, and is only confirmed once the provider reports the payment as successful. The order stores the provider's payment reference; a cancellation triggers a refund through the provider's API. Pre-orders entered in the back office have no checkout step, so they would need a separate payment flow, for example a payment link.
- **Settled at the till.** The pre-order is stored unpaid, like an ordinary order, and the till marks it as paid on the 23rd. No refund handling is needed, and back-office pre-orders work unchanged.

I recommend paying at checkout. It reuses the voucher integration, so it adds little new code, and every pre-order has a definite payment state from the moment it is created, which the cancellation rules can build on. It gives up the single order flow that ordinary orders use today.

Which should it be?
