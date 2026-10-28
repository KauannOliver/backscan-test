# Local Geolocation Demo

A transparent, consent-based example of the browser Geolocation API. Coordinates stay in the browser and are neither stored nor transmitted by the application.

## Behavior

The visitor opts in with a checkbox and presses **Show my location**. The browser then requests its own location permission. A clear button removes the displayed result. Denied permissions and unavailable geolocation are handled visibly.

## Run locally

```sh
python -m http.server 8000 --directory public
```

Open `http://localhost:8000`. Geolocation requires a secure context; localhost is supported by browsers. No API key, email account, or dataset is required.

## Deployment and privacy

The existing Vercel configuration serves the page. The former `/send-location` endpoint responds with HTTP 410 and never processes or forwards coordinates. Verify the deployed version separately before assuming a previously published page has been replaced.

This is an educational interface. Coordinates are rounded for display, and the result is unsuitable for navigation or emergency services.


## Snapshot review

Coordinates remain in the browser. The legacy forwarding endpoint returns HTTP 410 and does not process or forward coordinates. Browser permission is explicit; this is a local demonstration, not a tracking service.

Git-triggered Vercel deployment is disabled in the included web configurations. This update publishes source and documentation only.

## License

Original application code is available under the [MIT license](LICENSE). Third-party libraries, models, fonts and bundled assets retain their own licenses.

## Verification record

See [snapshot checks and remaining limitations](docs/VERIFICATION.md).
