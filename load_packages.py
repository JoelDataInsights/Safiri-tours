from bookings.models import Package

D = [
 ('beach','Mombasa Beach Escape','Mombasa, Kenya',22500,3,'Beach resorts, Fort Jesus, Old Town and coastal experiences.'),
 ('beach','Diani Beach Escape','Diani, Kenya',25000,3,'White-sand beaches, snorkelling, diving and water sports.'),
 ('beach','Watamu Getaway','Watamu, Kenya',25000,3,'Marine parks, snorkelling, Mida Creek and beach resorts.'),
 ('beach','Malindi Coastal Break','Malindi, Kenya',20000,3,'Marine park, historic attractions, beaches and coastal dining.'),
 ('beach','Lamu Island Experience','Lamu, Kenya',45000,3,'Swahili architecture, dhow cruises, island experiences and quiet beaches.'),
 ('safari','Maasai Mara Safari','Maasai Mara, Kenya',45000,3,'Big Five wildlife, game drives and spectacular savannah landscapes.'),
 ('safari','Amboseli Safari','Amboseli National Park, Kenya',38000,3,'Elephant herds, Mount Kilimanjaro views and wildlife photography.'),
 ('safari','Tsavo East and West Safari','Tsavo, Kenya',35000,3,'Red elephants, vast wilderness, Mzima Springs and game drives.'),
 ('safari','Lake Nakuru Safari','Lake Nakuru National Park, Kenya',30000,2,'Rhinos, flamingos, birdwatching and scenic lake views.'),
 ('safari','Samburu Safari','Samburu National Reserve, Kenya',48000,3,'Samburu Special Five, unique landscapes and river wildlife.'),
 ('staycation','Naivasha Weekend Escape','Naivasha, Kenya',22000,3,"Lakeside resorts, boat rides, Crescent Island and Hell's Gate excursions."),
 ('staycation','Nanyuki Retreat','Nanyuki, Kenya',28000,3,'Mountain views, countryside resorts, relaxation and optional Ol Pejeta excursions.'),
 ('staycation','Lake Elementaita Retreat','Lake Elementaita, Kenya',22000,3,'Lakeside accommodation, birdwatching, scenic views and peaceful retreats.'),
 ('staycation','Aberdare Forest Break','Aberdare, Kenya',28000,2,'Forest lodges, cool weather, nature walks and wildlife viewing.'),
 ('staycation','Sagana Adventure Weekend','Sagana, Kenya',18000,2,'Riverside resorts, rafting, nature and outdoor activities.'),
]
for cat, title, loc, price, days, desc in D:
    obj, created = Package.objects.update_or_create(
        title=title,
        defaults=dict(category=cat, location=loc, price=price, days=days,
                      max_persons=6, description=desc, is_active=True))
    print('created' if created else 'updated', title)
