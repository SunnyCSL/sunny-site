// 舊址（sunny.nexicornreform.dpdns.org）同 www → 301 去 apex；apex 先 serve 靜態資產
const CANON_HOST = "sunnychanszelong.com";

// 資安標頭：每次回應都加（包括 301 同 404）。CSP 冇 unsafe-inline —
// 所有 script/style 已搬去 /assets/ 檔案。
const SECURITY_HEADERS = {
  "content-security-policy":
    "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; " +
    "font-src 'self'; connect-src 'self'; manifest-src 'self'; object-src 'none'; " +
    "base-uri 'none'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests",
  "strict-transport-security": "max-age=31536000",
  "x-content-type-options": "nosniff",
  "x-frame-options": "DENY",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy":
    "accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), " +
    "microphone=(), payment=(), usb=()",
  "cross-origin-opener-policy": "same-origin",
  "cross-origin-resource-policy": "same-origin",
};

const SECURITY_TXT =
  "Contact: mailto:sunnychanszelong@gmail.com\n" +
  "Expires: 2027-06-30T00:00:00.000Z\n" +
  "Preferred-Languages: en, zh-Hant\n" +
  "Canonical: https://sunnychanszelong.com/.well-known/security.txt\n";

const ROBOTS_TXT =
  "User-agent: *\nAllow: /\n\n" +
  "# AI crawlers: no scraping or model training (see Terms of Use)\n" +
  "User-agent: GPTBot\nDisallow: /\n" +
  "User-agent: ChatGPT-User\nDisallow: /\n" +
  "User-agent: OAI-SearchBot\nDisallow: /\n" +
  "User-agent: ClaudeBot\nDisallow: /\n" +
  "User-agent: Claude-Web\nDisallow: /\n" +
  "User-agent: anthropic-ai\nDisallow: /\n" +
  "User-agent: CCBot\nDisallow: /\n" +
  "User-agent: Google-Extended\nDisallow: /\n" +
  "User-agent: Applebot-Extended\nDisallow: /\n" +
  "User-agent: PerplexityBot\nDisallow: /\n" +
  "User-agent: Bytespider\nDisallow: /\n" +
  "User-agent: Amazonbot\nDisallow: /\n" +
  "User-agent: FacebookBot\nDisallow: /\n" +
  "User-agent: Meta-ExternalAgent\nDisallow: /\n" +
  "User-agent: cohere-ai\nDisallow: /\n" +
  "User-agent: img2dataset\nDisallow: /\n" +
  "\n# Content signals (Cloudflare): search ok; no AI training or AI input\n" +
  "User-agent: *\nContent-Signal: search=yes, ai-train=no, ai-input=no\n";

function secure(resp) {
  const headers = new Headers(resp.headers);
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) headers.set(k, v);
  return new Response(resp.body, {
    status: resp.status,
    statusText: resp.statusText,
    headers,
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== CANON_HOST) {
      url.hostname = CANON_HOST;
      url.protocol = "https:";
      url.port = "";
      return secure(Response.redirect(url.toString(), 301));
    }
    if (url.pathname === "/robots.txt") {
      return secure(
        new Response(ROBOTS_TXT, {
          headers: { "content-type": "text/plain; charset=utf-8" },
        }),
      );
    }
    if (url.pathname === "/.well-known/security.txt") {
      return secure(
        new Response(SECURITY_TXT, {
          headers: { "content-type": "text/plain; charset=utf-8" },
        }),
      );
    }
    return secure(await env.ASSETS.fetch(request));
  },
};
