from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.colors import HexColor
from io import BytesIO
from app.schemas.travel import TravelReportData
from app.services.image_service import fetch_unsplash_images
from app.core.logger import logger

BRAND_NAME = "GlobeGuide AI"
COLOR_PRIMARY = HexColor("#0E9585")    # Teal
COLOR_ACCENT  = HexColor("#EE5A52")    # Coral/Red
COLOR_DARK    = HexColor("#1C2333")    # Dark navy

async def generate_travel_pdf(data: TravelReportData) -> bytes:
    # --- Fetch images from Unsplash ---
    logger.info(f"Fetching Unsplash images for {data.destination}...")
    images_bytes = await fetch_unsplash_images(data.destination, count=4)
    country_images_bytes = await fetch_unsplash_images(data.country.capital + " landmark", count=2)
    all_image_bytes = images_bytes + country_images_bytes
    logger.info(f"Fetched {len(all_image_bytes)} images for PDF.")

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=letter,
        rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=50
    )
    styles = getSampleStyleSheet()

    # --- Custom Styles ---
    brand_style = ParagraphStyle(
        'Brand', parent=styles['Normal'],
        fontSize=11, textColor=COLOR_PRIMARY, spaceAfter=4, fontName="Helvetica-Bold"
    )
    title_style = ParagraphStyle(
        'MainTitle', parent=styles['Title'],
        fontSize=28, spaceAfter=10, textColor=COLOR_ACCENT, fontName="Helvetica-Bold"
    )
    subtitle_style = ParagraphStyle(
        'Subtitle', parent=styles['Normal'],
        fontSize=14, spaceAfter=30, textColor=COLOR_DARK
    )
    heading_style = ParagraphStyle(
        'SectionHeading', parent=styles['Heading1'],
        fontSize=18, spaceAfter=12, spaceBefore=18, textColor=COLOR_PRIMARY, fontName="Helvetica-Bold"
    )
    subheading_style = ParagraphStyle(
        'SubHeading', parent=styles['Heading2'],
        fontSize=13, spaceAfter=8, spaceBefore=10, textColor=COLOR_DARK, fontName="Helvetica-Bold"
    )
    normal_style = ParagraphStyle(
        'CustomNormal', parent=styles['Normal'],
        fontSize=10, spaceAfter=6, leading=15
    )
    bullet_style = ParagraphStyle(
        'CustomBullet', parent=styles['Normal'],
        fontSize=10, spaceAfter=4, leftIndent=15, leading=14
    )

    story = []

    # =========================================================
    # PAGE 1 — PROJECT TITLE PAGE (GlobeGuide AI Branding)
    # =========================================================
    project_title_style = ParagraphStyle(
        'ProjectTitle', parent=styles['Title'],
        fontSize=42, spaceAfter=16, textColor=COLOR_PRIMARY, fontName="Helvetica-Bold",
        alignment=1  # center
    )
    project_tagline_style = ParagraphStyle(
        'ProjectTagline', parent=styles['Normal'],
        fontSize=16, spaceAfter=10, textColor=COLOR_DARK, fontName="Helvetica",
        alignment=1
    )
    project_sub_style = ParagraphStyle(
        'ProjectSub', parent=styles['Normal'],
        fontSize=12, spaceAfter=6, textColor=HexColor("#555555"), fontName="Helvetica",
        alignment=1
    )
    project_feature_style = ParagraphStyle(
        'ProjectFeature', parent=styles['Normal'],
        fontSize=11, spaceAfter=8, textColor=COLOR_DARK, fontName="Helvetica",
        leftIndent=60, alignment=0
    )
    divider_style = ParagraphStyle(
        'Divider', parent=styles['Normal'],
        fontSize=10, spaceAfter=8, textColor=COLOR_PRIMARY, fontName="Helvetica-Bold",
        alignment=1
    )
    features_heading_style = ParagraphStyle(
        'FeaturesHeading', parent=styles['Normal'],
        fontSize=13, spaceAfter=14, textColor=COLOR_ACCENT, fontName="Helvetica-Bold",
        alignment=1
    )

    story.append(Spacer(1, 1.2 * inch))
    story.append(Paragraph("GlobeGuide AI", project_title_style))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("─────────────────────────────────", divider_style))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Your AI-Powered Travel Intelligence Platform", project_tagline_style))
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph(
        "Powered by 15 Specialized AI Agents working in parallel to generate your "
        "complete, personalised travel guide in seconds.",
        project_sub_style
    ))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("─────────────────────────────────", divider_style))
    story.append(Spacer(1, 0.3 * inch))

    story.append(Paragraph("What's Inside This Report", features_heading_style))

    features = [
        "Country Overview  —  Geography, capital, language, population &amp; more",
        "Weather &amp; Visa  —  Climate forecast, visa requirements &amp; documents",
        "Packing Guide  —  Clothes, medicines, electronics &amp; essential apps",
        "Top Attractions  —  Must-see spots, hidden gems, museums &amp; nightlife",
        "Food &amp; Money  —  Famous dishes, currency tips &amp; tipping customs",
        "Hotels &amp; Budget  —  Where to stay and daily cost estimates",
        "Getting Around  —  Metro, bus, taxis &amp; airport transfers",
        "Safety &amp; Culture  —  Local etiquette, dos &amp; don'ts, emergency contacts",
    ]
    for feat in features:
        story.append(Paragraph(f"•  {feat}", project_feature_style))

    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph("─────────────────────────────────", divider_style))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph(
        f"Generated by {BRAND_NAME}  |  AI-Powered Travel Planning",
        project_sub_style
    ))

    story.append(PageBreak())

    # =========================================================
    # PAGE 2 — DESTINATION COVER PAGE
    # =========================================================
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph(BRAND_NAME, brand_style))
    story.append(Spacer(1, 0.15 * inch))

    # Hero image on cover
    if all_image_bytes:
        try:
            img_buffer = BytesIO(all_image_bytes[0])
            cover_img = Image(img_buffer, width=6.5 * inch, height=3.5 * inch)
            cover_img.hAlign = 'CENTER'
            story.append(cover_img)
        except Exception as e:
            logger.warning(f"Could not embed cover image: {e}")

    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph(f"Your Complete Travel Guide", subtitle_style))
    story.append(Paragraph(f"{data.destination}", title_style))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph(f"Powered by {BRAND_NAME} — 15 AI Agents working for you", normal_style))

    # Second cover image
    if len(all_image_bytes) > 1:
        try:
            img_buffer2 = BytesIO(all_image_bytes[1])
            img2 = Image(img_buffer2, width=6.5 * inch, height=2.5 * inch)
            img2.hAlign = 'CENTER'
            story.append(Spacer(1, 0.2 * inch))
            story.append(img2)
        except Exception as e:
            logger.warning(f"Could not embed second cover image: {e}")

    story.append(PageBreak())

    # =========================================================
    # 1. COUNTRY OVERVIEW
    # =========================================================
    story.append(Paragraph("1. Country Overview", heading_style))

    # Country image
    if len(all_image_bytes) > 2:
        try:
            img_buffer = BytesIO(all_image_bytes[2])
            country_img = Image(img_buffer, width=6.5 * inch, height=2.5 * inch)
            country_img.hAlign = 'CENTER'
            story.append(country_img)
            story.append(Spacer(1, 0.1 * inch))
        except Exception as e:
            logger.warning(f"Could not embed country image: {e}")

    story.append(Paragraph(f"<b>Geography:</b> {data.country.geography}", normal_style))
    story.append(Paragraph(f"<b>Capital:</b> {data.country.capital}", normal_style))
    story.append(Paragraph(f"<b>Language(s):</b> {', '.join(data.country.languages)}", normal_style))
    story.append(Paragraph(f"<b>Population:</b> {data.country.population}", normal_style))
    story.append(Paragraph(f"<b>Currency:</b> {data.country.currency}", normal_style))
    story.append(Paragraph(f"<b>Time Zone:</b> {data.country.time_zone}", normal_style))
    story.append(Paragraph(f"<b>Religion:</b> {data.country.religion}", normal_style))
    story.append(Paragraph(f"<b>Internet:</b> {data.country.internet_availability}", normal_style))

    # =========================================================
    # 2. WEATHER & VISA
    # =========================================================
    story.append(Paragraph("2. Weather &amp; Visa Requirements", heading_style))

    story.append(Paragraph("Weather Forecast", subheading_style))
    story.append(Paragraph(f"<b>Current/Typical Weather:</b> {data.weather.current_weather}", normal_style))
    story.append(Paragraph(f"<b>Temperature:</b> {data.weather.temperature}", normal_style))
    story.append(Paragraph(f"<b>Rain Probability:</b> {data.weather.rain_probability}", normal_style))
    story.append(Paragraph(f"<b>UV Index:</b> {data.weather.uv_index}", normal_style))
    story.append(Paragraph(f"<b>Best Season to Visit:</b> {data.weather.best_season}", normal_style))
    story.append(Paragraph(f"<b>Sunrise / Sunset:</b> {data.weather.sunrise_sunset}", normal_style))

    story.append(Paragraph("Visa Requirements", subheading_style))
    story.append(Paragraph(f"<b>Visa Required:</b> {'Yes' if data.visa.visa_required else 'No'}", normal_style))
    story.append(Paragraph(f"<b>Visa-Free Entry:</b> {'Yes' if data.visa.visa_free else 'No'}", normal_style))
    story.append(Paragraph(f"<b>Processing Time:</b> {data.visa.processing_time}", normal_style))
    story.append(Paragraph(f"<b>Fees:</b> {data.visa.fees}", normal_style))
    story.append(Paragraph(f"<b>Documents Needed:</b>", normal_style))
    for doc_req in data.visa.documents_needed:
        story.append(Paragraph(f"• {doc_req}", bullet_style))
    story.append(Paragraph(f"<b>Immigration Rules:</b> {data.visa.immigration_rules}", normal_style))

    story.append(PageBreak())

    # =========================================================
    # 3. PACKING & ESSENTIAL APPS
    # =========================================================
    story.append(Paragraph("3. Packing &amp; Essential Apps", heading_style))

    # Location image
    if len(all_image_bytes) > 3:
        try:
            img_buffer = BytesIO(all_image_bytes[3])
            loc_img = Image(img_buffer, width=6.5 * inch, height=2.2 * inch)
            loc_img.hAlign = 'CENTER'
            story.append(loc_img)
            story.append(Spacer(1, 0.1 * inch))
        except Exception as e:
            logger.warning(f"Could not embed location image: {e}")

    story.append(Paragraph("Clothes &amp; Footwear", subheading_style))
    for item in data.packing.clothes:
        story.append(Paragraph(f"• {item}", bullet_style))
    story.append(Paragraph("Shoes", subheading_style))
    for item in data.packing.shoes:
        story.append(Paragraph(f"• {item}", bullet_style))
    story.append(Paragraph("Medicines", subheading_style))
    for item in data.packing.medicines:
        story.append(Paragraph(f"• {item}", bullet_style))
    story.append(Paragraph("Electronics &amp; Accessories", subheading_style))
    for item in data.packing.electronics:
        story.append(Paragraph(f"• {item}", bullet_style))
    story.append(Paragraph("Important Documents", subheading_style))
    for item in data.packing.documents:
        story.append(Paragraph(f"• {item}", bullet_style))

    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Recommended Apps", subheading_style))
    story.append(Paragraph(f"<b>Maps:</b> {data.apps.maps}", normal_style))
    story.append(Paragraph(f"<b>Translation:</b> {data.apps.translation}", normal_style))
    story.append(Paragraph(f"<b>Taxi / Rides:</b> {data.apps.taxi}", normal_style))
    story.append(Paragraph(f"<b>Public Transport:</b> {data.apps.public_transport}", normal_style))
    story.append(Paragraph(f"<b>Food Delivery:</b> {data.apps.food_delivery}", normal_style))
    story.append(Paragraph(f"<b>Currency Converter:</b> {data.apps.currency_converter}", normal_style))
    story.append(Paragraph(f"<b>Messaging:</b> {data.apps.messaging}", normal_style))

    story.append(PageBreak())

    # =========================================================
    # 4. TOP ATTRACTIONS & ITINERARY
    # =========================================================
    story.append(Paragraph("4. Top Attractions &amp; Day-by-Day Itinerary", heading_style))

    story.append(Paragraph("Must-See Attractions", subheading_style))
    for place in data.places.must_see:
        story.append(Paragraph(f"<b>{place.name}</b>: {place.description}", normal_style))

    story.append(Paragraph("Hidden Gems", subheading_style))
    for place in data.places.hidden_gems:
        story.append(Paragraph(f"<b>{place.name}</b>: {place.description}", normal_style))

    story.append(Paragraph("Museums", subheading_style))
    for place in data.places.museums:
        story.append(Paragraph(f"• {place.name}: {place.description}", bullet_style))

    story.append(Paragraph("Parks &amp; Nature", subheading_style))
    for place in data.places.parks_nature:
        story.append(Paragraph(f"• {place.name}: {place.description}", bullet_style))

    story.append(Paragraph("Nightlife", subheading_style))
    for place in data.places.nightlife:
        story.append(Paragraph(f"• {place.name}: {place.description}", bullet_style))

    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("Day-by-Day Itinerary", subheading_style))
    for day in data.itinerary.days:
        story.append(Paragraph(f"<b>{day.day}</b>", normal_style))
        story.append(Paragraph(f"• Morning: {day.morning}", bullet_style))
        story.append(Paragraph(f"• Afternoon: {day.afternoon}", bullet_style))
        story.append(Paragraph(f"• Evening: {day.evening}", bullet_style))

    story.append(PageBreak())

    # =========================================================
    # 5. FOOD, CURRENCY & TRANSPORT
    # =========================================================
    story.append(Paragraph("5. Food, Money &amp; Getting Around", heading_style))

    # Capital landmark image
    if len(all_image_bytes) > 4:
        try:
            img_buffer = BytesIO(all_image_bytes[4])
            food_img = Image(img_buffer, width=6.5 * inch, height=2.2 * inch)
            food_img.hAlign = 'CENTER'
            story.append(food_img)
            story.append(Spacer(1, 0.1 * inch))
        except Exception as e:
            logger.warning(f"Could not embed food section image: {e}")

    story.append(Paragraph("Food Guide", subheading_style))
    story.append(Paragraph("<b>Famous Dishes:</b>", normal_style))
    for food in data.food.famous_dishes:
        story.append(Paragraph(f"• {food}", bullet_style))
    story.append(Paragraph("<b>Vegetarian Options:</b>", normal_style))
    for food in data.food.vegetarian_options:
        story.append(Paragraph(f"• {food}", bullet_style))
    story.append(Paragraph("<b>Halal Food:</b>", normal_style))
    for food in data.food.halal_food:
        story.append(Paragraph(f"• {food}", bullet_style))
    story.append(Paragraph(f"<b>Street Food Tip:</b> {data.food.street_food_tips}", normal_style))
    story.append(Paragraph(f"<b>Food Safety:</b> {data.food.food_safety_advice}", normal_style))

    story.append(Paragraph("Currency &amp; Money", subheading_style))
    story.append(Paragraph(f"<b>Exchange Rate:</b> {data.currency.exchange_rate}", normal_style))
    story.append(Paragraph(f"<b>ATM Info:</b> {data.currency.atm_information}", normal_style))
    story.append(Paragraph(f"<b>Cash vs Card:</b> {data.currency.cash_vs_card}", normal_style))
    story.append(Paragraph(f"<b>Tipping Customs:</b> {data.currency.tipping_customs}", normal_style))

    story.append(Paragraph("Getting Around", subheading_style))
    story.append(Paragraph(f"<b>Metro:</b> {data.transport.metro}", normal_style))
    story.append(Paragraph(f"<b>Bus:</b> {data.transport.bus}", normal_style))
    story.append(Paragraph(f"<b>Train:</b> {data.transport.train}", normal_style))
    story.append(Paragraph(f"<b>Airport Transfer:</b> {data.transport.airport_transfer}", normal_style))
    story.append(Paragraph(f"<b>Local Transport Card:</b> {data.transport.local_transport_cards}", normal_style))

    story.append(PageBreak())

    # =========================================================
    # 6. HOTELS & BUDGET
    # =========================================================
    story.append(Paragraph("6. Where to Stay &amp; Budget Breakdown", heading_style))

    story.append(Paragraph("Recommended Areas &amp; Hotels", subheading_style))
    story.append(Paragraph("<b>Safe Areas to Stay:</b>", normal_style))
    for area in data.hotel.safe_areas:
        story.append(Paragraph(f"• {area}", bullet_style))
    story.append(Paragraph("<b>Luxury Options:</b>", normal_style))
    for h in data.hotel.luxury_options:
        story.append(Paragraph(f"• {h}", bullet_style))
    story.append(Paragraph("<b>Mid-Range Options:</b>", normal_style))
    for h in data.hotel.mid_range_options:
        story.append(Paragraph(f"• {h}", bullet_style))
    story.append(Paragraph("<b>Budget / Hostels:</b>", normal_style))
    for h in data.hotel.budget_options_hostels:
        story.append(Paragraph(f"• {h}", bullet_style))

    story.append(Paragraph("Daily Budget Estimate", subheading_style))
    story.append(Paragraph(f"<b>Flights:</b> {data.budget.flights_estimate}", normal_style))
    story.append(Paragraph(f"<b>Hotel per Night:</b> {data.budget.hotel_per_night}", normal_style))
    story.append(Paragraph(f"<b>Food per Day:</b> {data.budget.food_per_day}", normal_style))
    story.append(Paragraph(f"<b>Transport per Day:</b> {data.budget.transport_per_day}", normal_style))
    story.append(Paragraph(f"<b>Attractions:</b> {data.budget.attractions_estimate}", normal_style))
    story.append(Paragraph(f"<b>Total Daily Estimate:</b> {data.budget.total_daily_estimate}", normal_style))

    story.append(PageBreak())

    # =========================================================
    # 7. SAFETY, CULTURE & EMERGENCY
    # =========================================================
    story.append(Paragraph("7. Safety, Culture &amp; Emergency Contacts", heading_style))

    # Final image
    if len(all_image_bytes) > 5:
        try:
            img_buffer = BytesIO(all_image_bytes[5])
            safety_img = Image(img_buffer, width=6.5 * inch, height=2.0 * inch)
            safety_img.hAlign = 'CENTER'
            story.append(safety_img)
            story.append(Spacer(1, 0.1 * inch))
        except Exception as e:
            logger.warning(f"Could not embed safety image: {e}")

    story.append(Paragraph("Culture &amp; Etiquette", subheading_style))
    story.append(Paragraph(f"<b>Greetings:</b> {data.culture.greetings}", normal_style))
    story.append(Paragraph(f"<b>Local Customs:</b> {data.culture.local_customs}", normal_style))
    story.append(Paragraph(f"<b>Dress Code:</b> {data.culture.dress_code}", normal_style))
    story.append(Paragraph(f"<b>Photography Etiquette:</b> {data.culture.photography_etiquette}", normal_style))
    story.append(Paragraph("<b>Dos and Don'ts:</b>", normal_style))
    for rule in data.culture.dos_and_donts:
        story.append(Paragraph(f"• {rule}", bullet_style))

    story.append(Paragraph("Safety Tips", subheading_style))
    story.append(Paragraph(f"<b>Crime Level:</b> {data.safety.crime_level}", normal_style))
    story.append(Paragraph(f"<b>Emergency Numbers:</b> {data.safety.emergency_numbers}", normal_style))
    story.append(Paragraph(f"<b>Health Advisories:</b> {data.safety.health_advisories}", normal_style))
    story.append(Paragraph(f"<b>Women Traveler Tips:</b> {data.safety.women_traveler_tips}", normal_style))
    story.append(Paragraph("<b>Common Scams to Watch Out For:</b>", normal_style))
    for scam in data.safety.tourist_scams:
        story.append(Paragraph(f"• {scam}", bullet_style))

    story.append(Paragraph("Emergency Contacts", subheading_style))
    story.append(Paragraph(f"<b>Police:</b> {data.emergency.police}", normal_style))
    story.append(Paragraph(f"<b>Ambulance:</b> {data.emergency.ambulance}", normal_style))
    story.append(Paragraph(f"<b>Embassy Details:</b> {data.emergency.embassy_details}", normal_style))
    story.append(Paragraph(f"<b>Lost Passport Procedure:</b> {data.emergency.lost_passport_procedure}", normal_style))
    story.append(Paragraph("<b>Hospitals:</b>", normal_style))
    for hospital in data.emergency.hospitals:
        story.append(Paragraph(f"• {hospital}", bullet_style))

    # Footer
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph(f"— Generated by {BRAND_NAME} | Your AI-Powered Travel Companion —", brand_style))

    doc.build(story)

    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
