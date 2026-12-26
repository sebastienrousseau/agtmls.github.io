// SPDX-FileCopyrightText: 2026 Sebastien Rousseau
// SPDX-License-Identifier: Apache-2.0 OR MIT
// Runs only for /404 and /404/ (assets.run_worker_first in wrangler.jsonc)
// so /404 returns HTTP 404 rather than a soft 200.
export default {
  async fetch(request, env) {
    const page = await env.ASSETS.fetch(new URL("/404", request.url));
    return new Response(page.body, { status: 404, headers: page.headers });
  },
};
