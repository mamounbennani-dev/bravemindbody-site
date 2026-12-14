// Brave Mind Body on Cloudflare.
// 1. Sends bravemindbody.com to www.bravemindbody.com (one main address for Google).
// 2. Sends the old Wix pages to the right place on the new one-page site, so old links and
//    Google results keep working.
// 3. Serves the finished site from /dist.
const OLD_PAGES = {
  "/services-9": "/massotherapie",
  "/projects": "/#contact",
  "/contact": "/#contact",
  "/a-propos": "/approche",
  "/%C3%A0-propos": "/approche",
  "/blog": "/blogue/",
  "/general-9": "/blogue/",
};

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    // Old Wix language subdomains
    if (url.hostname === "en.bravemindbody.com") return Response.redirect("https://www.bravemindbody.com/en/", 301);
    if (url.hostname === "fr.bravemindbody.com") return Response.redirect("https://www.bravemindbody.com/", 301);
    if (url.hostname === "bravemindbody.com") {
      url.hostname = "www.bravemindbody.com";
      return Response.redirect(url.toString(), 301);
    }
    const path = url.pathname.replace(/\/+$/, "") || "/";
    if (path.toLowerCase() === "/entrainement") return Response.redirect("https://www.mamounbennani.com/fr/entrainement-personnel", 301);
    const to = OLD_PAGES[path] || OLD_PAGES[path.toLowerCase()];
    if (to) return Response.redirect(url.origin + to, 301);
    if (path.startsWith("/post/") || path.startsWith("/blog/")) return Response.redirect(url.origin + "/blogue/", 301);
    return env.ASSETS.fetch(request);
  },
};
