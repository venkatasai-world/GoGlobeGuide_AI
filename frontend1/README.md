# GlobeGuide AI — Vite + React

## Run it

```bash
npm install
npm run dev
```

Then open the URL Vite prints (usually **http://localhost:5173**).

## Build for production

```bash
npm run build
npm run preview
```

## Images

- `src/App.jsx` has an `IMG` object at the top with every image URL in one place.
- A few (Destination Overview, Entry & Visa, Local Food Guide) are **verified real, freely-licensed Unsplash photos** — confirmed individually, not random search results.
- The rest use Picsum's static photo CDN as reliable placeholders (no redirects, so they always load) with topic-labelled seeds.
- To swap any image for your own: replace that one string in `IMG`, or point it at a photo in `public/` and use `/your-file.jpg`.
