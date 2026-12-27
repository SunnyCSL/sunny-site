// 舊址（sunny.nexicornreform.dpdns.org）同 www → 301 去 apex；apex 先 serve 靜態資產
const CANON_HOST = "sunnychanszelong.com";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== CANON_HOST) {
      url.hostname = CANON_HOST;
      url.protocol = "https:";
      url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
