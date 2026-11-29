const PRIMARY = "https://emerald-resume-westus.azurewebsites.net";
const BACKUP = "https://emerald-resume-norwayeast.azurewebsites.net";

// Keep disabled until our final integration test.
const ROUTING_ENABLED = false;

async function healthy(origin) {
  try {
    const response = await fetch(origin + "/health", {
      signal: AbortSignal.timeout(8000),
      redirect: "manual",
      cache: "no-store"
    });
    return response.ok;
  } catch {
    return false;
  }
}

function unavailable(message) {
  return new Response(message, {
    status: 503,
    headers: { "Cache-Control": "no-store" }
  });
}

export default {
  async fetch(request) {
    const url = new URL(request.url);

    if (url.pathname === "/gateway-health") {
      return Response.json({
        gateway: "Emerald",
        status: "healthy",
        routing: ROUTING_ENABLED
      });
    }

    if (!ROUTING_ENABLED) {
      return new Response("Emerald Gateway: Maintenance mode");
    }

    const cookies = request.headers.get("Cookie") || "";
    const pinned = cookies.match(
      /(?:^|;\s*)emerald_region=(westus|norwayeast)(?:;|$)/
    )?.[1];

    let origin;
    let region;

    if (url.pathname.startsWith("/results/")) {
      if (!pinned) {
        return unavailable("Please start a new resume analysis.");
      }

      region = pinned;
      origin = region === "westus" ? PRIMARY : BACKUP;

      if (!(await healthy(origin))) {
        return unavailable(
          "Your analysis region is temporarily unavailable."
        );
      }
    } else if (await healthy(PRIMARY)) {
      origin = PRIMARY;
      region = "westus";
    } else if (await healthy(BACKUP)) {
      origin = BACKUP;
      region = "norwayeast";
    } else {
      return unavailable("Emerald is temporarily unavailable.");
    }

    const target = new URL(origin);
    target.pathname = url.pathname;
    target.search = url.search;

    const headers = new Headers(request.headers);
    headers.delete("Host");

    try {
      const upstream = await fetch(target.toString(), {
        method: request.method,
        headers,
        body: ["GET", "HEAD"].includes(request.method)
          ? undefined
          : request.body,
        redirect: "manual",
        cache: "no-store"
      });

      const response = new Response(upstream.body, upstream);

      const location = response.headers.get("Location");

      if (location) {
        const redirect = new URL(location, origin);

        if (redirect.origin === origin) {
          response.headers.set(
            "Location",
            url.origin + redirect.pathname + redirect.search
          );
        }
      }

      if (
        request.method === "POST" &&
        url.pathname === "/upload" &&
        [302, 303].includes(upstream.status)
      ) {
        response.headers.append(
          "Set-Cookie",
          `emerald_region=${region}; Path=/; Secure; HttpOnly; SameSite=Lax`
        );
      }

      response.headers.set("X-Emerald-Region", region);
      response.headers.set("Cache-Control", "no-store");

      return response;

    } catch {
      return unavailable("Unable to reach the analysis service.");
    }
  }
};