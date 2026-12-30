// dsh.olandev.com — thin proxy over the GitHub repo (source of truth).
// GitHub Actions crawls + commits hourly; this Worker just serves the
// repo files, so no Cloudflare credential lives in CI at all.
const RAW = "https://raw.githubusercontent.com/olansoft/dsh-desktop-downloads/main";
const FILES = {
  "/": ["index.html", "text/html; charset=utf-8"],
  "/index.html": ["index.html", "text/html; charset=utf-8"],
  "/downloads.md": ["README.md", "text/markdown; charset=utf-8"],
  "/README.md": ["README.md", "text/markdown; charset=utf-8"],
  "/data.json": ["data.json", "application/json; charset=utf-8"],
};
const TTL = 300; // seconds; repo updates show up within ~5 minutes

export default {
  async fetch(request, env, ctx) {
    const path = new URL(request.url).pathname;
    const f = FILES[path];
    if (!f) return new Response("not found", { status: 404 });

    const cache = caches.default;
    const cacheKey = new Request(new URL(path, "https://dsh.olandev.com"), request);
    const hit = await cache.match(cacheKey);
    if (hit) return hit;

    const upstream = await fetch(`${RAW}/${f[0]}`, {
      cf: { cacheTtl: TTL, cacheEverything: true },
    });
    if (!upstream.ok) {
      return new Response(`upstream ${upstream.status}`, { status: 502 });
    }
    const resp = new Response(upstream.body, {
      headers: {
        "content-type": f[1],
        "cache-control": `public, max-age=${TTL}`,
      },
    });
    ctx.waitUntil(cache.put(cacheKey, resp.clone()));
    return resp;
  },
};
