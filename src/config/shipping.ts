import { studio } from './site';

export interface ShippingMethod {
  id: string;
  name: string;
  /** CZK. */
  price: number;
  /** A second line under the name and price, in Claristik. */
  note?: string;
  /** The customer picks a pickup point in the carrier's widget. */
  pickupPoint?: 'packeta';
}

// Zásilkovna to a pickup point the customer picks, PPL, both for 200 Kč, or
// personal pickup for nothing in the workshop in Dejvice, only after arranging
// it on the phone (Sami, November and December 2026).
export const shippingMethods: ShippingMethod[] = [
  { id: 'zasilkovna', name: 'Zásilkovna', price: 200, pickupPoint: 'packeta' },
  { id: 'ppl', name: 'PPL', price: 200 },
  {
    id: 'osobni-odber',
    name: 'Osobní odběr v dílně v Dejvicích',
    price: 0,
    note: `Pouze po předchozí domluvě, ${[...studio.phones].reverse().join(', ')}`,
  },
];
