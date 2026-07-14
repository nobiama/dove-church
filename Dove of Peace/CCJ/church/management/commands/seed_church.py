from django.core.management.base import BaseCommand

from church.models import BibleVerse, Event, Ministry, Sermon, Service


class Command(BaseCommand):
    help = "Seed the database with starter content for Dove of Peace Church International."

    def handle(self, *args, **options):
        if Service.objects.exists():
            self.stdout.write(
                self.style.WARNING("Content already exists — skipping seed.")
            )
            return

        services = [
            ("Sunday", "8:00 AM", "Early Morning Worship"),
            ("Sunday", "10:30 AM", "Main Worship Service"),
            ("Wednesday", "6:30 PM", "Midweek Bible Study"),
            ("Friday", "7:00 PM", "Prayer & Praise Night"),
        ]
        for i, (day, time, label) in enumerate(services):
            Service.objects.create(day=day, time=time, label=label, order=i)

        sermons = [
            ("Walking in the Spirit", "Galatians 5:16–25", "Pastor James Osei",
             "2025-07-06", "44 min", "photo-1519817914152-22d216bb9170"),
            ("The Promise of the Father", "Acts 1:4–8", "Pastor James Osei",
             "2025-06-29", "38 min", "photo-1507003211169-0a1dd7228f2d"),
            ("Rivers of Living Water", "John 7:37–39", "Elder Ruth Mensah",
             "2025-06-22", "41 min", "photo-1544005313-94ddf0286df2"),
        ]
        for i, (title, scripture, speaker, date, duration, img) in enumerate(sermons):
            Sermon.objects.create(
                title=title, scripture=scripture, speaker=speaker, date=date,
                duration=duration,
                image_url=f"https://images.unsplash.com/{img}?w=700&h=400&fit=crop&auto=format",
                order=i,
            )

        ministries = [
            ("🕊️", "Spirit & Truth Worship", "Encounter God through anointed praise and worship every Sunday."),
            ("📖", "Word & Life Bible School", "Deep, systematic study of Scripture for every believer."),
            ("👨‍👩‍👧", "Family & Marriage", "Strengthening homes through God's design for family."),
            ("🌍", "Global Missions", "Sending and supporting missionaries across the nations."),
            ("🔥", "Youth on Fire", "Empowering the next generation to live boldly for Christ."),
            ("🤝", "Community Outreach", "Serving our city through practical love and compassion."),
        ]
        for i, (icon, name, desc) in enumerate(ministries):
            Ministry.objects.create(icon=icon, name=name, description=desc, order=i)

        events = [
            ("Jul 13", "Holy Spirit Conference", "Three days of prayer, worship and powerful teaching.", "Main Sanctuary"),
            ("Jul 20", "Water Baptism Sunday", "Celebrating new life in Christ — all are invited.", "10:30 AM Service"),
            ("Jul 27", "Youth Summer Retreat", "A weekend away for teens — faith, fun and fellowship.", "Camp Zion, Accra"),
            ("Aug 3", "Healing & Miracle Service", "A special night of prayer for the sick and broken.", "7:00 PM, Main Hall"),
        ]
        for i, (date_label, title, desc, loc) in enumerate(events):
            Event.objects.create(date_label=date_label, title=title, description=desc, location=loc, order=i)

        verses = [
            ("And I will ask the Father, and he will give you another advocate to help you and be with you forever — the Spirit of truth.", "John 14:16–17"),
            ("But you will receive power when the Holy Spirit comes on you; and you will be my witnesses in Jerusalem, and in all Judea and Samaria, and to the ends of the earth.", "Acts 1:8"),
            ("For the Spirit God gave us does not make us timid, but gives us power, love and self-discipline.", "2 Timothy 1:7"),
        ]
        for i, (text, ref) in enumerate(verses):
            BibleVerse.objects.create(text=text, reference=ref, order=i)

        self.stdout.write(self.style.SUCCESS("Seeded church content successfully."))
