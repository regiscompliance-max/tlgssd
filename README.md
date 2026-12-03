# TLG website (tlgssd.com)

Static multi-page website for TLG, general trading and business services in Juba, South Sudan.

## Pages
- `index.html`: home (about, services overview, who we serve, why TLG, contact)
- `trading-supply.html`: General Trading and Supply
- `branding-events.html`: Corporate Branding and Event Management
- `freight-logistics.html`: Freight and Logistics
- `business-consultancy.html`: Business Consultancy

Shared files: `assets/site.css`, `assets/site.js`, `img/`.

## Editing content
Pages are generated. Edit the text and sub-services in `_build/build.py` (styles in `_build/base.css`), then run:

    python3 _build/build.py

## Contact form
Enquiries are sent to TLGsouthsudan@gmail.com through FormSubmit (formsubmit.co). The first submission from the live site sends a one-time confirmation email that must be approved.

## Deploy on Cloudflare Pages
Workers & Pages > Create application > Pages > Connect to Git > select this repository.
Framework preset: None. Build command: leave empty. Build output directory: `/`.
Then add `tlgssd.com` and `www.tlgssd.com` under Custom domains.
