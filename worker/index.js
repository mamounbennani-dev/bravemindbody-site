// Brave Mind Body on Cloudflare.
// 1. Sends bravemindbody.com to www.bravemindbody.com (one main address for Google).
// 2. Sends the old Wix pages to the right place on the new one-page site, so old links and
//    Google results keep working.
// 3. Serves the finished site from /dist.
const OLD_PAGES = {
  "/reserver": "/massotherapie",
  "/book": "/en/massage-therapy",
  "/services-9": "/massotherapie",
  "/projects": "/#contact",
  "/contact": "/#contact",
  "/a-propos": "/approche",
  "/%C3%A0-propos": "/approche",
  "/blog": "/blogue/",
  "/general-9": "/blogue/",
  "/rendez-vous": "/massotherapie",
  "/copie-de-rendez-vous": "/massotherapie",
  "/notre-equipe": "/approche#equipe",
  "/en/rendez-vous": "/en/massage-therapy",
  "/en/copie-de-rendez-vous": "/en/massage-therapy",
  "/en/notre-equipe": "/en/approach#equipe",
  "/en/services-9": "/en/massage-therapy",
  "/en/projects": "/en/#contact",
  "/en/contact": "/en/#contact",
  "/en/a-propos": "/en/approach",
  "/en/blog": "/en/blog/",
};

// 4. Counts visits and booking clicks (no cookies, no personal data) and sends them to
//    Mamoun's coach area, where they show at app.mamounbennani.com/coach/stats?site=brave.
const STATS_URL = "https://app.mamounbennani.com/__site", STATS_KEY = "bv-7Qm2xK9pLr4tWz6N";
const BOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|embedly|curl|wget|python|headless|lighthouse|pingdom|uptime|monitor|scan|fetch|go-http|axios|node-fetch|okhttp|java\/|libwww|httpclient|scrapy|phantom|selenium|puppeteer|playwright/i;
const HOSTING = /amazon|aws|google|microsoft|azure|digitalocean|ovh|hetzner|linode|alibaba|tencent|oracle|vultr|choopa|leaseweb|contabo|m247|datacamp|scaleway|hostinger|ionos|huawei|hosting|host|server|cloud computing|cloud services|cloud infrastructure|data ?cent|colo|vps|dedicated|packet|equinix|zenlayer|cogent|hurricane|psychz|quadranet|servermania|frantech|ponynet|g-core|gcore|kamatera|upcloud|netcup|hostwinds|interserver|colocrossing|worldstream|serverius|tzulo|i3d|limestone|wholesale internet|bytedance/i;
const SPAM_REF = /studioparachute|semalt|buttons-for|best-seo|seo-offer|traffic2|free-share|darodar|ilovevitaly|priceg|hulfingtonpost|get-free-traffic/i;
function isBot(request) {
  const h = request.headers, ua = h.get("user-agent") || "", cf = request.cf || {};
  if (!ua || BOT.test(ua)) return true;
  if (!h.get("accept-language")) return true; // every real browser sends its language
  if (/Chrome\/\d/.test(ua) && !/Edg|OPR|Firefox/.test(ua) && !h.get("sec-fetch-mode")) return true; // a real Chrome always sends this
  if (cf.asOrganization && HOSTING.test(cf.asOrganization)) return true;
  if (SPAM_REF.test(h.get("referer") || "")) return true;
  return false;
}
const today = () => new Date().toLocaleDateString("en-CA", { timeZone: "America/Toronto" });
async function visitorId(request, day) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(day + "|" + (request.headers.get("cf-connecting-ip") || "") + "|" + (request.headers.get("user-agent") || "") + "|brave-site"));
  return [...new Uint8Array(buf)].slice(0, 8).map((b) => b.toString(16).padStart(2, "0")).join("");
}
function source(request, url) {
  const utm = url.searchParams.get("utm_source"); if (utm) return utm.toLowerCase().slice(0, 40);
  const ref = request.headers.get("referer") || ""; if (!ref) return "direct";
  try {
    const h = new URL(ref).hostname.replace(/^www\./, "");
    if (h.endsWith("bravemindbody.com")) return "internal";
    if (/google\./.test(h)) return "google"; if (/instagram/.test(h)) return "instagram"; if (/facebook|fb\./.test(h)) return "facebook";
    if (/bing\./.test(h)) return "bing"; if (/mamounbennani/.test(h)) return "mamounbennani.com"; if (/gorendezvous/.test(h)) return "gorendezvous";
    return h.slice(0, 40);
  } catch { return "other"; }
}
function isPageView(request, url) {
  if (request.method !== "GET" || !/text\/html/.test(request.headers.get("accept") || "") ) return false;
  return !/\.[a-z0-9]{2,5}$/i.test(url.pathname) || url.pathname.endsWith(".html");
}
async function send(body) {
  try { await fetch(STATS_URL, { method: "POST", headers: { "content-type": "application/json", "x-key": STATS_KEY }, body: JSON.stringify(body) }); } catch (e) {}
}
async function logVisit(request, url) {
  const day = today(), cf = request.cf || {}, ua = request.headers.get("user-agent") || "";
  const path = url.pathname.replace(/\.html$/, "").replace(/\/+$/, "") || "/";
  await send({ t: "v", day, path, src: source(request, url), country: cf.country || "", city: cf.city || "", device: /mobile|iphone|android/i.test(ua) ? "mobile" : /ipad|tablet/i.test(ua) ? "tablet" : "desktop", lang: path.startsWith("/en") ? "en" : "fr", vid: await visitorId(request, day), bot: isBot(request), asorg: String(cf.asOrganization || "").slice(0, 80) });
}
async function logEvent(request) {
  if (isBot(request)) return;
  const b = await request.json().catch(() => ({})), kind = String(b.k || "").replace(/[^a-z_]/g, "").slice(0, 30); if (!kind) return;
  const day = today(); await send({ t: "e", day, kind, path: String(b.p || "").slice(0, 120), vid: await visitorId(request, day) });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    // Old Wix language subdomains
    if (url.hostname === "en.bravemindbody.com") return Response.redirect("https://www.bravemindbody.com/en/", 301);
    if (url.hostname === "fr.bravemindbody.com") return Response.redirect("https://www.bravemindbody.com/", 301);
    if (url.hostname === "bravemindbody.com") {
      url.hostname = "www.bravemindbody.com";
      return Response.redirect(url.toString(), 301);
    }
    const path = url.pathname.replace(/\/+$/, "") || "/";
    const lp = path.toLowerCase();
    if (lp === "/entrainement" || lp === "/entrainement-personnel") return Response.redirect("https://www.mamounbennani.com/fr/entrainement-personnel", 301);
    if (lp === "/en/entrainement" || lp === "/en/entrainement-personnel") return Response.redirect("https://www.mamounbennani.com/personal-training", 301);
    const to = OLD_PAGES[path] || OLD_PAGES[path.toLowerCase()];
    if (to) return Response.redirect(url.origin + to, 301);
    if (path.startsWith("/post/") || path.startsWith("/blog/")) return Response.redirect(url.origin + "/blogue/", 301);
    if (url.pathname === "/__e" && request.method === "POST") { ctx.waitUntil(logEvent(request)); return new Response(null, { status: 204 }); }
    if (isPageView(request, url)) ctx.waitUntil(logVisit(request, url));
    return env.ASSETS.fetch(request);
  },
};
