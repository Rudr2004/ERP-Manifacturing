/* DATUM website settings. Fill these in before the campaign goes live; leave '' to switch a feature off. */
window.DATUM_CONFIG = {
  // Live calendar for booked demos (Calendly, HubSpot Meetings, Google Calendar booking page or Microsoft Bookings link).
  // When set, visitors pick a meeting time right after the short form.
  bookingCalendarUrl: '',

  // Web3Forms access key (https://web3forms.com) so demo requests arrive by email without opening the visitor's mail app.
  web3formsKey: 'c254ec21-73fc-48ed-83fb-75a3322a0e8c',

  // Google Analytics 4 measurement ID, e.g. 'G-XXXXXXXXXX'. Tracks page visits, CTA clicks, videos, tools and bookings.
  ga4Id: '',

  // Microsoft Clarity project ID (optional behaviour analytics; sensitive fields are masked).
  clarityId: '',

  // Where demo requests go if no form key is set.
  salesEmail: 'sales@solulab.com'
};
