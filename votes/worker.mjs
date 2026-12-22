// Counts blind picks. Stores one total per design and nothing about the person who picked.
const TESTS = {
  motion: ["hyperframes", "pixelfx", "video-shotcraft", "craft", "emil-apple", "kubai-icons", "world-taste", "stageshow", "brand-identity", "scrolltide-shaders", "logo-design", "cinetic"],
};
const HEADERS = { "content-type": "application/json", "access-control-allow-origin": "*", "x-content-type-options": "nosniff" };
const reply = (body, status = 200, cache = "no-store") => new Response(JSON.stringify(body), { status, headers: { ...HEADERS, "cache-control": cache } });

async function totals(env, test) {
  const { results } = await env.DB.prepare("SELECT pick, n FROM votes WHERE test = ?").bind(test).all();
  const picks = Object.fromEntries(TESTS[test].map(slug => [slug, 0]));
  for (const row of results) if (row.pick in picks) picks[row.pick] = row.n;
  return { test, total: Object.values(picks).reduce((a, b) => a + b, 0), picks };
}

export default {
  async fetch(request, env) {
    try {
      const [, test, extra] = new URL(request.url).pathname.split("/");
      if (extra !== undefined || !Object.hasOwn(TESTS, test)) return reply({ error: "not found" }, 404);
      if (request.method === "GET") return reply(await totals(env, test), 200, "public, max-age=15");
      if (request.method !== "POST") return reply({ error: "method not allowed" }, 405);
      if (request.headers.get("origin") !== env.ORIGIN) return reply({ error: "forbidden" }, 403);
      // The address is only a short-lived rate-limit key. It is never written to the database.
      const { success } = await env.LIMIT.limit({ key: request.headers.get("cf-connecting-ip") || "unknown" });
      if (!success) return reply({ error: "slow down" }, 429);
      const pick = (await request.text()).slice(0, 64);
      if (!TESTS[test].includes(pick)) return reply({ error: "unknown pick" }, 400);
      await env.DB.prepare("INSERT INTO votes (test, pick, n) VALUES (?, ?, 1) ON CONFLICT (test, pick) DO UPDATE SET n = n + 1").bind(test, pick).run();
      return reply(await totals(env, test));
    } catch {
      return reply({ error: "unavailable" }, 503);
    }
  },
};
