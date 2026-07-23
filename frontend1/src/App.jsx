import React, { useState } from "react";

/* ---------- palette ---------- */
const C = {
  cream: "#F6F2EA",
  ink: "#1C2333",
  teal: "#2FD9C4",
  tealDark: "#14B79F",
  tealDeep: "#0E9585",
  coral: "#EE5A52",
  orange: "#F5A623",
  card: "#ffffff",
  line: "#c9c2b4",
};

/* =========================================================================
   IMAGES
   -------------------------------------------------------------------------
   `real()` points at specific, verified free-to-use Unsplash photos (fetched
   and confirmed "Free to use under the Unsplash License" — not random search
   results). Use this for any slot where the *exact* subject matters.

   `stable()` uses Picsum's static photo CDN as a topic-labelled placeholder —
   100% reliable (no redirects, no rate limits) but not a keyword match, just
   a consistent photo per seed. Swap these for your own photos any time by
   replacing the src string; every image is a single string constant below.
   ========================================================================= */
const real = (id, w = 700, h = 480) =>
  `https://images.unsplash.com/photo-${id}?w=${w}&h=${h}&fit=crop&q=70&auto=format`;

const stable = (seed, w = 700, h = 480) =>
  `https://picsum.photos/seed/${seed}/${w}/${h}`;

const IMG = {
  worldSkyline: real("1661837086330-022a669154bd"),      // verified: city skyline, Melbourne
  passportAirport: real("1655722723123-c68bdb4f3ce0"),   // verified: passport & boarding pass
  streetFoodMarket: real("1767022705205-f7b4b6336fab"),  // verified: night street market

  weatherPacking: stable("gg-weather-packing"),
  templeLandmark: stable("gg-landmark-temple"),
  citySafety: stable("gg-city-safety"),
  currencyWallet: stable("gg-currency-wallet"),
  festivalCulture: stable("gg-festival-culture"),
  mapRoadtrip: stable("gg-map-roadtrip"),

  workflowStack: stable("gg-bali-ricefield"),
  travelerPortrait: real("1655722723123-c68bdb4f3ce0", 80, 80), // reuse crop as small avatar-safe fallback
  scenicViewpoint: stable("gg-scenic-viewpoint"),
  travelerSmiling: stable("gg-portrait-smiling"),

  reportTemple: stable("gg-landmark-temple", 200, 140),
  reportMap: stable("gg-map-roadtrip", 200, 140),

  footBeach: stable("gg-beach-tropical"),
  footBackpack: stable("gg-backpack-luggage"),
  footCityscape: stable("gg-cityscape-skyline"),
};

/* ---------- 9 grid cards ---------- */
const CARDS = [
  { title: "Destination Overview", sub: "Country, capital, language & why it's famous", img: IMG.worldSkyline },
  { title: "Entry & Visa Rules", sub: "Passport validity, visa & customs", img: IMG.passportAirport },
  { title: "Weather & Packing", sub: "Seasonal forecasts & smart checklists", img: IMG.weatherPacking },
  { title: "Local Food Guide", sub: "Veg, vegan, halal & street food picks", img: IMG.streetFoodMarket },
  { title: "Top Attractions", sub: "Landmarks, hidden gems & day trips", img: IMG.templeLandmark },
  { title: "Safety & Health", sub: "Scams to avoid, hospitals & emergency numbers", img: IMG.citySafety },
  { title: "Budget Planner", sub: "Flights, stays, food & daily spend estimates", img: IMG.currencyWallet },
  { title: "Local Culture & Etiquette", sub: "Greetings, dress code & customs", img: IMG.festivalCulture },
  { title: "Suggested Itinerary", sub: "1, 3, 5, 7 & 10-day trip plans", img: IMG.mapRoadtrip },
];

export default function App() {
  const [dest, setDest] = useState("Kyoto, Japan");

  return (
    <div style={{ fontFamily: "Inter, sans-serif", color: C.ink, background: C.cream, overflowX: "hidden" }}>
      {/* ---------------- TOP BAR ---------------- */}
      <div style={{
        background: C.ink, color: "#fff", display: "flex", alignItems: "center",
        justifyContent: "space-between", padding: "14px 40px",
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: 8, fontFamily: "Poppins, sans-serif", fontWeight: 700, fontSize: 18 }}>
          <CompassMini /> GlobeGuide AI
        </div>
        <a href="#report" style={ctaBtn}>Get your report</a>
      </div>

      {/* ---------------- HERO ---------------- */}
      <section style={{ position: "relative", padding: "90px 40px 60px", textAlign: "center", overflow: "hidden" }}>
        <DashedPaths top="60" bottom="380" />
        <BadgeRail />
        <FloatCompass style={{ left: "6%", top: "30%" }} />
        <FloatCamera style={{ right: "8%", top: "10%" }} />
        <FloatShell style={{ right: "18%", top: "44%" }} />

        <h1 style={{
          fontFamily: "Poppins, sans-serif", fontWeight: 800, fontSize: 60, color: C.orange,
          margin: "0 0 6px", letterSpacing: "-1px",
        }}>
          globeguide<span style={{ color: C.ink }}>.</span>
        </h1>
        <p style={{
          fontFamily: "'Playfair Display', serif", fontStyle: "italic", fontSize: 20,
          color: "#4b5266", maxWidth: 540, margin: "0 auto 18px", lineHeight: 1.5,
        }}>
          One AI travel agent for every country, city & tourist destination in the world.
          <br />Plan smarter. Travel safer. Explore better.
        </p>

        <form
          onSubmit={async (e) => { 
            e.preventDefault(); 
            document.getElementById("grid").scrollIntoView({ behavior: "smooth" }); 
            try {
              const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://localhost:8000";
              await fetch(`${backendUrl}/api/v1/travel/plan`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ destination: dest })
              });
              
              const userWantsDownload = window.confirm(`Trip to ${dest} planned successfully!\n\nWould you like to view and download your comprehensive PDF guide now?`);
              if (userWantsDownload) {
                window.open(`${backendUrl}/api/v1/travel/report?destination=${encodeURIComponent(dest)}`, "_blank");
              }
            } catch(err) {
              console.error("Failed to connect to backend", err);
            }
          }}
          style={{ display: "flex", gap: 10, justifyContent: "center", flexWrap: "wrap", position: "relative", zIndex: 3 }}
        >
          <input
            value={dest}
            onChange={(e) => setDest(e.target.value)}
            placeholder="Enter a destination…"
            style={{ padding: "10px 16px", borderRadius: 22, border: `1px solid ${C.line}`, fontSize: 14, width: 220, outline: "none" }}
          />
          <button type="submit" style={{ ...ctaBtn, border: "none", cursor: "pointer" }}>
            Plan {dest || "your trip"} →
          </button>
        </form>
      </section>

      {/* ---------------- CARD GRID ---------------- */}
      <section id="grid" style={{ padding: "20px 40px 70px", maxWidth: 1180, margin: "0 auto" }}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 26 }}>
          {CARDS.map((c) => <Tile key={c.title} {...c} />)}
        </div>
      </section>

      {/* ---------------- TEAL SECTION 1: AGENT WORKFLOW ---------------- */}
      <section style={{ background: C.teal, position: "relative", padding: "80px 40px", overflow: "hidden", color: "#04382F" }}>
        <DashedPaths top="50" bottom="440" stroke="#fff" opacity={0.5} />
        <span style={{ ...tag, top: "8%", right: "16%" }}>Kyoto</span>
        <span style={{ ...tag, bottom: "10%", left: "6%" }}>Lisbon</span>
        <span style={{ ...tag, bottom: "16%", right: "8%" }}>Bali</span>
        <Pin style={{ top: "18%", left: "30%" }} />
        <Pin style={{ bottom: "22%", left: "10%" }} />

        <div style={{ maxWidth: 1180, margin: "0 auto", display: "grid", gridTemplateColumns: "1.1fr 1fr", gap: 60, alignItems: "center" }}>
          <div style={{ position: "relative", height: 360 }}>
            <StackCard style={{ top: 10, left: 0, width: "76%" }} img={IMG.workflowStack} />
            <MockDashboard style={{ top: 70, left: "20%", width: "78%" }} />
          </div>
          <div>
            <div style={eyebrow}>how it works</div>
            <h2 style={sectionH}>Agent Workflow</h2>
            <p style={sectionP}>
              Type any destination and a Planner Agent routes the request to specialist agents —
              Visa, Weather, Safety, Budget, Food, Transport, and Itinerary — that gather and verify
              information in parallel, then hand it to the Report Agent for one clean, personalized guide.
            </p>
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginTop: 18 }}>
              <img src={IMG.travelerPortrait} alt="traveler" style={{ width: 44, height: 44, borderRadius: "50%", objectFit: "cover", border: "2px solid #fff" }} />
              <span style={{ fontFamily: "Caveat, cursive", fontSize: 18 }}>"Booked Bali in 4 minutes flat"</span>
            </div>
          </div>
        </div>
      </section>

      {/* ---------------- FEATURE SECTION ---------------- */}
      <section style={{ position: "relative", padding: "110px 40px 90px", textAlign: "center", overflow: "hidden" }}>
        <div style={{
          position: "absolute", top: "36%", left: "50%", transform: "translate(-50%,-50%)",
          fontSize: 150, fontWeight: 800, color: "rgba(28,35,51,0.05)", whiteSpace: "nowrap", zIndex: 0,
          fontFamily: "Poppins, sans-serif",
        }}>EXPLORE</div>

        <div style={{ position: "relative", zIndex: 1 }}>
          <div style={{ ...eyebrow, color: C.tealDeep }}>go deeper</div>
          <h2 style={{ ...sectionH, color: C.ink }}>Smart Travel Features</h2>
          <p style={{ ...sectionP, maxWidth: 560, margin: "0 auto 50px", color: "#5b6275" }}>
            Pin destinations on a live map, score every trip for budget & safety, save
            photo-worthy spots, and keep a living traveler profile — personalized to your
            nationality, interests and trip length.
          </p>

          <div style={{ display: "flex", justifyContent: "center", alignItems: "center", gap: 22, flexWrap: "wrap" }}>
            <ScoreCard />
            <MapWidget />
            <img src={IMG.scenicViewpoint} alt="photo spot" style={{ width: 160, height: 200, borderRadius: 10, objectFit: "cover", boxShadow: "0 14px 30px rgba(28,35,51,.12)" }} />
            <PlanCard />
            <ProfileCard img={IMG.travelerSmiling} />
          </div>
        </div>
      </section>

      {/* ---------------- TEAL SECTION 2: REPORT + CHAT ---------------- */}
      <section id="report" style={{ background: C.tealDeep, color: "#EFFFFC", padding: "90px 40px", position: "relative", overflow: "hidden" }}>
        <DashedPaths top="250" bottom="none" stroke="#fff" opacity={0.3} />
        <span style={{ ...tag, top: "10%", right: "12%", color: "#fff" }}>PDF Report</span>

        <div style={{ maxWidth: 1180, margin: "0 auto", display: "grid", gridTemplateColumns: "1fr 1.1fr", gap: 60, alignItems: "center" }}>
          <div>
            <div style={{ ...eyebrow, color: "#BFF6EC" }}>deliverables</div>
            <h2 style={{ ...sectionH, color: "#fff" }}>Your Report &amp; Chat</h2>
            <p style={{ ...sectionP, color: "#DFFBF5" }}>
              Every trip becomes a downloadable PDF and an interactive dashboard —
              maps, budgets, packing lists, apps to install, and emergency numbers,
              all in one place. Then keep asking follow-up questions in plain chat,
              before or during your trip.
            </p>
          </div>
          <ReportMock />
        </div>
      </section>

      {/* ---------------- FOOTER ---------------- */}
      <section style={{ textAlign: "center", padding: "80px 40px 50px", position: "relative" }}>
        <h3 style={{ fontSize: 26, color: "#7b8195", fontWeight: 700, maxWidth: 640, margin: "0 auto 40px", lineHeight: 1.5, fontFamily: "Poppins, sans-serif" }}>
          We built the ultimate agent for global travelers.<br />Craft a personalized guide and explore smarter.
        </h3>
        <div style={{ display: "flex", justifyContent: "center", gap: 22, flexWrap: "wrap", alignItems: "center", marginBottom: 30 }}>
          <img src={IMG.footBeach} style={foot} alt="" />
          <img src={IMG.footBackpack} style={foot} alt="" />
          <img src={IMG.footCityscape} style={foot} alt="" />
          <div style={{ ...foot, background: C.coral, display: "flex", alignItems: "center", justifyContent: "center", color: "#fff", fontWeight: 800, fontSize: 20 }}>★</div>
          <img src={IMG.scenicViewpoint} style={foot} alt="" />
        </div>
        <div style={{ color: "#9aa0af", fontSize: 13 }}>© GlobeGuide AI — Plan smarter. Travel safer. Explore better.</div>
      </section>
    </div>
  );
}

/* ============ shared style objects ============ */
const ctaBtn = {
  background: C.teal, color: C.ink, fontWeight: 600, fontSize: 14, padding: "9px 20px",
  borderRadius: 22, boxShadow: "0 6px 14px rgba(47,217,196,.35)", display: "inline-block",
  fontFamily: "Poppins, sans-serif", whiteSpace: "nowrap",
};
const eyebrow = { fontFamily: "Caveat, cursive", fontSize: 22, fontWeight: 700, opacity: 0.85 };
const sectionH = { fontSize: 36, fontWeight: 800, margin: "6px 0 14px", fontFamily: "Poppins, sans-serif" };
const sectionP = { fontSize: 16, lineHeight: 1.7, maxWidth: 440 };
const tag = { position: "absolute", fontFamily: "Caveat, cursive", fontWeight: 700, fontSize: 20, color: "#04382F", opacity: 0.85 };
const foot = { width: 90, height: 90, borderRadius: 12, objectFit: "cover", boxShadow: "0 8px 18px rgba(0,0,0,.1)" };

/* ============ small components ============ */
function Tile({ title, sub, img }) {
  return (
    <div style={{ background: C.card, borderRadius: 6, overflow: "hidden", boxShadow: "0 10px 24px rgba(28,35,51,.06)" }}>
      <div style={{ height: 160, overflow: "hidden" }}>
        <img src={img} alt={title} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </div>
      <div style={{ textAlign: "center", padding: "16px 12px 8px" }}>
        <div style={{ fontFamily: "'Playfair Display', serif", fontStyle: "italic", fontSize: 18 }}>{title}</div>
        <div style={{ fontSize: 12.5, color: "#8a90a0", marginTop: 4, paddingBottom: 12 }}>{sub}</div>
      </div>
    </div>
  );
}

function DashedPaths({ top = "60", bottom = "380", stroke = C.line, opacity = 1 }) {
  return (
    <svg style={{ position: "absolute", top: 0, left: 0, width: "100%", height: "100%", pointerEvents: "none" }}
      viewBox="0 0 1400 500" preserveAspectRatio="none">
      <path d={`M0,${top} C 260,${Number(top) - 40} 420,${Number(top) + 90} 660,${Number(top) + 20} C 920,${Number(top) - 40} 1080,${Number(top) + 90} 1400,${Number(top) + 10}`}
        fill="none" stroke={stroke} strokeWidth="2" strokeDasharray="6 8" opacity={opacity} />
      {bottom !== "none" && (
        <path d={`M0,${bottom} C 280,${Number(bottom) + 40} 460,${Number(bottom) - 60} 700,${bottom} C 960,${Number(bottom) + 60} 1120,${Number(bottom) - 60} 1400,${bottom}`}
          fill="none" stroke={stroke} strokeWidth="2" strokeDasharray="6 8" opacity={opacity} />
      )}
    </svg>
  );
}

function BadgeRail() {
  return (
    <div style={{ position: "absolute", right: 14, top: 20, display: "flex", flexDirection: "column", gap: 40, zIndex: 2 }}>
      {[0, 1, 2].map((i) => (
        <div key={i} style={{
          width: 30, height: 30, borderRadius: 6, background: i === 0 ? C.coral : "#fff",
          display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 6px 14px rgba(0,0,0,.12)",
        }}>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none">
            <path d="M4 7h16M6 7v13a1 1 0 001 1h10a1 1 0 001-1V7M9 7V5a1 1 0 011-1h4a1 1 0 011 1v2" stroke={i === 0 ? "#fff" : C.ink} strokeWidth="1.6" strokeLinecap="round" />
          </svg>
        </div>
      ))}
    </div>
  );
}

function CompassMini() {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
      <circle cx="12" cy="12" r="10" stroke={C.teal} strokeWidth="2" />
      <path d="M9 15L15 9M9 9h6v6" stroke={C.teal} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
}

function FloatCompass({ style }) {
  return (
    <svg style={{ position: "absolute", width: 100, height: 100, filter: "drop-shadow(0 8px 14px rgba(0,0,0,.12))", ...style }} viewBox="0 0 100 100">
      <circle cx="50" cy="50" r="46" fill="#fff" stroke={C.orange} strokeWidth="4" />
      <circle cx="50" cy="50" r="34" fill="none" stroke={C.orange} strokeWidth="1.5" />
      <path d="M50 22 L58 50 L50 78 L42 50 Z" fill={C.coral} />
      <circle cx="50" cy="50" r="4" fill={C.ink} />
    </svg>
  );
}

function FloatCamera({ style }) {
  return (
    <svg style={{ position: "absolute", width: 110, height: 90, filter: "drop-shadow(0 8px 14px rgba(0,0,0,.12))", ...style }} viewBox="0 0 110 90">
      <rect x="5" y="18" width="100" height="65" rx="12" fill={C.teal} />
      <rect x="30" y="4" width="35" height="18" rx="4" fill={C.tealDark} />
      <circle cx="55" cy="52" r="24" fill={C.tealDeep} />
      <circle cx="55" cy="52" r="15" fill={C.cream} />
      <circle cx="90" cy="32" r="5" fill={C.coral} />
    </svg>
  );
}

function FloatShell({ style }) {
  return (
    <svg style={{ position: "absolute", width: 70, height: 70, filter: "drop-shadow(0 8px 14px rgba(0,0,0,.12))", ...style }} viewBox="0 0 70 70">
      <path d="M35 8 C 15 8 8 30 12 50 C 15 62 55 62 58 50 C 62 30 55 8 35 8 Z" fill={C.orange} />
      <path d="M35 14 L35 55 M25 18 L28 52 M45 18 L42 52" stroke="#fff" strokeWidth="2" strokeLinecap="round" />
    </svg>
  );
}

function Pin({ style }) {
  return (
    <svg style={{ position: "absolute", width: 20, height: 20, ...style }} viewBox="0 0 24 24" fill="none">
      <path d="M12 22s7-7.4 7-12A7 7 0 105 10c0 4.6 7 12 7 12z" fill={C.coral} />
      <circle cx="12" cy="10" r="2.6" fill="#fff" />
    </svg>
  );
}

function StackCard({ style, img }) {
  return (
    <div style={{ position: "absolute", background: "#fff", borderRadius: 8, boxShadow: "0 20px 40px rgba(0,0,0,.18)", padding: 10, ...style }}>
      <img src={img} alt="mockup" style={{ width: "100%", height: 240, objectFit: "cover", borderRadius: 5 }} />
    </div>
  );
}

function MockDashboard({ style }) {
  const chips = ["Visa Agent", "Weather Agent", "Safety Agent", "Budget Agent"];
  return (
    <div style={{ position: "absolute", background: "#fff", borderRadius: 8, boxShadow: "0 20px 40px rgba(0,0,0,.18)", padding: 16, height: 260, ...style }}>
      <div style={{ height: 10, width: "45%", background: C.teal, borderRadius: 4, marginBottom: 10 }} />
      <div style={{ height: 8, width: "90%", background: "#EEF1F0", borderRadius: 4, marginBottom: 8 }} />
      <div style={{ height: 8, width: "70%", background: "#EEF1F0", borderRadius: 4, marginBottom: 14 }} />
      <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
        {chips.map((c) => (
          <span key={c} style={{ background: "#F1FBF9", color: C.tealDeep, fontSize: 11, fontWeight: 600, padding: "4px 8px", borderRadius: 12 }}>{c}</span>
        ))}
      </div>
    </div>
  );
}

function ScoreCard() {
  return (
    <div style={{ background: "#fff", borderRadius: 10, boxShadow: "0 14px 30px rgba(28,35,51,.1)", padding: 16, width: 190, textAlign: "left" }}>
      <div style={{ fontFamily: "Caveat, cursive", fontSize: 14, color: "#5b6275" }}>Trip Readiness Score</div>
      <div style={{ fontSize: 34, fontWeight: 800, color: C.tealDeep }}>8.4</div>
      <Bar pct={84} color={C.coral} />
      <Bar pct={60} color={C.orange} />
      <Bar pct={92} color={C.tealDeep} />
    </div>
  );
}
function Bar({ pct, color }) {
  return (
    <div style={{ height: 8, borderRadius: 4, background: "#EEF1F0", margin: "6px 0", position: "relative", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${pct}%`, background: color, borderRadius: 4 }} />
    </div>
  );
}

function MapWidget() {
  return (
    <div style={{ width: 220, height: 150, borderRadius: 10, boxShadow: "0 14px 30px rgba(28,35,51,.1)", background: "linear-gradient(135deg,#DDEFFF,#F3FBFA)", display: "flex", alignItems: "center", justifyContent: "center" }}>
      <svg width="60" height="60" viewBox="0 0 24 24" fill="none">
        <path d="M12 22s7-7.4 7-12A7 7 0 105 10c0 4.6 7 12 7 12z" fill={C.coral} />
        <circle cx="12" cy="10" r="2.6" fill="#fff" />
      </svg>
    </div>
  );
}

function PlanCard() {
  return (
    <div style={{ background: "#fff", borderRadius: 10, boxShadow: "0 14px 30px rgba(28,35,51,.1)", padding: 16, width: 190, textAlign: "left" }}>
      <div style={{ fontSize: 13, fontWeight: 700, marginBottom: 8 }}>Day 2 — Itinerary</div>
      <div style={{ fontSize: 12, color: "#8a90a0", marginBottom: 4 }}>08:00 Temple visit</div>
      <div style={{ fontSize: 12, color: "#8a90a0", marginBottom: 4 }}>12:30 Local lunch spot</div>
      <div style={{ fontSize: 12, color: "#8a90a0" }}>18:00 Sunset viewpoint</div>
    </div>
  );
}

function ProfileCard({ img }) {
  return (
    <div style={{ background: "#fff", borderRadius: 10, boxShadow: "0 14px 30px rgba(28,35,51,.1)", padding: 16, width: 210, textAlign: "left" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 10 }}>
        <img src={img} alt="traveler" style={{ width: 38, height: 38, borderRadius: "50%", objectFit: "cover" }} />
        <div>
          <div style={{ fontWeight: 600, fontSize: 14 }}>Traveler Profile</div>
          <div style={{ fontSize: 12, color: "#8a90a0" }}>Adventure · Foodie</div>
        </div>
      </div>
      <div style={{ height: 8, width: "60%", background: "#EEF1F0", borderRadius: 4, marginBottom: 6 }} />
      <div style={{ height: 8, width: "80%", background: "#EEF1F0", borderRadius: 4 }} />
    </div>
  );
}

function ReportMock() {
  return (
    <div style={{ background: "#fff", borderRadius: 10, boxShadow: "0 24px 50px rgba(0,0,0,.25)", color: C.ink, padding: 20 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 14 }}>
        <span style={{ width: 10, height: 10, borderRadius: "50%", background: C.coral, display: "inline-block" }} />
        <span style={{ width: 10, height: 10, borderRadius: "50%", background: C.orange, display: "inline-block" }} />
        <span style={{ width: 10, height: 10, borderRadius: "50%", background: C.teal, display: "inline-block" }} />
        <span style={{ marginLeft: "auto", fontSize: 12, color: "#8a90a0" }}>Kyoto_Trip_Report.pdf</span>
      </div>
      <div style={{ height: 10, width: "40%", background: C.teal, borderRadius: 4, marginBottom: 10 }} />
      <div style={{ height: 8, width: "95%", background: "#EEF1F0", borderRadius: 4, marginBottom: 8 }} />
      <div style={{ height: 8, width: "80%", background: "#EEF1F0", borderRadius: 4, marginBottom: 12 }} />
      <div style={{ display: "flex", gap: 10 }}>
        <img src={IMG.reportTemple} alt="" style={{ flex: 1, height: 90, borderRadius: 6, objectFit: "cover" }} />
        <img src={IMG.reportMap} alt="" style={{ flex: 1, height: 90, borderRadius: 6, objectFit: "cover" }} />
      </div>
      <div style={{ height: 8, width: "70%", background: "#EEF1F0", borderRadius: 4, marginTop: 12 }} />
      <div style={{ height: 8, width: "50%", background: "#EEF1F0", borderRadius: 4, marginTop: 6 }} />
    </div>
  );
}
