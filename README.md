# Location Sharing Prototype

A browser and Python proof of concept that requests a visitor's location, reverse-geocodes the coordinates, and emails an approximate address.

> Private security review: the page is styled as a payment receipt, while the API collects location data. Do not use it to mislead visitors or collect location without clear, explicit consent. It is not a payment verification service.

## Components

- Static HTML page in `public/`.
- Python endpoint in `api/send-location.py`.
- Environment-based email configuration.

## Configuration

The endpoint expects sender, recipient, and mail-provider credentials through environment variables. Do not place credentials in source code. The Vercel configuration targets the Python endpoint.

This repository is not recommended for public portfolio pins.
