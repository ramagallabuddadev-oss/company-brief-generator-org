const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";


export async function generateBrief(companyName) {
  let response;

  try {
    response = await fetch(`${API_BASE_URL}/api/brief`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ companyName }),
    });
  } catch (error) {
    throw new Error(
      "Could not connect to the backend. Make sure the API server is running."
    );
  }

  const payload = await response.json();

  if (!response.ok) {
    throw new Error(
      payload?.error?.message || "Something went wrong while generating the brief."
    );
  }

  return payload;
}
