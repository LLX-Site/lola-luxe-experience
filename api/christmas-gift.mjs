// The Christmas Gift application: emails the application to Lola and a confirmation to the couple, through Resend.
// Settings (Vercel > Project > Settings > Environment Variables):
//   RESEND_API_KEY  the Resend API key (sending access is enough)
//   GIFT_TO_EMAIL   the inbox that receives each application (several: separate with commas)
//   GIFT_FROM_EMAIL the sender, on the domain verified in Resend, e.g. "Lola Lux Experience <hello@lolalux.co>"

const FIELDS = [
  ["your_name", "Your name"],
  ["partner_name", "Partner's name"],
  ["email", "Email"],
  ["phone", "Phone"],
  ["wedding_date", "Wedding date"],
  ["venue_name", "Venue"],
  ["venue_address", "Venue address"],
  ["guest_count", "Guest count"],
  ["planner", "Planner or coordinator"],
  ["investment", "Design and décor investment"],
  ["vision", "Wedding vision"],
];
const REQUIRED = FIELDS.map(([k]) => k).filter(k => k !== "vision");
const ACKS = 7;

const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const json = (body, status = 200) => Response.json(body, { status });

async function send(key, email) {
  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify(email),
  });
  if (!res.ok) throw new Error(`Resend ${res.status}: ${await res.text()}`);
}

// Lola's palette (site.css): ivory ground, tan surface, olive action, deep olive band, soft gold.
const C = { bg: "#f7f3e8", surface: "#ebe1cc", ink: "#2a2e1e", muted: "#55574a", olive: "#565e2f", band: "#343a20", gold: "#d9c48f", line: "#d8ccb0" };
const SERIF = "'Instrument Serif', Georgia, 'Times New Roman', serif";
const SANS = "'Instrument Sans', 'Helvetica Neue', Helvetica, Arial, sans-serif";
const SITE = "https://lolalux.co";

// table layout and inline styles: what email apps (Gmail, Outlook, Apple Mail) render reliably
const shell = (preheader, inner) => `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light only">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>@media (max-width:480px){.px{padding-left:24px!important;padding-right:24px!important}}</style></head>
<body style="margin:0;padding:0;background:${C.surface}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(preheader)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${C.surface}"><tr><td align="center" style="padding:32px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:${C.bg};border:1px solid ${C.line}">
<tr><td align="center" style="background:${C.band};padding:30px 24px 26px">
  <div style="font-family:${SERIF};font-size:34px;line-height:1;color:${C.bg}">Lola Lux</div>
  <div style="font-family:${SANS};font-size:10px;letter-spacing:.38em;text-transform:uppercase;color:${C.gold};padding-top:10px">Experience</div>
</td></tr>
<tr><td class="px" style="padding:40px 40px 8px;font-family:${SANS};font-size:15px;line-height:1.65;color:${C.ink}">${inner}</td></tr>
<tr><td class="px" style="padding:28px 40px 34px;border-top:1px solid ${C.line};font-family:${SANS};font-size:12px;line-height:1.6;color:${C.muted}" align="center">
  <span style="font-family:${SERIF};font-style:italic;font-size:16px;color:${C.olive}">Extraordinary by design. Unforgettable by experience.</span><br>
  <a href="${SITE}" style="color:${C.muted};text-decoration:underline">lolalux.co</a> &middot; Washington, DC, Maryland and Virginia
</td></tr></table></td></tr></table></body></html>`;

const eyebrow = t => `<div style="font-family:${SANS};font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:${C.olive};padding-bottom:10px">${t}</div>`;
const heading = (t, em) => `<h1 style="margin:0 0 22px;font-family:${SERIF};font-weight:400;font-size:32px;line-height:1.15;color:${C.ink}">${t} <em style="color:${C.olive}">${em}</em></h1>`;
const p = t => `<p style="margin:0 0 16px">${t}</p>`;
const button = (href, label) => `<table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 24px"><tr><td style="background:${C.olive}"><a href="${href}" style="display:inline-block;padding:14px 26px;font-family:${SANS};font-size:14px;font-weight:500;letter-spacing:.02em;color:${C.bg};text-decoration:none">${label}</a></td></tr></table>`;
const details = rows => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:8px 0 28px;background:${C.surface};border-left:3px solid ${C.olive}">${rows}</table>`;
const row = (label, value) => `<tr><td style="padding:12px 18px 0;font-family:${SANS};font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:${C.muted}">${esc(label)}</td></tr>` +
  `<tr><td style="padding:3px 18px 12px;font-family:${SANS};font-size:15px;color:${C.ink};white-space:pre-wrap;border-bottom:1px solid ${C.line}">${esc(value || "—")}</td></tr>`;

export async function POST(request) {
  const { RESEND_API_KEY: key, GIFT_TO_EMAIL: to, GIFT_FROM_EMAIL: from } = process.env;
  if (!key || !to || !from) {
    console.error("Christmas Gift form: RESEND_API_KEY, GIFT_TO_EMAIL or GIFT_FROM_EMAIL is not set");
    return json({ error: "The application form is not set up yet." }, 503);
  }

  let form;
  try { form = await request.formData(); } catch { return json({ error: "Bad request" }, 400); }

  // a field people never see; bots fill it in. Answer as if sent, send nothing.
  if ((form.get("company_website") || "").toString().trim()) return json({ ok: true });

  const data = Object.fromEntries(FIELDS.map(([k]) => [k, (form.get(k) || "").toString().trim().slice(0, 4000)]));
  // "2027-05-15" reads as "Saturday, May 15, 2027" in both emails
  const d = /^\d{4}-\d{2}-\d{2}$/.test(data.wedding_date) && new Date(`${data.wedding_date}T12:00:00Z`);
  if (d && !isNaN(d)) data.wedding_date = d.toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric", year: "numeric", timeZone: "UTC" });
  const missing = REQUIRED.filter(k => !data[k]);
  const acked = Array.from({ length: ACKS }, (_, i) => form.get(`ack_${i + 1}`) === "yes").every(Boolean);
  if (missing.length || !acked || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) {
    return json({ error: "Missing or invalid answers", missing }, 400);
  }

  const rows = details(FIELDS.map(([k, label]) => row(label, data[k])).join(""));
  const text = FIELDS.map(([k, label]) => `${label}: ${data[k] || "-"}`).join("\n");
  const couple = `${data.your_name} & ${data.partner_name}`;

  try {
    // 1. the application, to Lola; replying goes straight to the couple
    await send(key, {
      from, to: to.split(",").map(s => s.trim()).filter(Boolean), reply_to: data.email,
      subject: `Christmas Gift application: ${couple}`,
      html: shell(`New application from ${couple}`,
        eyebrow("The Ultimate Christmas Gift") + heading("A new application", `from ${esc(couple)}`) +
        p(`Reply to this email to answer ${esc(data.your_name)} directly.`) + rows +
        p(`<span style="color:${C.muted};font-size:13px">All ${ACKS} required acknowledgments were checked.</span>`)),
      text: `New Christmas Gift application\n\n${text}\n\nAll ${ACKS} acknowledgments were checked.`,
    });
  } catch (err) {
    console.error("Christmas Gift form: application email failed", err);
    return json({ error: "Not sent" }, 502);
  }

  try {
    // 2. the confirmation, to the couple; replying goes to Lola
    await send(key, {
      from, to: [data.email], reply_to: to.split(",")[0].trim(),
      subject: "We received your Christmas Gift application",
      html: shell("Thank you for applying for The Ultimate Christmas Gift.",
        eyebrow("The Ultimate Christmas Gift") + heading("Your application", "has been received") +
        p(`Dear ${esc(data.your_name)},`) +
        p("Thank you for applying for The Ultimate Christmas Gift. Our team will review your application and contact you about eligibility, your wedding date and next steps.") +
        p(`<strong style="font-weight:500;color:${C.olive}">Please watch your email closely:</strong> approved couples have 24 hours to complete their participation payment.`) +
        button(`${SITE}/christmas-gift.html`, "Review the Christmas Gift details") +
        `<div style="font-family:${SERIF};font-size:21px;color:${C.ink};padding-bottom:4px">What you sent us</div>` + rows +
        `<p style="margin:0 0 30px">With warmth,<br><span style="font-family:${SERIF};font-size:20px;font-style:italic;color:${C.olive}">The LLX Collective</span></p>`),
      text: `Dear ${data.your_name},\n\nYour application has been received! Thank you for applying for The Ultimate Christmas Gift.\n\nOur team will review it and contact you about eligibility and next steps. Please watch your email closely: approved couples have 24 hours to complete their participation payment.\n\nHere is what you sent us:\n\n${text}\n\nWith warmth,\nThe LLX Collective\nLola Lux Experience`,
    });
  } catch (err) {
    // the application reached Lola, so the couple still sees "received"
    console.error("Christmas Gift form: confirmation email failed", err);
  }

  return json({ ok: true });
}
