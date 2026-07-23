import "jsr:@supabase/functions-js/edge-runtime.d.ts";

const MODEL = "gte-small";
const DIMENSIONS = 384;
const MAX_INPUT_CHARACTERS = 12_000;
const JSON_HEADERS = {
  "Content-Type": "application/json",
  "Cache-Control": "no-store",
};
const session = new Supabase.ai.Session(MODEL);

function jsonResponse(body: Record<string, unknown>, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: JSON_HEADERS,
  });
}

function hasServiceRoleAuthorization(request: Request): boolean {
  const serviceRoleKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  const authorization = request.headers.get("Authorization") ?? "";
  return Boolean(serviceRoleKey) &&
    authorization === `Bearer ${serviceRoleKey}`;
}

Deno.serve(async (request: Request) => {
  if (request.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405);
  }
  if (!hasServiceRoleAuthorization(request)) {
    return jsonResponse({ error: "forbidden" }, 403);
  }

  try {
    const body = await request.json();
    const input = typeof body?.input === "string" ? body.input.trim() : "";
    if (!input) {
      return jsonResponse({ error: "input_required" }, 400);
    }
    if (input.length > MAX_INPUT_CHARACTERS) {
      return jsonResponse({ error: "input_too_large" }, 413);
    }

    const embedding = await session.run(input, {
      mean_pool: true,
      normalize: true,
    });
    if (!Array.isArray(embedding) || embedding.length !== DIMENSIONS) {
      return jsonResponse({ error: "invalid_embedding_dimensions" }, 502);
    }
    return jsonResponse({
      embedding,
      model: MODEL,
      dimensions: DIMENSIONS,
    });
  } catch {
    return jsonResponse({ error: "embedding_generation_failed" }, 500);
  }
});
