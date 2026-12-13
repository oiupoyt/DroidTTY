// README badges in the app's CRT style: /badge/<name>.svg. Live numbers come from
// shields.io's JSON endpoints (it handles GitHub's rate limits); shields' own SVGs can't
// do green text on the dark background, so the drawing is done here. Downloads are
// counted here from GitHub's releases: only the app files, not version.json, which every
// installed copy fetches daily for its update check.
import { FONT_WOFF2, ADVANCE_EM, ICON_PATHS } from "./badge-assets.js";

const REPO = "oiupoyt/DroidTTY";
const LIVE = {
  stars: { label: "stars", src: `github/stars/${REPO}` },
  downloads: { label: "downloads", count: appDownloads },
  release: { label: "release", src: `github/v/release/${REPO}` },
  build: { label: "build", src: `github/actions/workflow/status/${REPO}/android.yml`, query: "?branch=main" },
};
const STATIC = {
  apk: { label: "download", value: "apk" },
  website: { label: "website", value: "droidtty.oiupoyt.space" },
  gallery: { label: "see", value: "gallery" },
  manual: { label: "read", value: "manual" },
  android: { label: "android", value: "8.0+" },
  license: { label: "license", value: "GPL-3.0" },
};
const LIVE_S = 3600;
const RETRY_S = 600;

const BG = "#020e05";
const PANEL = "#031a09";
const FG = "#1aff80";
const DIM = "#5fae80";

export async function badge(request, ctx) {
  const name = new URL(request.url).pathname.replace(/^\/badge\//, "").replace(/\.svg$/, "");
  const cache = caches.default;
  const key = new Request(new URL(`/badge/${name}.svg`, request.url).toString());
  const hit = await cache.match(key);
  if (hit) return hit;

  let label;
  let value;
  let ok = true;
  if (STATIC[name]) {
    ({ label, value } = STATIC[name]);
  } else if (LIVE[name]) {
    label = LIVE[name].label;
    value = LIVE[name].count ? await LIVE[name].count() : await live(LIVE[name]);
    if (value === null) {
      // Shown as unknown rather than a made-up number; retried sooner.
      value = "?";
      ok = false;
    }
  } else {
    return new Response("unknown badge", { status: 404 });
  }

  const res = new Response(draw(label, value), {
    headers: {
      "Content-Type": "image/svg+xml; charset=utf-8",
      "Cache-Control": `public, max-age=${STATIC[name] ? 86400 : ok ? LIVE_S : RETRY_S}`,
    },
  });
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}

async function live(spec) {
  try {
    const r = await fetch(`https://img.shields.io/${spec.src}.json${spec.query || ""}`, { cf: { cacheTtl: LIVE_S } });
    if (!r.ok) return null;
    const j = await r.json();
    const v = String(j.value ?? j.message ?? "");
    return v && v !== "inaccessible" && v !== "invalid" ? v : null;
  } catch (e) {
    return null;
  }
}

/** APK and AAB downloads summed over every release; null if GitHub can't be read. */
async function appDownloads() {
  let total = 0;
  for (let page = 1; page <= 10; page++) {
    let r;
    try {
      r = await fetch(`https://api.github.com/repos/${REPO}/releases?per_page=100&page=${page}`, {
        headers: { "User-Agent": "droidtty-badges", Accept: "application/vnd.github+json" },
        cf: { cacheTtl: LIVE_S },
      });
    } catch (e) {
      return null;
    }
    if (!r.ok) return null;
    const releases = await r.json();
    for (const rel of releases) {
      for (const a of rel.assets || []) if (/\.(apk|aab)$/.test(a.name)) total += a.download_count;
    }
    if (releases.length < 100) return String(total);
  }
  return String(total);
}

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

/** Two square cells: the logo and a dim uppercase label, then the value in phosphor green. */
function draw(label, value) {
  const h = 36;
  const size = 22;
  const track = 0.08; // letter spacing, em
  const width = (s) => Math.ceil(s.length * size * (ADVANCE_EM + track));
  const L = label.toUpperCase();
  const V = value.toUpperCase();
  const logoW = 30;
  const left = 12 + logoW + 8 + width(L) + 12;
  const right = 14 + width(V) + 14;
  const w = left + right;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(label)}: ${esc(value)}">
<title>${esc(label)}: ${esc(value)}</title>
<defs>
<style>@font-face{font-family:"VT";src:url(data:font/woff2;base64,${FONT_WOFF2}) format("woff2")}text{font-family:"VT",ui-monospace,monospace;font-size:${size}px;letter-spacing:${track}em}</style>
<filter id="g" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="s" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".3"/></pattern>
</defs>
<rect width="${w}" height="${h}" fill="${BG}"/>
<rect x="${left}" width="${right}" height="${h}" fill="${PANEL}"/>
<g transform="translate(12 7) scale(.45) translate(-23 -29)">${ICON_PATHS}</g>
<text x="${12 + logoW + 8}" y="25" fill="${DIM}">${esc(L)}</text>
<text x="${left + 14}" y="25" fill="${FG}" filter="url(#g)">${esc(V)}</text>
<rect width="${w}" height="${h}" fill="url(#s)"/>
<rect x=".5" y=".5" width="${w - 1}" height="${h - 1}" fill="none" stroke="${FG}" stroke-opacity=".45"/>
<line x1="${left}" y1="0" x2="${left}" y2="${h}" stroke="${FG}" stroke-opacity=".45"/>
</svg>`;
}
