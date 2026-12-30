// Sends the contact form in the background, so the answer appears next to the
// button instead of on Formward's own page.

const form = document.querySelector("#contact");
const button = form.querySelector("button");
const answer = form.querySelector("output");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  button.disabled = true;
  answer.textContent = "sending...";

  try {
    const response = await fetch(form.action, {
      method: "POST",
      headers: { Accept: "application/json" },
      body: new FormData(form),
    });
    const { ok, error } = await response.json();
    if (ok) form.reset();
    answer.textContent = ok ? "sent, thank you!"
      : response.status === 429 ? "too many messages right now, try again in a bit."
      : response.status === 402 ? "my inbox is full, try LinkedIn instead."
      : error || "that didn't send, try LinkedIn instead.";
  } catch {  // offline, blocked, or an answer that isn't JSON
    answer.textContent = "that didn't send, try LinkedIn instead.";
  }
  button.disabled = false;
});
