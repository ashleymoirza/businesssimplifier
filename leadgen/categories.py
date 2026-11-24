"""
Category presets for the BusinessSimplifier Lead Engine.

Each preset maps a friendly, sales-facing category to the OpenStreetMap tags
that identify those businesses, plus a short "angle" — the automation pitch
that tends to land with that type of South African small business.

All of this data is drawn from OpenStreetMap (open, ODbL-licensed public data).
"""

CATEGORIES = {
    "restaurants": {
        "label": "Restaurants, Cafes & Takeaways",
        "tags": ["amenity=restaurant", "amenity=cafe", "amenity=fast_food"],
        "angle": "Table bookings, no-show reminders, review requests after every "
                 "visit, and WhatsApp specials. Very high volume, very low tech today.",
    },
    "salons": {
        "label": "Hair, Beauty & Nail Salons",
        "tags": ["shop=hairdresser", "shop=beauty", "shop=nails", "leisure=spa"],
        "angle": "Online booking, automatic reminders (cuts no-shows), and a "
                 "birthday/return-visit message that brings clients back.",
    },
    "dentists": {
        "label": "Dentists & Dental Practices",
        "tags": ["amenity=dentist", "healthcare=dentist"],
        "angle": "Recall reminders (6-month check-ups), new-patient enquiry "
                 "capture, and instant WhatsApp answers after hours.",
    },
    "doctors": {
        "label": "Doctors, Clinics & GPs",
        "tags": ["amenity=doctors", "amenity=clinic", "healthcare=doctor"],
        "angle": "Appointment booking, reminder texts, and a simple system that "
                 "never lets an enquiry slip through the cracks.",
    },
    "physio": {
        "label": "Physios, Chiros & Therapists",
        "tags": ["healthcare=physiotherapist", "healthcare=chiropractor",
                 "healthcare=psychotherapist", "amenity=therapist"],
        "angle": "Session reminders, treatment-package follow-ups, and "
                 "reactivation campaigns for lapsed patients.",
    },
    "vets": {
        "label": "Vets & Animal Clinics",
        "tags": ["amenity=veterinary"],
        "angle": "Vaccination recall reminders, booking, and rebooking "
                 "reminders that fill quiet mornings.",
    },
    "gyms": {
        "label": "Gyms & Fitness Studios",
        "tags": ["leisure=fitness_centre", "leisure=sports_centre",
                 "shop=sports"],
        "angle": "Trial-to-member conversion sequences, payment reminders, and "
                 "win-back campaigns for cancelled members.",
    },
    "estate_agents": {
        "label": "Estate Agents & Property",
        "tags": ["office=estate_agent", "office=property_management"],
        "angle": "Instant lead response (the first agent to reply wins), "
                 "automatic viewing follow-ups, and a buyer database that "
                 "stays warm.",
    },
    "lawyers": {
        "label": "Attorneys & Law Firms",
        "tags": ["office=lawyer", "office=notary"],
        "angle": "Enquiry triage, consultation booking, and a professional "
                 "follow-up system so no enquiry is left hanging.",
    },
    "accountants": {
        "label": "Accountants, Bookkeepers & Tax",
        "tags": ["office=accountant", "office=tax_advisor",
                 "office=financial"],
        "angle": "Seasonal deadline campaigns (tax season), onboarding "
                 "automation, and document-collection reminders.",
    },
    "insurance": {
        "label": "Insurance & Financial Advisors",
        "tags": ["office=insurance", "office=financial_advisor"],
        "angle": "Policy renewal reminders, quote follow-ups, and a pipeline "
                 "that never forgets a lead.",
    },
    "car_dealers": {
        "label": "Car Dealerships & Auto",
        "tags": ["shop=car", "shop=car_repair", "shop=tyres",
                 "shop=car_parts"],
        "angle": "Instant enquiry response, service-due reminders, and "
                 "trade-in / upgrade campaigns.",
    },
    "home_services": {
        "label": "Plumbers, Electricians & Trades",
        "tags": ["craft=plumber", "craft=electrician", "craft=roofer",
                 "craft=painter", "craft=carpenter", "craft=hvac"],
        "angle": "Never miss a call-back. Auto-quote follow-ups, job "
                 "scheduling, and review requests that win the next job.",
    },
    "guesthouses": {
        "label": "Guesthouses, B&Bs & Hotels",
        "tags": ["tourism=guest_house", "tourism=hotel", "tourism=bed_and_breakfast",
                 "tourism=hostel"],
        "angle": "Direct-booking enquiry automation, pre-arrival messages, and "
                 "review requests that lift your listing ranking.",
    },
    "real_estate_rentals": {
        "label": "Holiday Rentals & Property Managers",
        "tags": ["tourism=apartment", "office=property_management"],
        "angle": "Guest messaging, cleaning/check-in coordination, and "
                 "rebooking prompts.",
    },
    "photographers": {
        "label": "Photographers & Creative Studios",
        "tags": ["craft=photographer", "shop=photo", "office=graphic_design"],
        "angle": "Enquiry-to-booking sequences, quote follow-ups, and "
                 "delivery-day review requests.",
    },
    "spas_wellness": {
        "label": "Spas, Wellness & Massage",
        "tags": ["leisure=spa", "shop=massage", "leisure=sauna"],
        "angle": "Booking, reminder messages, and gift-voucher / package "
                 "upsells that fill weekdays.",
    },
    "pet_services": {
        "label": "Pet Groomers, Boarding & Training",
        "tags": ["shop=pet_grooming", "amenity=animal_boarding",
                 "amenity=animal_training", "shop=pet"],
        "angle": "Booking, vaccination/return reminders, and a friendly "
                 "win-back nudge for lapsed clients.",
    },
    "events": {
        "label": "Event Venues & Function Hire",
        "tags": ["amenity=events_venue", "amenity=community_centre",
                 "tourism=museum"],
        "angle": "Enquiry response, quote follow-ups, and a booking calendar "
                 "that never double-books.",
    },
    "retail": {
        "label": "Independent Retail & Shops",
        "tags": ["shop=clothes", "shop=bakery", "shop=florist",
                 "shop=hardware", "shop=furniture", "shop=butcher",
                 "shop=greengrocer"],
        "angle": "Customer database building, WhatsApp broadcast for specials, "
                 "and loyalty win-backs.",
    },
}


def all_keys():
    return sorted(CATEGORIES.keys())


def resolve(name):
    """Return the category dict for a key, or None if unknown."""
    return CATEGORIES.get(name)
